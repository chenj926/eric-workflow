# Principles in depth

Contents: strategic investment · deep modules · information hiding · general-purpose
interfaces · layers · pulling complexity down · together or apart · errors · design
it twice · comments and names · obvious code · deciding what matters

Each section gives the idea, why it reduces complexity, and an example in the kinds
of code this collection is used on (ML pipelines, optimization research, real-time
capture). Examples are our applications, not the book's.

## Strategic investment

Tactical work optimizes for "this works now". Strategic work treats the design as
the product and working code as a consequence. The book's estimate is that steady
investment of about 10–20% pays for itself within months, because developers forget
their own code and pay for every obscurity on return. An agent forgets everything
between sessions, so the payback is faster.

Applied: when a task touches a module, fix the one thing in it that would most
confuse the next change (a vague name, a leaked format, a missing interface comment),
within scope. Larger cleanups go in the report.

## Deep modules

A module's cost is its interface: everything a caller must know. Its value is the
functionality behind it. Deep means a small interface over a lot of behavior.
Shallow modules, whose interface is about as complex as their body, add cost and
little value; many of them together ("classitis") multiply the interfaces a reader
must learn. A simple interface matters more than a simple implementation.

Example: a training pipeline exposes `fit_encoder(fold)`, `transform(fold, split)`
and `check_leakage(...)` to every experiment script. Each script must sequence them
correctly or leak targets across folds. A deeper design offers
`features(split, fold) -> frame` and keeps fold-aware encoding and leakage rules
inside. Callers can no longer get it wrong.

## Information hiding

Each module should own a few design decisions and keep them from everyone else.
Leakage is when one decision is known by several modules, so changing it means
coordinated edits (change amplification) and someone always forgets one (unknown
unknowns). A frequent cause is temporal decomposition: splitting code by the order
things happen (`load.py`, `clean.py`, `train.py`) so every stage knows the same
column layout. Split by knowledge instead: one module owns the schema.

Example: a capture system where the recorder, the RGB/depth matcher and the
exporter each assume the same timestamp clock and units. A change to the clock
source breaks two of them silently. One `FrameClock` owner converts once.

Limit: hide what callers don't need, not what they do. If every caller reaches
around the interface to get something, it belongs in the interface.

## General-purpose interfaces

Design the interface a little more general than today's single use, while the
implementation serves today's needs. General interfaces tend to be simpler and to
hide more, because they describe what the module does instead of who calls it. Ask:
what is the simplest interface covering all current uses? How many situations will
this method serve? Is it easy to use for today's need?

Example: a Bayesian optimization portfolio with `ei_for_hedge_arm_2()` and
`ucb_variant_for_gp_hedge()` versus one `acquisition(name).evaluate(X) -> values`.
The second lets the hedge logic stay ignorant of which functions exist.

Limit: generality is about the interface's shape, not features nobody asked for.

## Different layer, different abstraction

Adjacent layers that offer nearly the same interface are a sign that one of them adds
nothing. Pass-through methods (forward arguments to a similar signature) and
pass-through variables (a parameter threaded through five calls to reach the one
that uses it) both point to a missing or misplaced abstraction.

Example: `config` passed through `run → train_loop → epoch → step → scheduler`
only for the scheduler to read one field. Let the component that owns the schedule
receive it once at construction.

## Pull complexity downward

When some complexity is unavoidable, the module should absorb it rather than push
it onto every caller. Configuration parameters are often a way of not deciding:
the module could pick a good value or compute it, and instead every user must learn
the knob. Pull down only complexity that belongs to the module's own job.

## Together or apart

Bring code together when it shares information, when joining simplifies the
interface, or when it removes duplication. Separate general mechanism from
special-purpose policy. Method length is not the test; independence is. Two
functions that can only be understood by reading both are worse than one longer
function with a clear interface.

## Define errors out of existence

Every exception is part of an interface and a case every caller must think about.
Often the semantics can be chosen so the error case disappears: "ensure this key is
absent" instead of "delete, failing if missing"; Python slicing returns a shorter
sequence instead of raising on out-of-range bounds. Otherwise, mask the error at a
low level where it can be handled completely, or aggregate many errors into one
handler at a higher level. For rare unrecoverable states, crashing with a clear
message is simpler than threading recovery code everywhere.

This never means hiding a real failure. If the caller needs to know, it is not an
error to define away.

## Design it twice

The first idea is rarely the best, and agents almost always implement their first
idea. Before building any nontrivial interface, sketch at least one materially
different alternative and compare them on the interface a caller sees, what each
hides, and what a likely change would cost. Comparing also reveals what matters.
A team composition with two independent designers is this principle at scale.

## Comments and names as design tools

Write the interface comment before the implementation. If it needs many words, many
exceptions, or "and also", the abstraction is mixed. If a precise name will not come,
the entity probably does more than one thing. Interface comments say what a caller
needs: behavior, units, ownership, invariants, failure. Implementation comments say
why, not what. Names should be precise and used consistently: one name per concept,
and never one name for two concepts.

## Modifying existing code

Chapter 16. A mature system's design comes mostly from its changes, not its first
version, so each change either improves the design a little or degrades it. The
tactical habit is "what is the smallest change that does what I need?"; each such
change adds a special case, a dependency or a shim, and the losses accumulate. The
strategic goal: when the change is done, the system has the structure it would have
had if it had been designed from the start with this change in mind. Rethink whether
the current design is still right for the new requirement and refactor what the
change touches; if you are not making the design better you are probably making it
worse.

For agents this rules out the usual compatibility reflex inside a codebase: a renamed
function keeps no alias, a replaced path keeps no fallback branch, a new parameter
does not hide behind a flag that preserves the old behavior. Update every caller and
delete the old code in the same change. The book's own limit applies: when the
refactor would break people outside your control (a published API, a wire protocol,
stored data) or cost far more than the change, choose the cleanest option that fits
and report what remains. Comments belong next to the code they describe, not in the
commit log; check the diff for comments the change made stale.

## Obvious code

Code is obvious when a reader's first guess about it is correct. Things that work
against that: event-driven flow with no visible link from cause to handler, generic
containers (`tuple`, `dict`) carrying meaning in positions or keys, a declared type
that differs from the real one, code that violates reader expectations. Consistency
with neighboring code lets readers reuse what they already learned.

## Deciding what matters

Structure the system around what matters and push the rest out of sight. Look for
leverage. Minimize the number of things that matter and the number of places they
matter. Emphasize them through prominence (names, interface docs), repetition, and
centrality. Writing follows the same rule: a document is easy to read when a few key
ideas come first and every detail ties back to them.
