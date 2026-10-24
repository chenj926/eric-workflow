# Cases and evidence boundaries

These are project-derived examples, not mandatory tests for every repository.
The book *A Philosophy of Software Design*, second edition, §§19.3–19.4 supports
isolated tests that enable refactoring and regression-first bug repair. Its
criticism of incremental feature-driven TDD does not prohibit test-first work.
The finer evidence levels below are our practice, not the book's taxonomy.

## Selection and undo

Contract: one accepted gesture is one undoable operation, changes stay within
the selected scope, and cancel performs no persistence.

Drive the actual selection API with a known face set; perform one multi-event
gesture; observe selected faces; undo and redo. Derive expected membership from
the small input set, not by rerunning the production selector. Add a thin real
adapter callback test for gesture boundaries. A pure selection test does not
prove callback wiring or rendering. Do not assign private undo lists just to
create the desired starting state.

## Concurrent region edits

Contract: a stale destructive update fails atomically, while an independent
permitted update preserves another writer's binding.

Capture A's snapshot; let B commit a specific edit; apply A's operation; assert
the exact required success/refusal and final affected and unaffected records.
Repeat relevant failure paths with a rollback. A simpler ownership model can
exercise varied sequences without copying SQL or implementation branches.

Use a real database for claims about database-specific locks, transaction
isolation and constraints. A SQLite-backed fake using real ORM calls can reveal
query effects and workflow mistakes; serialized fake transactions do not prove
PostgreSQL concurrency. Inspect the real check's prerequisites and results rather
than describing all tests in the directory as database acceptance.

## Independent test execution

An integration file once imported `fake_database` successfully only after a
sibling directory had been collected. Its combined suite passed; the file alone
failed collection. Run the file from the documented repository context, fix the
import/fixture contract using that repository's conventions, then check the
affected combined suite. Do not copy a workstation-specific path manipulation
from a scratch diagnostic into production tests.

## Errors, fakes and oracle strength

Prefer typed error/category and preserved-state assertions when exact wording
is not public behavior. If text or wire bytes are explicitly a compatibility
contract, exact comparison is appropriate. Malformed external input, numeric
ranges and stale ownership remain useful tests; tests for impossible internal
type combinations may merely mirror redundant defensive branches.

A UI fake can report a child visibility bit even when a real parent hides that
child. A failed fake assertion does not prove an actual visible leak. Check the
effective UI behavior; separately test 3D objects whose visibility is not owned
by that parent. Withdraw a disproven assertion rather than spreading guards.

## Compact evidence record

Use a table only when it improves comparison; a short paragraph can carry the
same information. Reuse a coordinator's existing evidence record when present.

| Claim / version | Scenario and independent oracle | Real components / substitutes | Command / environment / executor | Result and remaining limit |
| --- | --- | --- | --- | --- |

Useful independent checks include reference invariants, known small exact
answers, specified wire fixtures, real provider behavior, and controlled faults
in an isolated scratch copy. Do not run a mutation campaign or a full system
exercise unless its confidence benefit and authorization justify the cost.
