---
name: test-behavior
description: Design, write, or review unit tests and module integration tests for behavior changes, stateful contracts, fragile suites, and acceptance claims. Use to choose meaningful oracles and composition boundaries; not for merely running unchanged tests.
---

# Unit and module integration test design

This workflow tests software behavior and regression claims. Cognitive `test`
(also called `test-idea`) examines a hypothesis or mental model; it does not
replace the unit and module integration evidence described here.

Follow this path for each changed behavior:

1. **Name the claim and owner.** Read the request, changed code, callers and
   project test conventions. Preserve the user's scope, review-only boundaries
   and project acceptance requirements. A unit is a function, cohesive class or
   component that owns one behavior; it need not be a single method or exported
   API. State its inputs, starting state, observable result or transition, and
   failure contract.
2. **Choose an independent oracle and test the production behavior.** Derive
   expected results from the contract, a small known answer or a simpler
   reference invariant, not by calling the production algorithm again. Build
   state through the component's contract instead of fabricating private
   history. Observe internals only when needed to establish a concrete invariant.
   For a create operation, invoke the production create path with a fake or mock
   database and assert the returned result and stored effects, plus a meaningful
   failure path. A call count alone does not prove creation. Mocks may assert an
   interaction when that interaction is the contract, but do not mock the
   operation whose behavior is under test. See the
   [create and update matrices](references/create-update-matrices.md) when those
   operations are in scope. In a compatibility-preserving refactor, keep
   observable assertions stable; decide whether a failure shows changed
   behavior or implementation coupling before changing an assertion.
3. **Compose each changed functional scope.** Functional code changes require
   both relevant unit coverage and a module integration test, except for a
   doc-only change or a truly isolated pure unit with no composition seam; state
   that limit. Establish the relevant unit behavior, then compose each changed
   scope. There is no need to finish every unit in the repository first.

   | Evidence level | What runs together | When to use it |
   | --- | --- | --- |
   | Unit of code | The production function, cohesive class or component that owns the behavior; substitute its dependencies as needed. | Establish focused behavior, state changes, results and failures. |
   | Module integration | Real components combined within one module; fake or mock only external inputs and I/O. | Required for functional changes, after their relevant unit coverage. Exercise a real adapter when its translation is part of the behavior. |
   | Multi-module collaboration | The real collaborating modules; substitute systems outside that collaboration. | When the changed contract crosses module boundaries. |
   | Whole-system diagnostics | The application/system path and the real boundaries needed by the claim. | When the claim crosses the system boundary, a concrete risk calls for it, or project acceptance requires it. |
4. **Match evidence to the claim.** A module test with a fake external database
   can prove application composition and persisted fake state. It cannot prove
   real SQL behavior, transaction isolation, locking or provider constraints.
   Use the real boundary only when the claim depends on it. For stateful or
   asynchronous contracts, cover ordinary, uncommon and error sequences.
   Include duplicates, retries, stale state and cleanup only when the contract
   exposes them. Check deterministic ordering, cancellation and rollback when
   the contract defines them. For concurrent updates, cover prohibited
   destructive changes and allowed non-conflicting changes when both are part
   of the contract. Test unaffected state and preservation on failure. Derive
   null, empty and invalid-input semantics and size limits from the contract.
   For “many,” choose a bounded, meaningful size, materially larger than trivial
   examples, based on expected workload and ordinary test cost. Exercise the
   production loop at scale; when batching or chunking exists, cross a relevant
   boundary. Assert the exact resulting state, not just the item count. If the
   API specifies a size/count limit, test limit−1, limit and limit+1 when each outcome is
   defined. Keep expensive stress or performance measurement separate from
   ordinary tests; do not invent limits, allocate arbitrary volumes or impose a
   global fixed test count. A serialized fake cannot prove real concurrent
   transactions.
   Before calling coverage complete, map the actual tests back to the requested
   and applicable cases. For a collection update, account for null, empty, one,
   two, meaningful large input, partial/full and invalid/failure behavior; name
   any inapplicable or untested case and why. Do not silently omit the large-input
   case because small examples passed. This can be a short test-plan note, not
   a new mandatory report or exhaustive combination matrix.
5. **Run and report scoped evidence.** Reproduce a bug before fixing it when
   feasible; otherwise say what before-fix evidence is missing. This does not
   prescribe test-first work for every design change. Run the
   smallest relevant format, lint, type and test commands required by the
   project. Run a changed test file alone when claiming it is standalone, then
   run the affected combined scope. Check the interpreter and module origin
   when multiple environments can affect results. Inspect unexpected passes
   and failures: confirm the intended path ran and that a fake does not enforce
   a stronger rule than the contract. For refactors, distinguish changed
   behavior from assertions coupled to implementation; do not change production
   behavior to satisfy an invalid oracle. Report the claim, changed
   artifact/version (including relevant dirty changes), command and environment,
   result, executor and evidence limits. Link existing evidence instead of
   duplicating it. Distinguish planned, attempted, passed, failed and skipped
   checks.

For examples of stateful workflows, substituted dependencies and test-isolation
pitfalls, see [cases and evidence boundaries](references/cases.md). Keep
synthetic evidence within its boundary: a unit or fake-backed module test does
not establish real database locking, model quality, browser rendering, GPU
behavior or physical alignment. Do not add overlapping suite counts or equate
coverage with correctness. Finish when changed contracts have sufficient
scoped evidence and required checks are satisfied; report any remaining gap.
