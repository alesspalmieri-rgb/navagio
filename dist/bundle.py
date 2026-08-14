#!/usr/bin/env python3
"""Bundle index.html into a single self-contained page with three.js vendored inline.

The Artifact CSP blocks every external host, so the import map cannot survive
publication. Both vendored files are transformed mechanically:

  three.module.min.js   one trailing `export{X as Name, ...}` -> `return {Name: X, ...}`
  OrbitControls.js      `import {...} from 'three'` -> destructure from THREE
                        `export { OrbitControls };` -> dropped

Each is wrapped in an IIFE so its minified top-level identifiers cannot collide
with the application's.
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

D = Path(__file__).resolve().parent
V = D / 'vendor'
SRC = D / 'src-index.html'
OUT = D / 'navagio.html'

THREE_SHA = 'threejs-0.170.0-three.module.min.js'
KNOWN = {}  # filled after first run; recorded in the report instead of hard-coded


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def wrap_three(src: str) -> str:
    i = src.rfind('export{')
    if i < 0:
        sys.exit('three: no export statement found')
    j = src.index('}', i)
    body, spec = src[:i], src[i + len('export{'):j]
    pairs = []
    for entry in spec.split(','):
        entry = entry.strip()
        if not entry:
            continue
        m = re.fullmatch(r'(\S+)\s+as\s+(\S+)', entry)
        if m:
            pairs.append(f'{m.group(2)}:{m.group(1)}')
        elif re.fullmatch(r'[A-Za-z_$][\w$]*', entry):
            pairs.append(entry)
        else:
            sys.exit(f'three: unparsed export entry {entry!r}')
    tail = src[j + 1:].lstrip().lstrip(';').strip()
    if tail:
        sys.exit(f'three: unexpected trailing source after export: {tail[:80]!r}')
    return (f'/* three.js r170, vendored. {len(pairs)} exports. */\n'
            f'const THREE = (() => {{\n{body}\nreturn {{{",".join(pairs)}}};\n}})();\n')


def wrap_orbit(src: str) -> str:
    m = re.search(r'import\s*\{([^}]*)\}\s*from\s*[\'"]three[\'"]\s*;', src, re.S)
    if not m:
        sys.exit('OrbitControls: no three import found')
    names = [n.strip() for n in m.group(1).split(',') if n.strip()]
    src = src[:m.start()] + f'const {{{",".join(names)}}} = THREE;' + src[m.end():]
    src, n = re.subn(r'export\s*\{\s*OrbitControls\s*\}\s*;', '', src)
    if n != 1:
        sys.exit(f'OrbitControls: expected one export, found {n}')
    if re.search(r'^\s*(import|export)\b', src, re.M):
        sys.exit('OrbitControls: leftover import/export')
    return (f'/* OrbitControls r170, vendored. {len(names)} names from THREE. */\n'
            f'const OrbitControls = (() => {{\n{src}\nreturn OrbitControls;\n}})();\n')


def main() -> None:
    page = SRC.read_text(encoding='utf-8')

    page, n = re.subn(r'\s*<script type="importmap">.*?</script>', '', page, flags=re.S)
    if n != 1:
        sys.exit(f'page: expected one import map, removed {n}')

    m = re.search(r'<script type="module">(.*)</script>', page, re.S)
    if not m:
        sys.exit('page: module script not found')
    app = m.group(1)

    app, n1 = re.subn(r"^\s*import \* as THREE from 'three';\s*$", '', app, flags=re.M)
    app, n2 = re.subn(r"^\s*import \{ OrbitControls \} from 'three/addons/[^']*';\s*$",
                      '', app, flags=re.M)
    if (n1, n2) != (1, 1):
        sys.exit(f'page: expected one import each, removed {n1} and {n2}')
    if re.search(r'^\s*import\b', app, re.M):
        sys.exit('page: leftover import in application code')

    three = wrap_three(V.joinpath('three.module.min.js').read_text(encoding='utf-8'))
    orbit = wrap_orbit(V.joinpath('OrbitControls.js').read_text(encoding='utf-8'))
    module = three + orbit + app

    check = D / 'module-check.mjs'
    check.write_text(module, encoding='utf-8')
    r = subprocess.run(['node', '--check', str(check)], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit('node --check failed:\n' + r.stderr[:2000])

    OUT.write_text(page[:m.start()] + '<script type="module">' + module + '</script>'
                   + page[m.end():], encoding='utf-8')

    print(f'three.module.min.js sha256 {sha(V / "three.module.min.js")}')
    print(f'OrbitControls.js    sha256 {sha(V / "OrbitControls.js")}')
    print(f'src-index.html      sha256 {sha(SRC)}')
    print(f'navagio.html        {OUT.stat().st_size / 1048576:.2f} MB, '
          f'sha256 {sha(OUT)}')
    print('node --check: pass')


if __name__ == '__main__':
    main()
