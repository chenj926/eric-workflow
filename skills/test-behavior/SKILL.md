---
name: test-behavior
description: Design, write, or review tests for behavior changes, stateful contracts, fragile test suites, and acceptance claims. Use to choose meaningful oracles and real dependency boundaries; not for merely running an unchanged test command.
---

# Behavioral test design

Build evidence that protects behavior while allowing implementation changes.
Begin with the claim to establish, not a coverage target or a test count.
Read [cases and evidence boundaries](references/cases.md) for stateful workflows,
substituted dependencies, or suspect test isolation.

## Define the contract and oracle

Read the user's scope, changed artifact, callers and existing test conventions.
Preserve review-only versus implementation authorization and existing project
acceptance requirements. Verify the relevant interpreter/module origin before
using runtime results from a checkout with multiple environments.

For each important changed behavior identify:

- the input or event sequence and starting state;
- the contract: result, state transition, failure, ordering or resource invariant;
- a discriminating expected outcome, derived independently of the implementation;
- real components, substituted dependencies, and what the substitution cannot prove.

A unit is a coherent behavior/owner, including a meaningful internal component;
it need not be exactly one method or a package's exported API. Build maintained
state through that component's contract. Avoid fabricating private history or
calling the production algorithm again to compute the expected answer.

## Choose the smallest evidence that answers the claim

Use focused units for policy and edge cases, real adapter/contract tests for
translation, and composed tests for interactions between actual owners. Use a
real external system when the claim depends on its behavior. State the boundary
instead of relying on the ambiguous label "integration test".

Fakes are useful at I/O boundaries; mocks can verify an interaction when the
interaction is itself the contract. Do not mock the behavior being claimed.
Use narrow internal observations when they are needed to establish release
order, storage bounds or another real invariant; avoid assertions about private
layout merely because it is easy to inspect.

Cover meaningful success, boundary and failure paths. Select from empty input,
duplicates, cancellation, retries, stale state, partial failure and cleanup only
where the contract exposes them. A compatibility-preserving refactor normally
keeps observable assertions stable. If a test breaks after such a refactor,
decide whether behavior changed or the test coupled to implementation before
changing the assertion.

For stateful or concurrent behavior, test invariants and meaningful interleavings.
Use an independently simpler reference model when it adds confidence; do not
reproduce the production data structure and branches. Include both prohibited
updates and allowed non-conflicting updates. Check rollback and preservation of
unaffected state. A serialized fake cannot establish real concurrent transactions.

## Run and assess the evidence

When repairing a bug, reproduce its failure before the fix when feasible, then
verify the same test after repair. If the old artifact cannot be run, state the
missing before-fix evidence; a controlled fault or counterexample may support
the oracle, but is not an actual historical reproduction. Do not mandate one
test-first development method for all design work.

Run the smallest relevant format/lint/type/test commands available and required
by the project. Run a new or changed test file independently when claiming it is
standalone, especially after importing shared helpers or fixtures. Then run the
affected combined scope to detect interaction problems. Broaden only for a
changed dependency, failure, concrete risk or required project gate.

Inspect unexpected passes and failures: does the test reach the intended path?
Does a fake enforce a stronger condition than the actual contract? Is a broad
suite hiding import/fixture order dependence? Do not repair production code to
satisfy an invalid oracle. Compare important fakes with real-boundary behavior
when a conclusion depends on their fidelity.

## Report evidence, not just counts

Report claim, artifact/version (including relevant dirty diff), command and
environment, actual result, executor, and limits. Link existing evidence instead
of duplicating it in multiple records. Distinguish planned, attempted, passed,
failed and skipped checks, and author execution from independent execution.

Unit or synthetic-scene success does not prove real database locking, model
quality, browser rendering, GPU behavior or physical alignment. Keep required
unrun checks incomplete. Do not add overlapping suite counts or equate coverage
with correctness. Finish when the changed contracts have sufficient scoped
evidence and required checks are satisfied; report any remaining gap explicitly.
