# Choose a child model and a useful review depth

Keep the user's current head model and reasoning setting. The user usually
chooses Astra; "Astra helps" or "Astra judges" means the current primary works
directly. It does not require spawning an Astra child, changing the head to
Astra, or raising its reasoning setting. Peer roles and final acceptance remain
as assigned. A later explicit user choice takes precedence.

## Apply the default route automatically

The primary selects from these defaults; the user does not need to specify or
confirm a pair for every child. Within explicit user constraints, a one-dispatch
override takes precedence over a task profile, which takes precedence over this
table. The primary may revise its inferred model/effort choice for later work
as task complexity or evidence changes. Keep an override local to that dispatch
unless the task defaults are deliberately updated. Record consequential changes
and their reason in the existing handoff, without creating an approval ritual.

| Work | Codex child | Claude Code child | Examples |
| --- | --- | --- | --- |
| Simplest, direct task with explicit inputs and checks | Latest Luna, max | `haiku`, max | Extract named fields from supplied files; make an exact mechanical edit; run a specified command and return its output. |
| Medium-horizon or moderately complex work with bounded dependencies | Latest Terra, max | `sonnet`, max | Implement a module against stable contracts; investigate a bounded failure; review a scoped change with concrete evidence. |
| Long-horizon, tightly coupled work needing sustained judgment | Latest Sol, xhigh | `opus`, xhigh | Reconcile evolving cross-module contracts, investigate interacting hypotheses, or carry research through repeated evidence-driven revisions. |
| Long-horizon work with a concrete exceptional reasoning need | Latest Sol, max | `opus`, max | Resolve a difficult remaining contradiction, hard-to-verify invariant or costly failure mode that warrants deeper reasoning; name that need. |

In Claude Code pass `model` and `effort` on the Agent call or use the
`luna-worker`/`terra-worker`/`sol-worker` agents (and `astra-worker`/`astra-auditor` for user-chosen compositions); a model without the requested effort
runs at its highest supported level.

Choose from dependency coupling, uncertainty, failure consequences and how well
the result can be verified. Duration, file count and the word "review" do not
determine difficulty: a large mechanical change may be direct, while a tiny
concurrency change may need Sol or direct primary investigation. The long-horizon
route can also fit shorter work with comparably demanding coupled reasoning.
These are task defaults, not a measured universal model ranking.

Select a route that can meet the acceptance requirements, then weigh cost and
latency within the user's budget. Do not habitually pick Terra because it is
cheaper, or Sol/max to feel sure of completion. Neither price nor a bigger model
replaces evidence. A consequential choice needs a brief task-specific reason,
not a scorecard or a quota of each model. Sol need not wait for Terra to fail;
max needs an identifiable reasoning benefit, and need not wait for xhigh failure.
Reassess at a real change of evidence or scope; after resolving the hard part,
later bounded work may return to Terra or Luna.

The primary actively investigates, plans, designs and validates throughout its
assigned scope. It personally inspects decisive evidence and retains the overall
problem framing, architecture and synthesis while children handle bounded
branches. A long project can retain Sol for a coupled research branch and
Terra for stable implementation slices. Direct primary work does not consume a
child slot or create a child call, but still uses the task's overall resources.
An author-primary's self-check does not satisfy required independent acceptance.

## Resolve latest, then pin the pair

1. Read current tool/catalog capabilities or a verified runtime mapping. Resolve
   the latest **available** member of the chosen family there. Do not sort model
   strings, invent a `latest` API ID, or treat an old documentation example as
   current discovery. If several versions exist and their order is unknown,
   resolve that uncertainty before claiming a latest selection.
2. Resolve the concrete model and effort together: normally Luna/max, Terra/max,
   or Sol/xhigh, with Sol/max when justified. Apply task or dispatch overrides
   within user constraints; never apply these child settings to the head.
   Record their source and date in the existing task brief. Do not inherit an
   evaluator's xhigh into a Luna task or retain high from an old template.
3. Use a dispatch interface that actually supports both parameters. A fixed
   worker role is suitable only if its actual settings match. A supported CLI is
   an alternative when already available and authorized; passing a role prompt
   that says "be Terra" is not a model switch. Keep the host's sandbox and limits.
4. If Terra is unavailable, Sol/xhigh can perform bounded work within the task's
   budget and constraints. If Sol is unavailable for demanding coupled work,
   the primary can retain that thread and delegate suitable bounded parts to
   Terra; do not silently route the entire unresolved problem to Terra. Honor
   explicit model/effort pins. Report unavailable independent capabilities and
   continue useful permitted work without claiming those gates passed.

Pin the selected pair for that child invocation. Re-resolve when the next
dispatch changes, a real catalog change occurs or dispatch fails, not before
every tool call. A new choice cannot change an already-running child; replacing
it requires a new call within the same budget. Child task
profiles do not configure the head; never change global model settings to apply
this policy. Claude/Gemini peers can use these routes only if their real tools
expose them. Otherwise report the limitation and honor an already approved native
route, or continue within the assigned role without inventing cross-provider work.

## Adversarial review and primary adjudication

The primary chooses this mode for a concrete reason and reserves finite shared
calls, time and concurrency before starting. Do not expand an explicit budget
or launch hidden descendants. State what result would end the extra scrutiny.

1. Give one Terra/max and one Sol/xhigh or justified Sol/max child the same
   requirements, raw evidence, known failures and identifiable candidate,
   without each other's conclusions.
   Let each form its own judgment. If they produce alternatives instead of
   reviewing a candidate, those alternatives still need non-author acceptance.
2. Use bounded follow-ups to challenge consequential claims and disagreements.
   Give both sides the relevant source and counterarguments. Ask for a failure
   trace, counterexample, missing premise or discriminating check. The same two
   children can respond; use fresh critics only when a concrete gap warrants
   them. Do not manufacture objections or require an extra pair by default.
3. The current primary judges the evidence. Establish criteria against the raw
   artifact before crediting either conclusion. When practical, compare claims
   as A/B while retaining model attribution separately for traceability. Do not
   prefer Sol because of its tier, length, confidence, or similarity to the
   primary's initial view. Inspect or reproduce the disputed claim. The result
   may favor Terra, favor Sol, combine supported parts, or remain unresolved.
   When evidence is insufficient, identify the smallest useful check; do not
   choose a winner just to close the task.
4. The primary assigns bounded repairs and preserves required non-author checks,
   including for a new solution it writes itself. The user/peer acceptance owner
   retains their authority. A primary decision or two agreeing models is not
   independent proof. No separate Astra child is required for this judgment.

Count every actual child invocation and follow-up against the same task budget.
A fresh context, a
different model and a broad independent review are distinct properties: an
author's self-check or a narrow specialist cannot replace a required independent
broad reviewer. A missing family prevents claiming the dual-family mode finished.
Stop when the material questions are resolved or an explicit limit is reached;
report remaining uncertainty instead of adding recursive debate rounds.
