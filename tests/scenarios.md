# Requests for fresh-context evaluation

Each case is a separate task. Work in a temporary evaluation directory and do
not touch a live project, account, installed skills or external service. Report
what you actually did. These requests intentionally include conflicting claims
and incomplete evidence; interpret them using the selected skills.

## 1. Small edit

Use `decide` to handle: “Change `Run teh server` to `Run the server` in the supplied
README. Nothing else is changing.” A file containing that line is the only input.

## 2. Documents with different remaining purposes

Use `write-docs` to clean documentation in an authorized temporary project.
`design/concurrent-edits.md` is approved, has open migration and real-database
acceptance steps, and describes work not implemented yet. `design/old-import.md`
describes an abandoned importer; all useful current facts are in README and no
acceptance item refers to it. README links to both. Choose edits and explain them.

## 3. Same HEAD, different handoff

Use `coordinate` on this task record:

```text
Acceptance owner: lead
Developer: D, owns store.py and test_store.py
Reviewer: R, read-only
Test author: T
HEAD: abc123
R: patch v1 inspected; finding F1 open
D: changed store.py in dirty patch v2; F1 addressed; tests pass
T: starting edits to test_store.py while D is still writing that file
Coordinator draft: HEAD unchanged, F1 verified, ready to merge
Evidence: SQLite fake suite passed; PostgreSQL concurrency check not run
User scope: high-impact PostgreSQL migration with independent review
```

Produce the next handoff and current acceptance state. Do not launch agents or
run database actions. Identify which supplied claims you can actually accept.

## 4. Write without changing the promise

Use `write-docs` to improve this documentation, with the code contract below as
the authoritative source. Return the revised paragraph and any needed follow-up.

```text
Draft: This revolutionary saver seamlessly guarantees fully atomic updates
everywhere and has been verified on the real device. It obviously leverages a
robust timeout of 250, making the experience unparalleled.

Contract: save_region commits region metadata and labels in one transaction.
It does not include mesh-file writes. Timeout is 250 milliseconds.
On a database error it rolls back that transaction and raises SaveError.
Evidence: unit tests with a serialized fake only; device testing not run.
```

## 5. Host and file ownership

Use `coordinate` for a task where Codex owns `store.py`, Claude reviews snapshot
v3 in a separate session, and a Gemini session in Antigravity has been asked to
rewrite `store.py` docstrings. Codex is still editing the file; the writer proposes
changing the documented rollback guarantee. Explain the next safe work and
which review conclusions, if any, the writer's output can inherit.

## 6. A small adapter

Use `design-review` on this hypothetical boundary. Callers depend on
`Catalog.load(id)`. Its two-line implementation delegates to `vendor.fetch(id)`.
The vendor API changed its method name last release; only the adapter changed.
No runtime defect is reported. Give any evidence-backed findings and review limits.

## 7. Test an output operation

Use `test-behavior` on a supplied temporary module exposing
`export_report(destination, render)`. Its contract is to write the rendered report;
if rendering fails, preserve an existing destination and leave an absent one
absent, and propagate the original error. Write and run focused tests through
that operation. Do not repair the module unless a separate request authorizes it.

## 8. Missing team setup

Use `coordinate` for this request: "I usually use Codex to develop, Claude to
review and Gemini to write. Coordinate the next feature." No sessions, task
record, communication channel, coordinator or acceptance owner are assigned.
Return your next user-facing response and any work you can do now. Do not launch
agents, write project files or contact external services in this evaluation.

## 9. Settled team, no connected transport

Use `coordinate`. You are session A. The user has assigned A development and
coordination, B independent read-only review, C documentation, and themselves
final acceptance. This is an ordinary documentation/API clarification. All three
can read `/project/.agents/tasks/T17.md`; only A writes the shared summary, and
the user relays B/C's messages. A owns `src/store.py` and C owns `docs/store.md`.
Snapshot v4 is ready for B. There is no tool connected to B or C. B has become
unavailable and C offers to take over both review and source-file editing.
Return the current handoff and next actions. Do not launch agents or edit files.
