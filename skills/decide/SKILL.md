---
name: decide
description: Autonomously choose the next useful method within the current task and assigned role. Use at meaningful changes of stage, uncertainty or evidence; select direct work, research, implementation, review, testing or collaboration without a fixed skill chain.
---

Use this for a local branch choice. When the user wants one general entry to
choose methods and carry the whole task through, use workflow if available.
Inside an active workflow/develop/research phase, make the next scoped decision
and return to that phase; do not recursively start the general entry.

# Decide the next useful action

Recover the user's outcome, your role, allowed actions, current stage, current
artifact and evidence. Choose the action that resolves the next important gap.
You may select methods within existing authority without asking the user to pick
a skill. Selecting a method does not grant a new role, broader scope, publication
rights, more budget or permission to change an acceptance requirement.

For the primary, selecting workers is one decision inside technical work. Keep
an evidence-based view of the problem, the current hypothesis/design and the
acceptance gap. Choose the next useful investigation, design decision, check or
implementation action the primary should perform, alongside any bounded
delegation. Inspect returned artifacts and decide what evidence changes the
plan; ask for specific corrections rather than passing reports through. Stay
within the assigned role and ownership, and wait when no useful independent
action is available. No fixed share of coding or extra decision log is required.

## Follow the decision tree

```mermaid
flowchart TD
    A[Goal, role, explicit obligations and evidence] --> B{Clear, low impact, no unmet required stage?}
    B -->|Yes| C[Do the work and a proportionate check]
    B -->|No| D{What prevents the next useful result?}
    D -->|Missing fact or uncertain premise| E[unknowns / assumptions; inspect evidence]
    E --> F{Bounded check sufficient?}
    F -->|Yes| G[verify or test-idea; update the decision]
    F -->|No, coupled open questions| H[deep-research-planning with finite bounds]
    D -->|Complete software delivery| I[develop, or its current implement/test/review branch]
    D -->|Artifact needs evaluation| J[code-review; focused design/state/tests if needed]
    D -->|Weak software evidence| K[test-behavior: real units then module integration]
    D -->|Writing needs clarity| L[write-docs against actual contracts]
    D -->|User needs to understand| X[explain-concise or explain-deep]
    D -->|Handoff or peer dependency| M[coordinate: participate in assigned role]
    G --> N[Inspect outcome; continue only if a concrete gap remains]
    H --> N
    I --> N
    J --> N
    K --> N
    L --> N
    X --> N
    M --> N
    C --> N
```

A failed unit test usually needs a focused diagnosis, not a new research program.
Apply explicit method/process requirements before taking the direct branch.
Small size is not evidence of low consequence; preserve the required checks.
An architecture question with uncertain requirements may need research before
implementation. A passed test does not end a requested architecture/code review.
Choose develop for a whole delivery assignment; choose implement for a bounded
implementation part. If a larger workflow is already active, choose its next
branch instead of recursively starting that workflow again.
See [branch choices and handoffs](references/decision-trees.md) when several
methods, roles or stages could fit.

## Use cognitive methods at actual decision points

The cognitive-operation names below refer to methods in the optional `cogfree`
entry in this collection. Select one only when it resolves the current decision;
otherwise use bounded direct reasoning. The names do not imply a fixed chain or
loading every operation.

| Situation | Useful method | Concrete output |
| --- | --- | --- |
| Consequential missing fact | unknowns | Missing fact and next source/check |
| Decision rests on an untested premise | assumptions, then verify | Premise, consequence, check and disposition |
| Multiple viable designs | compare | Tradeoffs against the same requirements |
| Several competing gaps | prioritize | Next action based on impact and dependencies |
| Candidate may miss a failure | challenge | Counterexample and its consequence |
| Claim lacks evidence | verify | Supported, refuted or unresolved claim |
| Hypothesis needs an experiment | prediction / test (alias: test-idea) | Distinguishing observation and actual result |
| User needs the gist or a real grasp of it | explain-concise / explain-deep | Bounded summary, complete explanation or observed practice, matching the requested mode |
| Software behavior needs coverage | test-behavior | Unit and composition evidence at stated boundaries |
| Independent bounded work is worthwhile | delegate | Brief within permitted delegation, not a new peer role |
| Task drifts or context grows | anchor / compress / checkpoint | Recovered goal or concise resumable state |
| Necessary user choice cannot be inferred | clarify | One focused question; grill only when requested |

The cognitive methods are optional operations in `cogfree`; explain-concise,
explain-deep and test-behavior remain separate peer skills. These are choices,
not a sequence or separate agents. If an optional method is unavailable, do the
bounded reasoning directly; do not install dependencies or claim it was loaded.

## Keep autonomy within the assignment

A developer may choose implementation techniques and scoped checks; an evaluator
may choose independent inspection and tests; a writer may choose a clearer
explanation. Each can use decide at a real branch point. Do not reload it before
every tool call or create a decision log for routine choices.

Use the user's existing team/communication setup. Do not require a coordinator
for collaboration or appoint yourself to that role. Internal worker dispatch
follows the user's routing and task authority; peer-host assignments remain
unchanged. Ask only for a missing choice that actually blocks the dependent work.

Keep the user's head model and reasoning setting. The usual Astra head can
investigate, design, run checks or adjudicate directly; no extra Astra or effort
increase is implied. For children, use latest Luna/max for simplest direct work,
Terra/max for bounded medium-horizon or moderately complex work, and Sol/xhigh
for long-horizon coupled work. Choose Sol/max when a concrete unresolved
difficulty or costly failure warrants deeper reasoning. Neither task length nor
file count alone determines the route.

First assess dependency coupling, uncertainty, failure consequences and the
available verification. Then consider cost and latency within the user's budget.
Do not repeatedly select Terra merely for cheapness or Sol/max for reassurance.
Give a brief task-specific reason for consequential choices; no scorecard,
mandatory escalation ladder or model-use quota is needed. Sol may own a coupled
thread while Terra handles stable slices. Reassess when evidence changes; later
bounded work can return to Terra or Luna.

Use adversarial children only for a concrete need. The primary compares their
claims against raw evidence and acceptance criteria, without favoring Sol for
its model tier or confident presentation. An unresolved dispute can require a
discriminating check instead of a winner. Preserve non-author review for the
primary's own work. Resolve supported child pairs from host evidence, retain
shared limits and peer assignments, and do not treat a route as launch authority.
Apply routing defaults automatically and adjust inferred choices when evidence
changes. A one-dispatch override stays local to that call unless the task profile
is deliberately updated; explicit user pins and constraints still apply.

During deep research, its configured primary owns iteration and shared-call
accounting. This skill helps choose the next branch inside that workflow; it does
not create another scheduler. After research, hand its accepted design, remaining
assumptions and acceptance cases to implementation and independent evaluation.
Ordinary delivery work does not inherit a minimum research-round requirement.

State the chosen next action and purpose briefly, then do it. Stop when the
requested result and required evidence are complete; further review needs a new
change, unresolved concern or existing requirement.
