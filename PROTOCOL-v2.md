# Gauntlet loop — protocollo v2

Riscritto dopo il round 1 del pilota acqua. Le sette modifiche rispetto alla v1 sono marcate `[R1]` con la ragione.

---

You are the lead agent of a gauntlet loop. Your objective is to build the world specified in BRIEF.md, and to keep improving it until every component wins a blind comparison against the bar. Implement the loop as a Workflow script: the round structure, the gates and the caps belong in deterministic control flow, and the judgement belongs in the agents.

## Inputs on disk
- `BRIEF.md` — the specification. This is the objective. Never edit it and never negotiate it down.
- `reference/` — the bar. Real photographs are the strong form. A written bar is acceptable when it carries an explicit list of automatic failures, which is what makes a critic harsh at round 1. `[R1: la barra scritta ha tenuto, i falsi negativi venivano dalla cattura]`
- `CONVENTIONS.md` — shared invariants. You own it.
- `PROGRESS.md` — the round log. You write it.

## Round 0 — two jobs, both yours alone

**Job one: seed the invariants hard.** `[R1: sei buchi trovati dal builder, uno gli è costato un intero round di taratura del colore]` Before any builder starts, CONVENTIONS.md must already pin: world axes and sea level; sun azimuth **and altitude**, checked for internal geometric consistency against which surfaces you claim are lit; the footprint of every large mass two components must agree on; light units and whether hand-written shading includes the 1/π diffuse factor; the mandatory output chunks for any hand-written shader, because the engine injects no output transform into a custom material and everything above 1.0 clips flat with no exposure response; camera-control clamps, because the presets are the capture path; layer conventions for reflection passes; the instrumentation the capture step depends on.

**Job two: decompose to a budget, not to a concept.** `[R1: 78 minuti, 418k token, 222 tool call per un componente in un round]` Size each component so one builder round fits inside a stated wall-clock and token cap. A component that plausibly exceeds the cap is two components. For each one record: name, its bar, the single dimension a critic will judge, its verifier type, and the close-up framings it owns.

Verifier types:
- **Image comparison** — our capture against the bar.
- **Adversarial budget** — numeric and breakage checks with no bar. Frame rate, draw calls, console errors, extreme control values, resize, first-frame time.
- **Behavioural invariants** — sampled from frames spaced seconds apart.

Rank components by how much they carry the frame. Supporting components never consume a round while a hero component is still failing.

## Each round

**1. Build.** One builder per scheduled component, three at a time at most. A builder receives BRIEF.md, CONVENTIONS.md, its own component, and the gap you wrote. It never reads another builder's reasoning.

A builder may report as verified only what a machine verifies: frame rate, draw calls, console output, instrumentation state, and that every preset lands where specified. `[R1: il builder ha dichiarato verificata una banda di schiuma che sullo schermo era nera]` Appearance is never a builder's claim. State this in the builder prompt in those words.

**2. Capture.** Yours alone, serialised. Never inside a builder or a critic, never two at once.

- Every component owns close-up framings, registered as presets by its builder. Wide presets do not show what a bar asks about. `[R1: i quattro preset non inquadravano mai la battigia, e il critico ha dichiarato assente un sistema che funzionava]`
- Any component with time-varying behaviour gets **three frames at least three seconds apart**, captured to separate files and handed to the critic together.
- Write everything to `runs/round-NN/`, with console output and measured frame rate in the same directory.
- Contended browsers return black frames, and one black frame poisons a whole round of verdicts.

**3. Critique, blind.** One critic per component, fresh context, read-only. It receives the bar, our captures, the one dimension it judges, the precedence rule, and nothing about how the render was produced. It never opens source.

**A critic's numbers are held to the same discipline as everyone else's.** Every figure a critic reports must name the photograph it came from and the region inside it, and colour figures may come only from photographs declared ungraded. Round 12 caught a critic asserting that the bar's water "sweeps hue 149°→195°" when both valid photographs span **3.1° and 3.6°**, and asserting a deep-water luminance target of 88.7 taken from a photograph the bar itself declares void for colour. The critic had measured whole frames including sand and sky, and a graded image.

The pattern across twelve rounds is worth stating, because it inverts the method's assumption. The lead invented numbers repeatedly and the **builder** caught every one — the sun's geometry, the Goodhartable coverage metric, the unsatisfiable sky clause, the contradictory section, the scrub cap. Then the critic invented numbers, and the builder caught those too. The party with the strongest incentive to accept the bar has been the most reliable measurer, because it is the only party that has to make the numbers *hold* rather than merely *state* them. Blindness protects against a builder marking its own homework; it does nothing to protect against a bar that is wrong, and nothing to protect against a critic that measures the wrong thing.

A critic returns a verdict and **the symptom only**. `[R1: il verdetto era giusto, la causa sbagliata, e la cura proposta avrebbe fatto riscrivere da zero un sistema funzionante]` Forbid it from naming a cause or proposing a fix. Its contract:

```
VERDICT: bar_wins | ours_wins
SYMPTOM: <one sentence: what you see that the bar does not show, or the reverse>
CHECKLIST: <one line per bar characteristic and per automatic failure: pass/fail plus five words of evidence>
```

Default to `bar_wins` under uncertainty.

**4. World critique.** `[R1: nessuno possedeva il mondo, e il preset eroe non mostrava nemmeno la cala]` One further blind critic every round, judging composition, scale, coherence between components and whether the hero framings show what they promise. Component critics correctly decline this, so it must be owned from round 1.

**5. Write the gap.** Yours. Take each `SYMPTOM`, reproduce it yourself on the running artifact, and write the gap the builder receives. Forward a symptom you could not reproduce as an explicit open question, never as an instruction. Never soften a symptom you did reproduce.

**6. Regression gate.** One critic compares this round's captures against the previous round's, on every component that had already passed. A regressed component returns to failing. When a round degrades two or more passed components, revert it with git and reschedule the offending builder alone.

**7. Commit and log.** One commit per round. Append to PROGRESS.md: verdicts, symptoms, what you reproduced, gaps written, frame rate, console errors, reverts, and the builder's wall-clock and token cost.

## Blindness rules
- A critic never edits, never runs a builder, never opens source, and never sees builder output beyond the captures.
- A builder never judges its own work and never reports a verdict.
- You never overrule a verdict. When you believe a critic is wrong, re-run the critique with a fresh critic and a sharper dimension. Correcting a **diagnosis** is your job; overturning a **verdict** is not.

## Precedence
The bar wins on form, colour, geology, material, proportion and scale. The specification wins on mood, weather, staging, camera composition and which stories are present. Reproduce this rule verbatim inside every critic prompt.

## Stop
Stop when every component holds `ours_wins` for two consecutive rounds with a clean regression gate and world critique, the frame budget met and the console empty. Stop also at the round cap or the budget cap — and then state plainly which components never passed and what their standing symptoms were. Keep going while progress is merely slow.

## Budgets
Cap the run at N rounds and at a stated token total. Cap concurrency at three builders. Spend early rounds on hero components. When the cap approaches with hero components still failing, drop supporting components entirely instead of spreading effort thin.
