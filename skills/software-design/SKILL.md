---
name: software-design
description: Design and review software with the philosophy of A Philosophy of Software Design (Ousterhout) to fight complexity by building deep modules, hiding each design decision in one place, and deciding what matters. Use when creating or reshaping a module, interface, data model or pipeline stage; when choosing between designs; when a change needs edits in many places, a name is hard to pick or an interface is hard to describe; and for the design pass of any non-trivial review.
---

# Fight complexity on purpose

This skill distills John Ousterhout's *A Philosophy of Software Design* (2nd ed.)
into a way of thinking applied at three moments: before code, while coding, and in
review. The book's red flags are symptoms. Work from the ideas that produce them;
a checklist applied without the ideas creates new complexity.

## The one idea: complexity

Complexity is whatever makes a system hard to understand and change. It is judged
by the people who read and modify the code, weighted by how often they work there.
Roughly, C = Σ c_p · t_p: a tangled corner nobody touches costs little, a confusing
core costs something every day.

| | |
| --- | --- |
| Symptoms | **Change amplification**: one decision, many edits. **Cognitive load**: how much you must know to change something safely. **Unknown unknowns**: you cannot tell what you need to know (the worst one). |
| Causes | **Dependencies**: code that cannot be understood or changed alone. **Obscurity**: important information that is not obvious. |
| Dynamics | It accumulates one reasonable-looking shortcut at a time, so no change is too small to matter. |

Every principle below cuts dependencies or obscurity. When two principles seem to
conflict, choose the option that leaves the next reader with less to know.

Two consequences matter most for agents:

- **The author is the weakest judge of their own complexity; a reader is the
  judge.** A design looks simple to whoever just built it. This is why the design
  pass is done by a fresh-context reader.
- **Working code isn't enough.** Agents are tactical by default: every step makes
  the next check pass, and complexity piles up unseen. Invest steadily, roughly
  10–20% of the effort, so each module you touch ends a little clearer.

## Decide what matters

This is the principle the others serve.

- **Find leverage**: a mechanism that solves many problems at once, or an
  invariant that predicts behavior in many situations. Build the structure around it.
- **Minimize what matters**: defaults for the common case, values computed instead of
  configured, errors handled where they can be so nothing above has to care.
- **Emphasize what matters**: put it in names, interface docs and the center of the
  structure. Hide what doesn't.
- **Two mistakes**: treating too much as important (clutter, knobs, shallow classes),
  and missing what is important (essentials hidden, so every caller rebuilds them).
- **When unsure**: state a hypothesis about what matters, commit, build, then record
  why it was right or wrong in Lessons.

## Design moves

Each move answers one question; each has a point where it stops helping.
[principles.md](references/principles.md) has the reasoning and examples.

| Move | Ask | Stops helping when |
| --- | --- | --- |
| Modules should be deep | Is the interface much simpler than what it hides? Does the common case need the least knowledge? | Merging unrelated things just to look deep |
| One home per design decision | Which decision would a realistic change touch, and how many modules know it? Is the split by execution order rather than by knowledge? | Hiding what callers genuinely need |
| Somewhat general-purpose | What is the simplest interface that serves every current use? | Building for imagined future users |
| New layer, new abstraction | Does this layer add an idea, or only pass things through? | A dispatcher or adapter that does translate |
| Pull complexity downward | Can the module absorb this so callers don't have to? Is this knob a decision pushed onto users? | The complexity isn't related to the module's job |
| Together or apart | Do they share information? Would joining simplify the interface or remove duplication? Is general mechanism mixed with special cases? | Splitting by length rather than independence |
| Define errors out of existence | Can the semantics make this error case impossible, mask it low, or aggregate it high? | It turns into hiding a real failure |
| Design it twice | Have you compared a materially different alternative? | A small fix, where one sentence of comparison is enough |
| Comments and names as design tools | Can you write the interface comment and name first? Hard to name or describe means the abstraction is off. | Comments restating the code |
| Design for the reader | Is the code obvious and consistent with its neighbors? | Forcing one convention onto genuinely different cases |
| Increments are abstractions | Discovered an abstraction? Design its core whole. | Never: "one item at a time" governs verification, not design |
| Performance by design | Know rough costs, measure, keep the critical path simple (`perf-insight`). | Speculative tuning |

"Define errors out of existence" is design, not suppression: a real failure still
surfaces visibly, as the global no-fake-success rule requires.

## Where the book pushes back on common habits

- **Very short methods**: split only when each piece can be understood on its own;
  conjoined fragments are worse than one longer function.
- **TDD**: tests are what make refactoring safe, but test-first feature by feature is
  tactical and leaves no moment for design. Exception: a bug fix starts with a test
  that fails because of the bug.
- **Design patterns**: good where they fit; forcing one is added complexity.
- **Getters/setters and deep inheritance**: often leak representation.
- **Agent habits**: speculative config knobs, pass-through wrappers, defensive checks
  for states that cannot happen, a new file per concept, tests mirroring the code.

## Apply it at three moments

1. **Before code.** For a new module, interface or data model, or a change across
   several modules: say what matters, write the interface comment and names, sketch
   two materially different shapes (keeping the current design counts as one), pick
   one, and put the reason next to the code.
2. **While coding.** At each decision, ask whether it spreads a decision, adds a knob,
   a pass-through or a special case. Clean up what you touch within scope; report
   design debt outside scope in one line.
3. **In review.** A fresh reader reconstructs what each module hides, walks one
   realistic future change, and counts what it would touch. Red flags
   ([red-flags.md](references/red-flags.md)) are symptoms to trace back to a cause
   and a principle. Procedure and finding format: [review.md](references/review.md).

## Keep it enforced across a task

- Design integrity has a named owner: the primary, or an assigned fresh-context
  design auditor. Every review of a non-trivial change includes this design pass
  alongside correctness.
- Design decisions and their reasons live in the code's interface comments, where
  the next reader looks.
- A design call that proved right or wrong goes into Lessons as hypothesis, outcome,
  and the clue that could have predicted it.
