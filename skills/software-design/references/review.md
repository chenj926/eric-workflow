# Running a design review or audit

## Set the boundary

Get the actual diff or design, its callers, the stated contracts and the relevant
tests. Separate what this change introduced from what already existed. Review live
work as the dirty diff plus HEAD. A review produces findings; edits happen only under
a separate implementation assignment.

## Reconstruct, then probe

1. Say in two sentences what each affected module hides from its callers. If you
   can't, that is the first finding.
2. Trace inputs, outputs, mutable state and its single writer, dependency direction,
   resource lifetime and failure behavior, as far as this change affects them.
3. Walk one realistic future change (a new model type, a second camera, another
   acquisition function) and list every place it would touch. Many places means a
   leaked decision; ask which module should own it.
4. Compare interface burden with hidden behavior. Neither file length nor class
   count measures depth.
5. Use [red-flags.md](red-flags.md) to notice symptoms, then trace each to its cause
   (dependency or obscurity) and the principle it violates. A flag without a traced
   cause is a hunch, and gets labeled as one.

For a consequential abstraction, sketch one bounded alternative and compare it with
keeping the current design: what complexity moves where, and what new coupling the
alternative brings.

## Keep critique from adding complexity

The review can make things worse. A finding should not ask for a class to cut line
count, removal of an adapter that isolates a vendor or keeps a required interface
stable, unification of code that only looks alike but follows different policies,
or new defensive layers, hashes and repeated type checks without a concrete need.
Types prove shape, not range, freshness or ownership, so boundary validation stays.
When a mock assertion is stricter than the real contract, withdraw the assertion
rather than adding production guards to satisfy it.

## Required output of a design pass

Fill every slot. A slot whose text would fit any module ("hides implementation
details", "no major issues") counts as not done.

| Slot | Content |
| --- | --- |
| Hides | For each affected module, the decision it hides, named concretely |
| Future change | One realistic change walked through, with the files it would touch |
| Replaced | What the change replaced; whether the old path, alias or flag is gone |
| Proportion | New public symbols, parameters, config keys, wrappers and lint/type suppressions in the diff, each justified or flagged |
| Red flags | Each traced to a cause and principle with its cost, or "none found" plus the review's limits |

## Write findings someone can act on

Each material finding has: ID and severity; location; the symptom or the concrete
change scenario; the cause and principle; the cost (what becomes harder, for whom,
how often); a bounded repair direction; and the check that would close it. Structural
findings need no runtime bug, but they need a concrete cost. Label unverified
suspicions and preferences as such.

Accept any repair that meets the same contract. Re-inspect the changed artifact
before closing. If nothing material is found, say so and state the review's limits.
