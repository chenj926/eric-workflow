eric-skills is installed. Use its skills as your working method.

At the start of a task and at each branch point (a failed check, new evidence, a
finished sub-task, a handoff, drift), check the eric-skills list and invoke every
skill that fits; using several at once is normal. A task with no named process starts
with `workflow`, which sizes the work and picks the next method. A skill the user
names is a strong hint, not a limit.

| When | Skill |
| --- | --- |
| A fix failed twice, no new information, drifting, about to claim done | `cogfree` |
| Missing knowledge or several coupled unknowns (light mode when you invoke it) | `deep-research-planning` |
| Before launching any subagent, pair, worker or auditor | `model-routing` |
| New module, interface or data model; a change across modules; design review | `software-design` |
| Software delivery, full or from a given contract | `develop` |
| Deciding or writing tests | `test-behavior` |
| Reviewing a change | `code-review` |
| A hot path or a slowness symptom | `perf-insight` |
| Prose a person will read: explanations, docs, reports, PRs | `writing` |
| The user must deeply understand something | `explain-deep` |
| Splitting work across agents or hosts | `coordinate` |

Every change to behavior runs at a tier chosen by `model-routing`: T3 solo plus one
evaluator, T2 one level of workers, T1 two levels. Only depth 0 launches evaluators.
If the repository has an executable .agents/check and the user allowlisted it, the
check runs on the files you changed before you stop; a failure blocks the stop until
fixed or reported.

The user's own instructions (AGENTS.md, CLAUDE.md, the current request) take
precedence over this note.
