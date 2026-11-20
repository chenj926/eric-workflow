---
name: test-behavior
description: Design, write or review tests for changed software behavior so they catch real bugs without ceremony. Use when adding or fixing behavior, when a suite is flaky or suspiciously green, when deciding unit vs integration level, or when judging whether tests actually support a correctness claim. Not for merely re-running unchanged tests.
---

# Tests that can fail for the right reason

A test earns its place by catching a bug someone could plausibly write. Aim for the
smallest set of tests that would fail if the change were wrong, at the cheapest level
where that failure shows up.

## 1. Name the claim

For each changed behavior: inputs, starting state, observable result or transition,
and failure contract. A unit is whatever owns that behavior (function, cohesive class,
component), not necessarily one method.

Before writing a test, name the bug it catches. No nameable bug, no test. This one
question removes most over-testing: re-asserting the framework, testing getters,
snapshotting everything, pinning private helpers.

## 2. Choose an oracle the production code can't fool

Derive expected results from the contract, a small hand-computed answer, or a simpler
reference implementation, never by calling the production algorithm again. Build state
through the public contract instead of fabricating private history. Mock external
systems, never the operation under test: a create test calls the real create path
against a fake store and asserts the returned value and the stored effect. A call
count alone proves nothing about creation.

For optimizations and algorithms, the strongest cheap oracle is equivalence: optimized
output equals a straightforward reference on random and edge inputs (state the float
tolerance).

## 3. Pick the level by where the risk lives

| Level | What runs for real | Use when |
| --- | --- | --- |
| Unit | The owning function/class; dependencies substituted as needed | Logic, state transitions, edge and error cases |
| Module integration | Real components inside one module; only external I/O faked | The risk is in how parts compose: adapters, wiring, serialization |
| Multi-module | The collaborating modules for real | A contract crosses module boundaries |
| System | The real boundary the claim depends on (DB, device, GPU, provider) | The claim is about that boundary, or the project requires it |

Add a level only when the risk lives there. A fake-backed test proves composition
against the fake; it cannot prove real SQL locking, transaction isolation, device
timing or model quality. Say which level your evidence reaches.

## 4. Choose cases by failure mode

One test per distinct failure mode beats many similar examples. Draw from the
contract: boundary values (limit−1, limit, limit+1 when each is defined), empty or
null, invalid input, error path and what state survives it, ordering/retry/
cancellation when the contract defines them, and a meaningfully large input when
size or batching matters. Cases the contract doesn't define are skipped, not
invented. For create/update operations see the
[create and update matrices](references/create-update-matrices.md).

ML and research code: test data contracts (shapes, dtypes, split leakage, seeding,
metric math). Model quality belongs to an experiment with a baseline.

## 5. Run and report

Bug fix: reproduce it with a failing test first when feasible. Run the single test,
then the affected scope, plus the project's existing lint/type/format checks. The full
suite runs once at the end, and only when the change touches shared infrastructure or
the affected scope is unclear; running everything after each edit costs time and
finds nothing the scoped run would not. The number of tests you add should not exceed
the number of distinct failure modes you named. A
surprising pass deserves the same scrutiny as a failure: confirm the intended path
ran and the fake isn't stricter or looser than the contract. In a refactor, a failing
assertion means changed behavior or an assertion coupled to implementation; decide
which before editing it, and never change production behavior to satisfy a wrong
oracle.

Report: claim, command and environment, result, and which level the evidence reaches.
Keep planned, passed, failed and skipped distinct. See
[cases and evidence boundaries](references/cases.md) for stateful, async and
isolation pitfalls.
