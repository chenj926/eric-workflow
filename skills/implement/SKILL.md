---
name: implement
description: Deliver a bounded software change from an explicit architecture and behavior contract, with unit and module integration tests and a usable handoff to independent evaluation.
---

# Implement the agreed behavior and architecture

Identify the work context: existing code, a feature in an existing system, or a
new module. Read the task, actual checkout, existing edits, callers and project
rules. Work within your assigned role and paths. A request for implementation is
not a request to redesign unrelated modules or manage other peer sessions.

## Establish the design before expanding the code

Reuse a current research/implementation plan when it answers the task. For a
complex change, record a compact design in the existing task record:

- intended behavior, non-goals and examples that define success and failure;
- responsibilities, public operations and the information each module hides;
- data and dependency flow, the owner of mutable state, and relevant lifetimes;
- invariants, error/atomicity semantics and asynchronous ordering when applicable;
- affected callers, compatibility/migration needs and unit/integration evidence;
- consequential assumptions, unresolved choices and who evaluates the result.

Use Ousterhout's complexity and information-hiding principles (chapters 2–9),
not a pattern catalog. Keep interfaces small relative to the behavior they hide.
Give each policy and mutable state one owner. Organize modules around knowledge
and responsibilities; an execution-phase split is useful only with a coherent
boundary. Keep cohesive code together and expose what callers actually need.
For a consequential new boundary, briefly compare two materially different
shapes, including the existing design when viable (chapter 11). For a small fix,
a few sentences and the existing architecture are enough.

If a central assumption or boundary is unresolved, investigate that question
before proliferating code. Use a bounded check or, when genuine research is
needed, a research handoff. Focused cognitive operations such as assumptions or
compare are available under optional `cogfree` in this collection; if absent,
reason directly. They do not change the assigned role or add authority. Do not
launch a full research cycle for every bug. The design is an acceptance criterion
alongside functionality, not a report written after tests pass. No process can
promise a defect-free first attempt.

## Choose the next execution branch

Read [the delivery tree](references/delivery-tree.md) for a substantial change,
subagent split, or implementation/evaluation handoff.

```text
Contract and boundaries adequate?
  no -> inspect sources / test assumptions / compare the actual alternatives
        -> resolve the affected design decision; ask only for a necessary choice
  yes -> choose a coherent change with explicit ownership
         -> implement real units + unit tests
         -> combine the real module components + module integration tests
         -> required cross-module / real-provider / system checks
         -> independent evaluation of requirements, architecture, code and tests
         -> repair substantiated findings; recheck affected conclusions -> deliver
```

Do not equate the sequence with testing every untouched function first. Establish
the relevant units, then their composition, for each changed scope. Functional
work normally requires both unit and module integration evidence. A pure unit
with no integration seam needs no artificial composition test; a prose-only
change needs a suitable documentation check. Explain any applicable missing
layer. Test design may happen before or alongside implementation; do not force
one TDD method on every task.

## Write code that can be understood and changed

Use intention-revealing domain names and useful type hints/interfaces. Keep
parsing, policy, storage and presentation responsibilities clear. Comments explain
non-obvious contracts, units, reasons and invariants; they do not narrate obvious
statements. Handle real boundary failures with actionable errors and preserve
specified rollback/cleanup behavior. Avoid false success and silent fallbacks.

Validate at the owning boundary; do not repeatedly defend against internal states
already excluded by a clear contract. Introduce a wrapper, configuration knob,
retry, hash, registry or abstraction only to solve a demonstrated requirement.
SHA-256 manifests and checksums are not routine review or persistence scaffolding;
use them only for an actual integrity/content-identity requirement. Do not delete
existing required integrity checks merely because this skill warns against excess.

Consider algorithmic cost, repeated queries, copying and resource growth for the
expected input sizes. Remove obvious waste; measure before speculative tuning or
claiming a speedup. Avoid opaque cleverness and unneeded dependency frameworks.

## Work within ownership, then hand off

You are not alone in a shared checkout. Preserve others' edits and arrange file
transfers before overlapping work, including tests and source docstrings. A
single primary may assign bounded internal workers when authorized; peer-host
roles remain the user's assignments. Keep short dependent work local.

Run the relevant required lint, type, format and tests. Inspect the actual unit
and module behavior, including failure/boundary cases; a green mock-only suite
does not establish integration. Test changes standalone and in the affected
combined scope when fixture/import isolation matters.
Check the actual case coverage against requested behavior before handoff. For
batch updates, a realistic large-input case and null/empty, one/two, partial/full,
invalid/failure cases need contract-derived outcomes or an explicit applicability
reason; a passing small example does not cover the collection boundary.

Give the evaluator the requirement/design contract, actual diff and relevant
new files, commands/results and known limitations. A commit plus its dirty patch,
reviewed file list or a named stable copy is normally sufficient; no hash ledger.
The evaluator can use code-review and focused design/state/test reasoning. It is
an independent role, not the implementer's approval step or a mandatory new skill
per role. Keep its initial judgment independent of your preferred conclusion.

Respond to findings with a repair or a reasoned disagreement and evidence. An
assigned non-author verifier closes repaired findings; author self-checks remain
self-checks. Target one complete initial review, then only affected rechecks.
Deliver a concise account of the architecture choice, implemented behavior,
unit/integration results and any remaining required evidence.
