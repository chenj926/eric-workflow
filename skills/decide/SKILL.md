---
name: decide
description: Choose the smallest useful set of skills for the current task, including direct work when no skill helps. Use when the user asks how to approach work or when several workflows compete.
---

# Decide how to work

Recover the user's outcome, current stage, constraints, and existing authority.
Choose the work that reduces the next important uncertainty. A skill supplies a
method; it does not require a separate agent, another approval, or a fixed pipeline.

## Select by the actual obstacle

| Situation | Useful skill | Expected result |
| --- | --- | --- |
| A small, clear, reversible edit | Work directly | Completed edit and proportionate check |
| An open research question or plan needs iterative evidence and challenge | `deep-research-planning` | Supported conclusion or executable plan, with finite bounds and independent evaluation |
| Bounded implementation with real contracts | `implement` | Coherent change, tests, handoff |
| Multiple owners or a cross-tool handoff | `coordinate` | User-defined roles and communication, then ownership, evidence and decisions |
| Complexity or unclear module responsibility | `design-review` | Evidence-backed maintainability findings |
| Stateful, concurrent or growing computational process | `state-review` | Invariants, lifecycle and resource findings |
| New behavior, weak tests or suspect acceptance claims | `test-behavior` | Discriminating tests at the right boundary |
| Docstrings, README, design or explanatory prose | `write-docs` | Readable, technically faithful writing |
| A conclusion rests on unconfirmed premises | `assumptions` or `unknowns` | Consequential premises or missing evidence |
| A candidate deserves a counterexample | `challenge` | Strong objections with observable consequences |
| A claim needs evidence | `verify` | Supported, refuted or unresolved claim |
| Several viable alternatives | `compare` | Tradeoffs against the user's criteria |
| Several valuable next steps | `prioritize` | Ordered work and reasons |
| A model needs an observable check | `prediction` or `test-idea` | Distinguishing observation or experiment |
| A genuinely independent work item | `delegate` | Bounded brief; no automatic worker launch |
| Scope is drifting | `anchor` | Reconnect work to the agreed outcome |
| Context is too long | `compress` | Shorter context preserving constraints and evidence |
| A handoff, pause or context restart | `checkpoint` | Resumable state with exact artifact references |
| A necessary missing answer or requested interview | `clarify` or `grill` | Focused questions; never a default opening ritual |

These are optional peers. Load only an available skill that changes the work.
When invoked from a plugin, prefer that plugin's namespaced peers if available.
If one is absent, perform its bounded reasoning directly or name the missing
capability when it matters; do not automatically install anything.

## Keep the choice proportional

Do not run every row, require compare when there is one sensible option, or
compress a short context. Small tasks need neither a task ledger nor an agent
team. Skill selection does not itself authorize delegation or external actions.
Follow the user's assigned roles, hosts and model routing. Missing team setup
belongs with the user unless they delegated that choice; choosing a skill does
not appoint a coordinator or create another agent.

For a task with multiple owners, use its designated coordinator, acceptance owner
and communication location. Coordination and acceptance may belong to different
people. This skill does not become a competing scheduler.
Do not turn a user's research iteration budget into a permanent delivery rule.
`deep-research-planning` owns iteration and evaluation accounting during research;
an engineering handoff passes its result and remaining obligations to the task
owner. Do not run competing schedulers for the same work package.

When explaining the choice, name the next action and why it helps, then do the
authorized work. Ask only for missing information that would materially alter
the result; continue independent work while a necessary answer is pending.
