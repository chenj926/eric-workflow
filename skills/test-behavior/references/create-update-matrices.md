# Create and binding-update scenario matrices

These are scenario-selection references, not runnable APIs or universal
semantics. Read the operation's contract first. For each applicable row, call
the production operation, substitute only its external database/I/O boundary,
and derive the expected result from the contract.

## Create

Use a known starting database state and a fake database that records writes and
returns stored records through the same seam the production operation uses.
Keep the production create function or cohesive component real.

| Scenario | Setup and call | Evidence to assert |
| --- | --- | --- |
| Accepted input | Invoke create with a valid, contract-representative input. | Caller-visible result and stored fields/relations match the contract. Read back by a stable key or returned identity when available. |
| Meaningful rejected input | Use an invalid, conflicting or otherwise rejected input specified by the contract. | Expected error/result and no created or partially changed state, as promised by the contract. |
| Persistence failure | Make the database fake fail at the relevant write only when this failure is caller-visible or atomicity is part of the contract. | Error semantics and stored state after failure; assert rollback/preservation only when promised. |
| Boundary or repeated request | Use an actual documented boundary, uniqueness rule or retry behavior if the operation exposes one. | Exact accepted/rejected result and final state. Do not invent a limit or idempotency rule. |

An interaction assertion may supplement these checks when a particular write is
itself part of the contract. Call count alone cannot establish that the right
record was created or that the caller received the right result.

## `update_binding`

Start with a small, explicit stored state that includes both target and unrelated
records. Use representative identifiers such as `A`, `B` and `C`; they stand
for values, not a required production schema. Invoke the real update operation
with a fake database. Assert the returned outcome and exact resulting state.

| Input or transition | Setup and call | Evidence to assert |
| --- | --- | --- |
| `null` | Pass null as a supplied value. | Whether null rejects, clears, means no change or has another meaning must come from the contract. Assert that exact result and state. |
| Empty collection | Pass an empty collection separately from null. | Assert its contract-defined meaning; do not assume it is equivalent to null. |
| One item | Pass `[A]`. | Assert the requested item and all contract-defined removal, retention and ordering effects. |
| Two items | Pass `[A, B]`. | Assert exact membership and order if order is observable. |
| Many items | Choose a bounded, meaningful size from expected workload and ordinary-test cost that is materially larger than trivial examples and exercises the production loop at scale. Cross a relevant batch/chunk boundary when one exists. | Assert the exact resulting state, membership and defined order, not just the item count. If a size/count limit is specified, test limit−1, limit and limit+1 when each outcome is defined. Keep expensive stress/performance work separate from normal tests; do not use an arbitrary huge allocation or a global fixed count. |
| Partial coverage/update | Begin with multiple bound items and change or specify only part of the target set, using the operation's supported partial form or a partial-coverage input. | Assert retained, changed and removed target items according to the contract, plus unchanged unrelated state. |
| Full coverage/update | Begin with the complete target set and supply the operation's full update form or all target items. | Assert the exact final target state and unchanged unrelated state; do not infer replace-versus-merge behavior. |
| Invalid update | Use an invalid value or state transition named by the contract. | Assert the caller-visible error/result, its category or exact text only if text is public behavior, and no unintended mutation. |
| Write/error path | Fail a relevant database operation when that failure is meaningful at this boundary. | Assert error propagation and post-failure state. Check rollback or partial persistence only to the level the contract specifies. |

Keep null, empty, one, two and many distinct in the scenario set when the API
accepts or distinguishes them. If the contract rejects one of them, test the
rejection rather than assigning it a meaning. Assert unrelated state in success
and failure cases where an update could reach it.

## Asynchronous update composition

When an async update composes real module components, retain those components
and replace only external input/I/O. Use futures, events or barriers to control
completion; avoid sleep-based ordering.

| Sequence | Evidence to assert |
| --- | --- |
| Ordinary completion | Final result and stored effects after the actual async composition completes. |
| Uncommon completion order | If order is defined, reverse or interleave dependency completions and assert the same specified deterministic outcome/order. |
| Cancellation | If cancellation is part of the contract, cancel at a controlled await point and assert the specified result/error, cleanup and persisted state. |
| Dependency failure | Fail one composed dependency and assert error semantics, unaffected state and rollback/preservation where promised. |

Do not add ordering, cancellation or rollback guarantees that the API does not
make. A fake-backed async composition test can establish application behavior;
it cannot establish a real database's transaction or concurrency guarantees.
