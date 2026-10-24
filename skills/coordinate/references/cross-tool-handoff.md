# Handoffs across hosts

Keep one task owner and acceptance record. A host is the application/session
running the work; a model is an execution choice within that host. A skill defines
a method and can be loaded by different hosts. Selecting a skill does not start
another provider or transfer conversation history.

## Follow the agreed assignments

Record task, owner/session, host/model if relevant, allowed files/actions, artifact
version, deliverable and acceptance owner. A common preference is a development
host, an independent reviewing host and a writing host; use the user's actual
choices and reuse settled assignments. Ask for missing roles, sessions or the
communication location instead of silently creating a team. The coordinator and
acceptance owner are separate assignments; neither follows from the host name.
Distinct review sessions can share a provider. The writer does not
automatically fulfill an independent technical-review requirement.

Use the specified shared record and delivery channel. Check accessibility across
machines, record who may write which sections, and distinguish prepared, delivered
and acknowledged handoffs. Without an available authorized channel, give the user
a copyable handoff; do not claim another session has received it or is watching
a Markdown file. A change of role or host needs user direction unless already
covered by explicitly delegated assignment authority.

Keep source and test writers sequential on shared files. Separate worktrees are
useful when concurrent implementation cannot have disjoint ownership; integrate
and check the actual combined result before accepting it. Do not manufacture
worktrees or agents for a small task.

## Send a reproducible artifact

For committed work, name the full commit and relevant base. For uncommitted work,
include the base commit plus both staged and unstaged changes, and the actual
untracked files in scope. A Git diff alone omits untracked files. Prefer a frozen
snapshot or patch with an explicit manifest when the developer will keep working.
Exclude secrets, unrelated edits and private source outside the review scope.

Record the version of the snapshot itself, such as an archive digest. A digest
identifies bytes; it does not show that a reviewer inspected them. During review,
do not change the artifact and pretend the same HEAD makes it unchanged.

## Transfer and accept

The reviewer receives the request, constraints, raw artifact, tests and known
negative evidence. Have them establish their own assessment rather than approve
the author's preferred conclusion. Return concrete findings and limits to the
implementation owner. Only the assigned verifier closes addressed findings after
inspecting the resulting artifact.

After the writer changes docs or docstrings, compare the promises and examples
with code. Return materially changed claims to their technical owner and rerun
checks affected by doctests, directives or generated documentation. A purely
editorial change needs a proportionate inspection, not another full review cycle.

If a required host cannot run, say so. Keep preparing artifacts and other work
within scope; use an alternative only when compatible with the user's assignment.
Never label another provider's output as a run by the requested one.
