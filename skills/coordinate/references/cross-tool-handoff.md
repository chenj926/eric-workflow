# Internal workers and peer-host collaboration

A host is the application/session; a model is its execution choice; a skill is a
method. Selecting a skill does not launch another host or transfer chat history.
The same collaboration protocol applies to every assigned participant.

## One coding host

The authorized primary keeps the task contract, architecture and integration.
Keep a small coupled change local. When permitted and useful, send a bounded
independent task to an internal worker: source investigation, a component with
clear contracts, or tests in separate owned files. Give goal, inputs, paths,
output, checks and stop condition. Keep the user's head model and reasoning.
The usual Astra head may work directly on hard decisions or disputes; no extra
Astra child is implied. Use latest Luna/max for simplest direct children,
Terra/max for bounded medium-horizon or moderately complex work, and Sol/xhigh
for long-horizon coupled work, with max for a concrete deeper reasoning need.
Judge coupling, uncertainty, consequences and verification before cost. In
adversarial review, the current primary judges evidence without favoring Sol;
its own work retains required non-author checks. Resolve supported child pairs
without changing peer roles or the shared budget.
Apply defaults automatically. The primary may override a later dispatch within
user constraints; a one-call override leaves task defaults intact.
Do not allocate a worker per skill or parallelize overlapping edits.

A non-author evaluator checks the combined artifact when independent evaluation
is required. Author self-checks and worker summaries do not replace its judgment.
Children report back to the primary; they do not create further workers unless
explicitly given orchestration authority. The primary remains responsible for
integration and any acceptance already assigned to it.

## Existing Codex / Claude / Gemini peers

Use the user's actual roles and chosen communication path. For example, Codex
may implement, Claude may evaluate, and Gemini may write docs. Each enters its
own role, reads the shared task and relevant updates, performs authorized work,
and writes its own section/findings. None becomes manager by loading coordinate.
A separate coordinator is optional and must be assigned; it does not own other
agents' technical conclusions by default.

Read updates on entry, before editing shared material or handing off, when a
dependency blocks work and before claiming completion. Reading and writing a
shared file is enough for a checkpoint-based protocol when all participants have
access; it provides no automatic wakeup. Without shared access or an authorized
message tool, ask the user to relay a prepared handoff. Do not invent delivery,
acknowledgment, a running peer, or permission to post to external services.

Keep concurrent writers on disjoint paths. A writer changing source docstrings
needs the same file transfer as any source author. Ownership transfer must be
visible before work starts. Use separate worktrees only when actual overlap or
isolation warrants them, not for every task.

## Give the evaluator a reproducible target

Provide the task/architecture contract, actual changed code and new files,
unit and module integration evidence, and known failures. A commit plus relevant
staged/unstaged changes and untracked files is normally enough. If the author
continues changing the same files, pause those edits or use a named stable copy.
Choose the simplest identification that avoids reviewing the wrong material;
no routine SHA-256 manifests, archives or extra evidence registry.

The evaluator forms criteria from requirements and raw materials before the
preferred conclusion or other reviews. It inspects the actual candidate and
owns its findings. If it also edits implementation, those repairs need a
non-author verifier when independent acceptance is required. A provider switch
alone does not remove bias or establish correctness.

## Repair, writing and completion

The implementer responds to a finding with a repair or counterevidence. Its
response is addressed, not independently verified. The assigned verifier checks
the changed artifact and affected conclusions. Use the agreed reviewer count;
several review lenses can fit one complete initial pass.

A documentation writer checks actual contracts and preserves units, types,
exceptions and evidence limits. If it changes a technical promise or doctest,
return that affected claim to the responsible owner; unchanged code does not
need another full review cycle. Report an unavailable required peer and continue
independent scoped work; substituting its role requires existing authority or
user direction.
