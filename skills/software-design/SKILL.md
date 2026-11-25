---
name: software-design
description: Design and review software with Ousterhout's A Philosophy of Software Design to fight complexity through deep modules, one home per design decision and deciding what matters. Use when a change adds a public symbol, file, parameter or config key, crosses modules or replaces existing code; when choosing between designs; when a name is hard to pick; and for the design pass of any non-trivial review.
---

# Fight complexity on purpose

This skill distills John Ousterhout's *A Philosophy of Software Design* (2nd ed.).
The book's red flags are symptoms; work from the ideas that produce them, because a
checklist applied without the ideas creates new complexity.

## The one idea: complexity

Complexity is whatever makes a system hard to understand and change, judged by the
people who read and modify the code, weighted by how often they work there
(C = Σ c_p · t_p: a tangled corner nobody touches costs little, a confusing core
costs something every day).

| | |
| --- | --- |
| Symptoms | **Change amplification**: one decision, many edits. **Cognitive load**: how much you must know to change something safely. **Unknown unknowns**: you cannot tell what you need to know (the worst one). |
| Causes | **Dependencies**: code that cannot be understood or changed alone. **Obscurity**: important information that is not obvious. |
| Dynamics | It accumulates one reasonable-looking shortcut at a time, so no change is too small to matter. |

When two principles seem to conflict, choose the option that leaves the next reader
with less to know. Two consequences matter most for agents:

- **The author is the weakest judge of their own complexity.** A design looks simple
  to whoever just built it, so the design pass is done by a fresh-context reader.
- **Working code isn't enough.** Agents are tactical by default: every step makes the
  next check pass and complexity piles up unseen. Invest steadily, roughly 10–20% of
  the effort, so each module you touch ends a little clearer.

## Decide what matters

- **Find leverage**: a mechanism that solves many problems at once, or an invariant
  that predicts behavior in many situations. Build the structure around it.
- **Minimize what matters**: defaults for the common case, values computed instead of
  configured, errors handled where they can be so nothing above has to care.
- **Emphasize what matters** in names, interface docs and the center of the structure.
- **When unsure**, state a hypothesis about what matters, commit, build, and record
  in Lessons why it was right or wrong.

## Design moves

[principles.md](references/principles.md) has the reasoning; [examples.md](references/examples.md) has before/after pairs.

| Move | Ask | Stops helping when |
| --- | --- | --- |
| Modules should be deep | Is the interface much simpler than what it hides? Does the common case need the least knowledge? | Merging unrelated things just to look deep |
| One home per design decision | Which decision would a realistic change touch, and how many modules know it? | Hiding what callers genuinely need |
| Somewhat general-purpose | What is the simplest interface that serves every current use? | Building for imagined future users |
| New layer, new abstraction | Does this layer add an idea, or only pass things through? | A dispatcher or adapter that does translate |
| Pull complexity downward | Can the module absorb this so callers don't have to? Is this knob a decision pushed onto users? | The complexity isn't related to the module's job |
| Together or apart | Do they share information? Would joining simplify the interface? | Splitting by length rather than independence |
| Define errors out of existence | Can the semantics make this case impossible, mask it low, aggregate it high, or crash with a diagnostic? | It turns into hiding a real failure |
| Design it twice | Have you compared a materially different alternative? | A small fix, where one sentence of comparison is enough |
| Comments and names first | Can you write the interface comment and name first? Hard to name or describe means the abstraction is off. | Comments restating the code |
| Modify as if designed with the change | After this change, does the code look as if it had been designed with it from the start? Is what it replaced deleted? | The redesign crosses an external compatibility boundary or dwarfs the change; do the cleanest version that fits and report the rest |
| Design for the reader | Is the code obvious and consistent with its neighbors? | Forcing one convention onto genuinely different cases |
| Performance by design | Know rough costs, measure, keep the critical path simple (`perf-insight`). | Speculative tuning |

## Misreadings agents commit

Each principle has a tempting wrong version that lets an agent claim it while doing
the opposite. Check your design against this table before calling it APOSD.

| Principle | Misreading | What the book means |
| --- | --- | --- |
| Deep module | Merging unrelated responsibilities into one class and calling it deep | A simple interface over much hidden functionality; unrelated parts raise what a caller must know |
| Define errors out of existence | `try/except` that returns a default, `None` or an empty result | Semantics where the case is not an error, a mask where it is fully handled, or a crash with a diagnostic for rare unrecoverable states (10.8). A failure the caller must know about still surfaces |
| Pull complexity downward | A knob inside the module so callers can choose | The module decides or computes the value; a knob needs a caller with a real, different need |
| Somewhat general-purpose | Parameters for callers that don't exist yet | The simplest interface serving every current use without special cases |
| Write the comments first | Docstrings narrating the steps | State what callers need; a long or "and also" comment means the abstraction is wrong |
| Strategic programming | A big rewrite, or a framework first | Steady 10–20% investment in the design each change touches |
| Careful change | The smallest diff, plus a shim, alias or special case so callers needn't change | Chapter 16 calls this tactical: update the callers and delete what the change replaces |
| Short methods | Splitting until each function is a few lines | Split only when each piece can be understood alone |
| Robustness | Checks for states the types or callers already rule out; or, overcorrecting, deleting lifecycle preconditions (opened, bound, started) that types cannot express | Validate at the system boundary and trust internal typed contracts, but keep a state machine's preconditions: they are its interface, not defense. A method named `require_*` must still check |
| TDD | Test-first, feature by feature | Tests make refactoring safe and a bug fix starts with a failing test, but design needs its own moment |

Design patterns are good where they fit and complexity where forced. Getters, setters
and deep inheritance often leak representation.

## When the pass is required

Use triggers you can see in the diff, never your own sense of the change's size. The
pass is required when the change:

- adds a public symbol, a new file or module, a parameter on a public function, or a
  config key;
- edits two or more modules or packages;
- replaces, renames or reroutes something that exists.

A change with no trigger needs no design note. "It's a small change" is no exemption
once a trigger fires. When one fires, the author delivers the interface comment and
names written before the implementation, plus a **Design note** in the report: the
decision each new or changed module hides (named, e.g. "the QSDP v4 byte layout"), the
alternative considered and why it lost, and what the change replaced with confirmation
that the old path is gone.

## Apply it at three moments

1. **Before code.** Say what matters, write the interface comment and names, sketch
   two materially different shapes (keeping the current design counts as one), pick
   one, and put the reason next to the code.
2. **While coding.** At each decision, ask whether it spreads a decision, adds a knob,
   a pass-through or a special case. Restructure what the change touches until it
   looks designed for the change; report design debt outside it in one line.
3. **In review.** A fresh-context evaluator, not the author, runs the pass whenever a
   trigger fired: run the interface-only explainability check, simulate one future change
   and one new external caller, and trace red flags ([red-flags.md](references/red-flags.md))
   to a cause. Procedure and required output: [review.md](references/review.md).

## Keep it enforced

- Run the project's mechanical checks rather than reproducing them by eye. Where a
  project has them they catch private-name imports across modules, pass-throughs,
  duplicate code, missing interface docs and, under a strict type checker, defensive
  checks for impossible states.
- Design decisions and their reasons live in interface comments, where the next reader
  looks, not in the commit log (16.3).
- A design call that proved right or wrong goes into Lessons as hypothesis, outcome,
  and the clue that could have predicted it.
