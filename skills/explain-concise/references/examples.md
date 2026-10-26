# Concise explanation examples

These are fictional cases used to illustrate selection and shaping. Check the
actual source before reusing any claim from them.

## A long research result, explained for a decision

Source: a five-iteration investigation into why reconstructed points miss the
reference mesh by more than a 4 cm gate. The user asks whether to start on a fix.

Weak:

> We ran five iterations. First we studied depth noise, then tried bilateral and
> temporal filtering, then looked at IMU fusion and pose estimation. We also
> compared several meshing settings. Overall the pipeline is robust and the new
> registration step works well.

It narrates the process instead of answering, says "robust" without support,
upgrades a two-capture trial into "works well", and drops the caveat that changes
how the metric should be read.

Useful when the record supports each sentence:

> Most residuals above 4 cm come from camera pose drift between frames, not from
> depth noise.
>
> - Depth noise stays under about 1 cm within 3 m, so better depth filtering will
>   barely move the gate.
> - Drift grows with capture length; the largest residuals occur late in long captures.
> - Some failures are not sensor errors: thin parts such as chair legs are missing
>   from the reference mesh, so they fail the gate under any pose.
>
> Proposed fix: re-register keyframes. Tested on two recorded captures only; no
> live-device run yet. Left out: four rejected alternatives and per-iteration
> detail.

The answer comes first, each chunk bears on the decision, the thin-object caveat
stops the user from chasing the wrong cause, and the status of the fix is intact.

## A mechanism in a few sentences

Question: "What does the region revision check do?"

Distorting: `It prevents conflicting edits.` A reader can infer locking or merging,
and neither happens.

Useful:

> Each region stores a revision number. An edit carries the revision it started
> from, and the save is rejected if the stored revision has changed since then;
> the client must reload and reapply. It does not lock the region or merge edits:
> two people can still edit in parallel, and the later save is refused.
> Example: A saves revision 7, which becomes 8; B's edit based on 7 is then rejected.

The "does not" sentence is kept because it blocks the most likely wrong inference.
One concrete sequence replaces a paragraph of abstract description.

## Status that keeps its evidence limits

Weak: `The migration is done and tested.`

Useful when only fake-backed tests exist:

> Code and unit/module tests are done against the SQLite fake. Not yet checked:
> concurrent PostgreSQL transactions, which is the gate that decides whether the
> migration is safe to ship.

Shorter wording must not erase the one unmet gate the user's next decision
depends on.

## A long document, map first

For a long plan, start with its structure rather than its first section:

> The plan has three parts: why scans drift (diagnosis), a keyframe registration
> design, and a staged rollout behind a flag. The design depends on the diagnosis;
> the rollout only on the design's interface. For today's review you need the
> design's interface and its two open questions.

Then explain only that part. The user can ask for the others.
