# Delivery and evaluation branches

## Choose work granularity

```text
Small, coupled change -> current implementer completes it and checks it
Independent source areas, contracts already clear, delegation authorized?
  yes -> bounded workers with disjoint paths, explicit inputs/output and stop rule
  no -> keep implementation local; do not split by file count alone
Independent evaluation required?
  yes -> a non-author reviews the combined result against the task contract
  no -> proportionate direct acceptance within the assigned authority
```

A single Codex session may retain architecture and integration while a worker
implements a bounded component or writes tests in disjoint files. A fresh
non-author evaluator inspects the integrated result. Do not dispatch one worker
per skill, assign overlapping source/docstring files, or count the worker's own
review as independent acceptance. The head stays the user's selected agent.
The simplest direct children use latest Luna/max; complex children use latest
Terra/max or latest Sol/xhigh. Resolve and record actual supported pairs instead
of freezing version IDs. Extreme assurance may use both, then bounded adversarial
checks; keep their calls inside the current task budget and preserve non-author
acceptance. A small coupled change can remain with its current owner.
Apply these defaults automatically; the primary may override a later dispatch
within user constraints without changing the task defaults or the running child.

In an existing Codex/Claude/Gemini team, enter the user's assigned developer role
and report at their chosen location. Peer sessions remain peers; an internal
worker is not a replacement for the assigned external evaluator. Missing tools
or accounts are limitations, not permission to silently substitute a host.

## Implement/evaluate exchange

| Stage | Implementer | Independent evaluator |
| --- | --- | --- |
| Before substantial code | State requirement, module responsibilities, key alternatives/assumptions and acceptance cases. | If assigned early, assess costly design uncertainty from requirements before the author's conclusion. |
| Candidate ready | Provide actual diff/new files, unit and module integration evidence, negative results and limitations. | Inspect task fit, architecture, code quality, tests and relevant state/failure behavior in one broad pass. |
| Findings | Repair a concrete issue or give counterevidence; identify affected changes. | Own findings and closure checks; accept a different repair that satisfies the same contract. |
| Recheck | Run checks affected by the correction and show actual results. | Inspect corrected parts and downstream conclusions invalidated by the change. |
| Complete | Summarize delivered behavior and remaining external evidence. | Record scoped outcome; leave final acceptance with its assigned owner. |

Use the existing task record; do not generate a report for every cell. A simple
artifact label plus files/diff normally suffices. Do not build a snapshot/hash
pipeline unless a concrete transport or integrity need requires it.

## When to return to research

If an implementation finding refutes the chosen architecture's core premise,
identify that premise, the evidence and viable alternatives. Investigate the
affected decision, using deeper research only when it genuinely needs it. Keep
unrelated accepted work. A failing ordinary unit test calls for focused diagnosis,
not restarting research or increasing an old iteration counter.
