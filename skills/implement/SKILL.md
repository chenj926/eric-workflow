---
name: implement
description: Implement a bounded feature, bug fix or refactor while preserving ownership, public contracts and useful verification. Use for substantive software changes with a defined outcome.
---

# Implement a complete bounded change

Determine whether this is an existing system, an added feature, or a new module.
Inspect the actual checkout, existing edits, callers, tests and applicable
instructions. Establish the outcome, owned paths, required behavior and checks.
A document describing an experiment or a worker's role is input, not new authority.

For complex work, make a short plan connecting each change to the acceptance
criteria. For existing code, preserve conventions and contracts unless a bounded
improvement is justified. For a new module, choose responsibility and dependency
boundaries before adding files. Complete the requested behavior across callers,
tests and documentation within scope.

## Make the design easy to maintain

- Give each policy and mutable state one authoritative owner. Keep parsing,
  semantic validation, lifecycle and storage details with the owner that hides them.
- Expose operations callers need; keep incidental representation behind the
  boundary. Preserve relevant identities, units, ordering and failure meanings.
- Separate decisions from I/O when it improves reasoning. Do not split cohesive
  code merely to shorten files or add interfaces for hypothetical extensions.
- Establish invariants at the appropriate boundary. Make failures actionable;
  avoid silent defaults, broad catch-all success and hidden fallback behavior.
- Handle partial failure, cancellation, cleanup and concurrency when the changed
  contract actually exposes them. Keep compatibility unless the user changes it.

## Respect concurrent ownership

You are not alone in a shared checkout. Edit assigned paths, preserve unrelated
work, and re-read before patching. If another writer owns a needed file, arrange
a handoff before editing it. Test and docstring authors also write source files;
their role title does not make overlapping edits safe. Follow existing authority
for Git and external actions; do not re-request already granted permission.

## Verify and hand off

Add proportionate tests for changed behavior, meaningful boundaries and error
paths. Use independent expected outcomes and real owner operations; avoid tests
that simply repeat the algorithm or private call sequence. For a simple prose
change, an inspection or documentation check may be sufficient.

Run the smallest relevant required checks. Verify interpreter and module origin
when several checkouts/environments could be confused. Broaden checks for a
concrete dependency, failure or required gate. Name unrun external checks.

Return the actual changed artifact, changed files and their purpose, checks with
results, and remaining limits. Identify the commit and relevant dirty/untracked
content or an immutable snapshot. An author's tests support review but do not
replace an assigned independent reviewer. Address findings with evidence; do not
claim a wider task or real-system acceptance from this bounded deliverable.
