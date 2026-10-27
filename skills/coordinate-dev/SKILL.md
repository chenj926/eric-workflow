---
name: coordinate-dev
description: Coordinate authorized software work across internal Codex workers or user-assigned peer hosts. Use with develop when delivery crosses role, host, or ownership boundaries.
---

# Coordinate software delivery

This is a collaboration method, not an external framework, manager, scheduler,
or runtime daemon. It connects a software task's delivery stages to the actual
participants and tools available. `develop` owns the engineering lifecycle;
`coordinate` describes the generic role and communication protocol. This skill
adds bounded software handoffs and integration between them.

Use it when the user has assigned peer hosts or when useful, authorized internal
work can be separated. Do not create a team or delegate merely because the task
uses multiple skills. Keep short, coupled work with its current owner. Use
`decide` or equivalent reasoning when delegation, sequencing, or ownership would
change the next step. Read [modes and examples](references/modes.md) for the two
operating modes and a compact handoff template.

## Choose the assigned mode

1. **One host:** one Codex primary owns the task contract, architecture and
   integration; it may delegate bounded work to internal workers when authorized.
2. **Assigned peers:** the user names separate Codex/Claude/Gemini hosts and
   their roles or communication path. Each host performs its assigned role and
   may use local subagents only within that role and its actual tool authority.

If the assignment or communication path is missing and affects the work, recover
it from current instructions or ask for only the essential missing detail. Do
not silently appoint a coordinator, reassign a peer, or substitute a provider.

## Keep the primary technically engaged

Within its assigned scope, the primary owns a continuing investigation and
delivery thread. Personally inspect the core sources, frame the question and
working hypotheses, set acceptance criteria, and form a provisional plan before
delegating. Retain consequential architecture decisions and cross-branch
integration; a Sol research branch does not take over the primary's judgment.

Give workers bounded questions, contracts, raw inputs, allowed paths and evidence
requirements. While they work, advance useful independent primary work: inspect
a disputed mechanism, compare designs, resolve an interface or run a decisive
check. Respect file ownership. If no useful independent step is available, wait;
do not duplicate every worker or invent tasks to appear active.

Inspect actual returned artifacts and the evidence behind material claims. When
something is missing, name the violated contract or unanswered question and ask
for a reproduction, counterevidence or correction. Revise the plan and design
from what was learned; accept or reject on the combined evidence, within the
assigned acceptance authority. The primary must explain its technical decision
and unresolved limits, not merely forward reports or count votes. Its own work
retains required non-author checks; peer roles remain as the user assigned them.

## Choose child models without changing the head

Keep the user's current head and reasoning setting. The user usually chooses
Astra; references to it helping or judging mean the current primary can work
directly, not that another Astra child or a model/effort switch is required.
For authorized children, use latest Luna/max for simplest direct work,
Terra/max for bounded medium-horizon or moderately complex work, and Sol/xhigh
for long-horizon coupled work. Use Sol/max for an identifiable deeper reasoning
need or costly unresolved failure. Judge coupling, uncertainty, consequences and
verification difficulty before cost, rather than habitually choosing cheap Terra
or Sol/max for reassurance. Long projects can mix a Sol thread with bounded
Terra slices; short coupled work can stay with the head.
Apply these defaults automatically. The primary may override a future dispatch
within explicit user constraints without changing task defaults or asking the
user to choose each worker. A started child's model stays fixed for that call.

When adversarial review is warranted, obtain independent judgments and bounded
challenges, then have the current primary adjudicate against the raw artifact and
acceptance criteria without preferring Sol. It may investigate the dispute or
produce a repair itself, preserving required non-author review. Read
[model routing and adversarial review](references/model-routing.md) for selection,
availability and judgment details. Resolve current versions from host evidence;
record consequential choices and keep unavailable independent gates visible.

## Bound work and hand it off

Delegate a subtask only when it has a clear outcome, bounded ownership and a
useful validation path. Keep concurrent edits on disjoint files. Name shared
dependencies and serialize ownership transfers: for example, a docs writer must
not edit source docstrings while the source owner is changing that file. Transfer
the exact file before that work starts. Writers own their assigned prose; code
owners repair behavior; reviewers own their findings. A technical promise that
changes during writing returns to its source owner for confirmation.

A useful handoff identifies:

- the task contract, expected behavior and architecture boundary;
- who assigned it, current parent/host and the acceptance owner;
- exact input artifact/version, allowed edit paths and read-only paths;
- dependencies, file ownership and any required order or transfer;
- deliverable, recipient and canonical record;
- checks and evidence expected, including real components versus substitutes;
- a stop condition and whether further delegation is prohibited;
- for internal workers, the observed model/effort pair, why that task needs it,
  and the available dispatch mechanism, within current user/host authority.

Do not allocate one worker per skill or let children recursively dispatch unless
orchestration was explicitly assigned. Do not assume that an unsupported CLI,
model, peer, integration or delivery API exists. If local delegation is
unavailable, continue the same authorized scope directly when that does not
remove a required independence boundary; record the actual route used.

## Preserve review and acceptance boundaries

The host that receives a child inspects its actual artifact and evidence before
integration or updating a shared record; a summary or green test count is not
acceptance. In peer work, each host inspects local-child results and owns its
own attributed shared update. No host manages or reassigns other hosts by
default. A coordinator may track dependencies and handoffs; the user must
explicitly delegate any authority to assign or change roles. The coordinator
title alone grants no such authority and does not transfer ownership of other
hosts' technical conclusions. No host rewrites a peer reviewer's findings as
its own conclusion.

An internal worker's review does not silently replace a named independent peer
review or a required reviewer count. Preserve the collection's adopted
high-impact workflow: two distinct non-author broad reviewers for one initial
round, unless the user or project explicitly overrides it. Do not add fixed
review rounds; recheck affected conclusions after actual repairs. If an assigned
reviewer or required count is missing, report the gap and keep useful authorized
work moving. The author doing the work cannot label that work independent review.

Use the chosen communication path at real handoff points. Shared files provide
checkpoints when participants read and write them; they do not send notifications
or wake peers. Distinguish prepared, delivered, read, acknowledged and accepted.
External posts require an available, authorized transport. Identify the reviewed
artifact with a stable commit/diff or named files, not a routine hash manifest.

When called from `develop`, return the bounded result and evidence to the stage
owner; resume that delivery flow from the current stage. Do not restart `develop`
inside a child or turn this skill into a competing lifecycle controller. Let the
assigned acceptance owner decide completion.
