# Select branches inside software delivery

## Resolve the next gap

| Current condition | Next branch | Return with |
| --- | --- | --- |
| Requirement or failure meaning is missing | Inspect sources; ask a necessary user choice only when evidence cannot answer. | Observable behavior and acceptance examples. |
| A premise may invalidate the design | assumptions -> smallest source/experiment check -> verify. | Supported/refuted premise and affected decision. |
| Several feasible boundaries | compare against interface burden, ownership, change cost and task needs. | Chosen boundary and reason; no framework by default. |
| Many coupled unknowns need iterative exploration | Run a bounded deep-research-planning phase. | Accepted design, assumptions, alternatives, implementation order and test criteria. |
| Contract and architecture clear | implement the coherent unit, then module composition. | Actual code and unit/integration evidence. |
| A test fails | Diagnose its path and oracle; fix behavior or an invalid test as evidence warrants. | Focused regression result; no automatic research restart. |
| Candidate ready | Independent code-review against task, architecture, code quality and test quality. | Material findings or scoped acceptance and limits. |
| Reviewer identifies a defect | Verify the finding, repair or provide counterevidence, then affected recheck. | Inspected correction, not only author-reported success. |
| Documentation needs clarity | write-docs within owned files against actual contracts. | Accurate readable docs; recheck changed technical promises. |
| No consequential gap remains | Deliver the result and evidence. | Concise outcome without another ritual pass. |

## One host or multiple peers

Enter the coordinate-dev collaboration branch when independent worker tasks or
assigned peers are part of delivery. Choose the mode from the actual assignment;
do not make the user invoke both skills. Resume the existing engineering stage
after a handoff or worker result rather than restarting develop.

```text
Single host / full-delivery task
  -> primary retains task architecture and integration
  -> short or tightly coupled work stays local
  -> authorized independent work can go to bounded workers with disjoint files
  -> non-author evaluation when required; primary inspects actual returned work

Existing user-assigned peer team
  -> enter my role and specified communication place
  -> choose useful methods and internal help only within that role/authority
  -> each peer owns its local subagents, inspects their output and reports it
  -> read/write my attributed updates at handoffs and dependency boundaries
  -> assigned reviewer owns findings, developer owns fixes, writer owns prose
  -> final acceptance stays with its assigned owner; no default team coordinator
```

Do not create a Codex/Claude/Gemini team merely because those products are
installed. Use the user's actual assigned sessions and permissions. Their shared
record does not notify or wake them automatically. A missing required peer is a
visible gap, not permission for the author to produce an "independent" verdict.

## Review depth and stopping

A substantial architecture or behavior change deserves a broad independent pass.
A small reversible edit uses proportional validation under the user's rules.
Existing requirements for multiple reviewers or real infrastructure remain in
force, including two distinct non-author broad reviewers for the collection's
adopted high-impact team workflow unless explicitly overridden. Additional
specialists or rounds need a concrete unresolved risk; one
review can apply several lenses. On each correction, identify the changed paths
and downstream conclusions that need rechecking. End once acceptance is met.
