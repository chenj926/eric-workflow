---
name: design-review
description: Review a code diff or design for unnecessary complexity, information leakage, unclear ownership, and brittle contracts using A Philosophy of Software Design. Use for evidence-backed maintainability critique, not routine formatting or automatic refactoring.
---

# Software design review

Find changes that make the system easier to understand and safely change.
Use this for a focused design question or to deepen an actual concern in a broad
code-review. It does not require another agent or a separate approval round.
Red flags guide investigation; they are not a violation count or a requirement
to rewrite working abstractions. Read [red flags and counterexamples](references/red-flags.md)
when applying a particular heuristic or checking its meaning.

## Establish the review boundary

Identify whether the request concerns existing behavior, a new feature, a new
module, a refactor or a migration. Obtain the actual proposed diff/design,
current callers, stated contracts and relevant tests. Separate pre-existing
conditions from this change and inspect the connections the change affects.
For live dirty work, identify the reviewed delta as well as HEAD.

Respect the requested action: a review produces findings; make changes only
within already authorized implementation scope. Apply actual project governance
when present. Supply findings to its decision owner; do not create a second
approval gate, waive existing requirements, or import approval rules from an
unrelated document. Missing project governance is not a reason to invent it.

## Reconstruct the responsibility

Explain briefly what the module hides from its callers. Trace inputs, outputs,
mutable state and its authoritative writer, dependency direction, resource
lifetime, and relevant failure behavior. Inspect identities, units, coordinate
frames or concurrency assumptions only when they affect this contract.

Ask what a realistic future change would require. If changing one policy needs
coordinated edits in several modules, locate the leaked knowledge. If splitting
a function forces readers to jump between fragments, consider keeping it
together. Compare interface burden with useful behavior hidden behind it;
neither file length nor class count establishes module depth.

## Investigate consequential signals

- Ownership and abstraction: duplicated policy, competing state writers,
  mixed general/special logic, execution-order modules and pass-through layers.
- Interface and writing: vague names, unclear concepts, exposed rare knobs,
  comments repeating operations, or interface docs hiding the contract among
  implementation steps. Document non-obvious invariants, reasons and failures.
- Errors and lifecycle: silent failure, false success, invalid state transitions,
  unnecessary partial states, and unclear cancellation/release responsibility.
- Tests and evidence: invented private state, an oracle copying production
  logic, substitutes hiding the boundary under review, or evidence overstating
  what ran. Passing tests alone do not establish good responsibility boundaries.

Use these angles where the artifact gives a reason; do not exhaust a checklist
for every small change. For a consequential abstraction decision, compare a
bounded alternative with keeping the current design. Explain where complexity
is removed or hidden and what new coupling the alternative introduces.

## Avoid critique that creates more complexity

Do not extract a class or framework solely for line count, eliminate every
wrapper, or unify coincidentally similar code with different policies. A short
adapter can isolate a vendor or stabilize a required interface. Do not enlarge
scope to remove compatibility that current callers still require.

Validate external/untrusted input and semantic invariants at their owning
boundary. Repeated checks on trusted internal typed values may be redundant,
but types alone do not prove range, freshness, ownership or runtime validity.
Do not add a SHA-256 manifest, defensive layer or repeated type check without a
concrete need; routine review should use an ordinary diff/version. Existing
integrity and trust requirements can justify such mechanisms. "Define errors out of existence" means
designing away invalid states or needless obligations, not swallowing failures.

Check whether a failing mock assertion is stronger than the actual contract.
Withdraw the assertion if better evidence refutes it; do not add production
guards just to satisfy it. Keep a deferred concern visible when its cost is
plausible but no actionable defect or superior boundary is established.

## Return actionable findings and stop

For each material finding give: ID/severity, artifact/location, observed symptom
or concrete change scenario, violated contract or demonstrated maintenance
cost, bounded repair direction, and a test or inspection that would close it.
Label unverified suspicions and preferences. Structural findings need not show a
runtime bug, but must explain a concrete dependency or comprehension problem.

Inspect the repaired diff and affected evidence before closing a finding; accept
another design that satisfies the same contract. End when the requested scope
has been reviewed and material issues are resolved or explicitly outstanding.
If none are found, say so and state review limits. Do not invent style blockers,
extra review rounds or an approval claim beyond the assigned decision role.
