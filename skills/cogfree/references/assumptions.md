# Assumptions

List the premises that could change the decision if false. Separate supplied facts,
inferences and untested assumptions. For each material assumption, state the
consequence of being wrong and the smallest useful check. Prioritize by decision
impact; do not turn obvious background facts into a long checklist. Use available
sources before asking the user. Continue work that does not depend on an unresolved
premise, and do not report an assumption as established fact.

In research or software delivery, connect each material premise to its owning
decision or contract. Verify the few premises that could invalidate the next
step; return the result to that step instead of creating a second planning loop.
For example, determine whether null means rejection, no change or clearing from
the actual API before encoding it as a test oracle.

When you are here because a fix keeps failing, include the beliefs about the
environment, which are the usual culprits: the code you edited is the code that
runs (interpreter, installed package vs checkout, build cache, stale server); the
test actually reaches the path you changed; the input is what you think it is; the
error you are chasing is the first failure, not a downstream symptom. Check the
cheapest one first.
