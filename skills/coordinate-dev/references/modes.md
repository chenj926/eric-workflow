# Modes and handoffs

Use these examples to apply the two modes in `SKILL.md`. They illustrate
ownership and dependencies; they do not assign roles in a real task.

## One Codex host with internal workers

The primary actively develops the end-to-end contract, research/plan, architecture
and integration from personally inspected evidence. It may assign a read-only
source investigation and a disjoint implementation or test slice when those
outputs can be combined at a known boundary. Short coupled
changes stay local. A worker returns to its parent; it does not create a second
team or assign work to another host. The primary continues useful independent
technical work, checks actual returned artifacts, demands specific missing
evidence or corrections, and reassesses the plan before accepting the combined
result. Delegating a branch retains the primary's technical responsibility.

**Example:** Codex is assigned a map import feature. The primary owns the service
contract and final composition. If the import parser is independent, an internal
worker may own `parser.py` and its unit tests while another read-only worker
traces the database adapter contract. The primary resolves the interface first,
then integrates the parser with the real service, runs module tests, inspects
both deliverables and rechecks their interaction. If policy requires independent
review, a non-author reviews the integrated candidate; worker self-review and
the primary's inspection do not replace that gate.

The head retains the user's selected model and reasoning. It may work directly
on difficult contracts or disputes; the user's usual Astra head does not imply
an extra Astra child. Use latest Luna/max for simplest direct children,
Terra/max for bounded medium-horizon or moderately complex work, and Sol/xhigh
for long-horizon coupled work, with max for a concrete deeper reasoning need.
Adversarial children first judge independently; the primary settles consequential
disputes against evidence without preferring Sol. Preserve required non-author
review when the head authors the candidate.
Read [model routing](model-routing.md) for concrete selection and limits. State
the parent/recipient and actual resolved pair in the handoff; do not freeze a
changing version or assume a particular CLI or agent API is available.

## User-assigned peer hosts

The user establishes the hosts, roles, communication path, ownership and
acceptance owner. Each host stays in its role. Local subagents may help that host
with disjoint subtasks; the host inspects their work and writes its own attributed
update. Dependencies determine order: stabilize the contract before parallel
implementation; review the integrated artifact after it exists; update docs
against the resulting behavior. A later repair returns to the developer, and
the assigned reviewer checks the affected correction.

**Example:** the user assigns Codex A as developer, Claude B as reviewer and
Gemini C as documentation writer. A owns implementation and tests. B receives
the task, actual candidate and evidence read-only, then owns the findings. C owns
the README after the contract is stable. If C needs to change source docstrings,
the source owner transfers those exact files first. A responds to B's findings;
B's judgments remain B's. Each host may use its own authorized local workers,
but none can manage or reassign the other named hosts. The user-designated
acceptance owner records the final decision.

The adopted gate is two distinct non-author broad reviewers, not necessarily
reviewers on different hosts or providers. A focused specialist child's output
does not automatically count as one of those reviews. A local non-author
reviewer can count only when the assigned role, independence and broad scope
meet the gate and user/project requirements permit that arrangement. If Claude
B (or another peer/session) was specifically named, a local child cannot
silently substitute for that reviewer; report the missing peer if unavailable.

## Compact internal-worker handoff

```text
Outcome / acceptance examples:
Contract and architecture boundary:
Assigned by / current parent / recipient:
Input artifact and known negative evidence:
Owned edit paths:
Read-only paths:
Dependencies, interface and ownership transfers:
Expected output and canonical return location:
Validation commands, environment and evidence boundary:
Task coupling, uncertainty, consequences / model and effort / capability source:
Shared call allowance and current head model/reasoning (unchanged):
Stop condition / further delegation allowed?:
Acceptance owner and remaining independent gates:
```

Trim fields that do not apply, but retain exact file boundaries and the return
path. For a peer-host handoff, use the user's shared record/channel and assigned
roles instead of treating this internal-worker template as permission to launch
or contact a peer. A written update is not delivery or acknowledgement unless
the chosen transport proves it.
