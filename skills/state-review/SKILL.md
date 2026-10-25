---
name: state-review
description: Review state transitions, representation boundaries, effects, concurrency and resource growth in a code change. Use when correctness depends on a process over time or composition across owners.
---

# Review the process the program creates

Use this as a focused state/lifecycle review or to deepen a relevant concern in
a broad code-review. It does not imply an additional agent or review round.

Review the actual artifact and affected connections. Record its version,
including dirty and untracked content when relevant. Stay read-only unless
implementation is separately within scope. Distinguish existing conditions from
regressions, and send findings to the assigned decision owner.

Describe the process briefly: inputs, semantic values, operations, state owners,
effects and completion. Inspect the following only where the change gives a reason.

## Representation and meaning

Can a caller use the value without knowing field positions, storage containers
or incidental callbacks? Trace constructors, semantic operations and consumers.
Keep units, identity, coordinate frames, clock/source provenance and ordering
through transformations when they matter. A successful round trip alone cannot
prove compatibility if encoder and decoder share the same mistake.

Distinguish repeated domain policy from similar syntax. Consider one dispatch
owner for an actual extension axis; do not introduce registries or functional
machinery for a fixed case. Composition should preserve meaning without exposing
invalid intermediate states.

## State and effects

Trace the authoritative writer, aliases, legal transitions and terminal states.
Check what concurrent readers can observe, where work is admitted, and how stale
results, retries, cancellation and partial failure are handled. Look for mutations
hidden in queries and callbacks whose ordering changes correctness.

Analyze cleanup and rollback for resources actually touched. For growing work,
inspect queue bounds, retained history, retry termination and time/space cost.
Use the concrete workload and failure scenario; do not invent performance
blockers from asymptotic notation alone.

## Evidence and findings

Check invariants through meaningful event sequences. Useful relationships may
include idempotence, order preservation, conservation, round trips, and allowed
independent updates. Select the ones the contract promises. Serialized fakes do
not prove real transactions or concurrency; self-consistent simulations do not
establish external protocol or device correctness.

For each material finding give the artifact/location, violated invariant or
reasoning cost, concrete consequence, smallest credible correction and closure
check. Include ordinary correctness, compatibility, security and failure behavior
where affected; an abstraction lens does not replace broad review.

Do not force purity, recursion or higher-order functions. Accept a different
repair that meets the contract. Report no findings when warranted, with scope
and evidence limits. Only the assigned verifier closes a finding after inspecting
the repaired version; the author's response is not itself independent acceptance.
