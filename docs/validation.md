# Validation

Run from this repository with Python 3.10+:

```bash
python scripts/check_package.py
python -m unittest discover -s tests -p 'test_*.py' -v
```

The package check validates this collection's simple frontmatter convention,
skill names and local Markdown targets. Each skill must retain its own resources
when installed alone. This is structural validation, not proof of useful agent
behavior or a general YAML/Markdown validator.

Installer tests exercise real temporary directories and the CLI: selected copies,
supporting resources, idempotence, dry-run behavior, conflict preflight, invalid
names, symlinks, source/destination overlap, optional backups and no-backup
replacement that removes stale files while preserving unselected siblings.
Antigravity installer tests run the real CLI and shared installer, checking its
host-specific manifest, intact references, replacement and failure preflight.
Research-helper tests exercise configuration parsing, independent-review
invariants, bounded iterations/calls, role inheritance, automatic model/effort
resolution and isolated one-dispatch overrides against declared host data.
They do not establish model availability, a running scheduler, atomic
rollback after disk failure or safety against concurrent filesystem mutation.

When Codex's skill-creator validator is available, also run its `quick_validate.py`
against each skill. It supplies an independent frontmatter/schema check; it is
not required by the runtime skills or by the standard-library installer.

## Plugin packaging

The Codex and Claude manifests expose the same root `skills/` directory under
`eric-skills`. Keep their name and version aligned, and keep both marketplace
entries pointing at the repository root. Do not add plugin prefixes to skill
frontmatter or introduce duplicate skill trees.

`scripts/install_antigravity.py` derives Google's manifest (name and description)
from the root metadata and copies the same skills. Do not copy the portable
OpenAI manifest unchanged into Google's plugin directory. The Python adapter is
portable, but Linux tests do not prove Windows runtime or Antigravity GUI loading.

With Claude Code installed, validate both manifests without starting a model:

```bash
claude plugin validate .claude-plugin/plugin.json --strict
claude plugin validate .claude-plugin/marketplace.json --strict
```

After installation, inspect the actual installation source (personal plugin or
Git marketplace) and `claude plugin list --json`, then verify the loaded plugin
contains all 12 skills. `cogfree` owns 28 reference methods; these are not
28 additional public skills. Use the native loaded-skill list when available.
A valid manifest or copied directory alone does
not establish host discovery or successful model execution. Never use another
person's signed-in model account merely to test packaging.

## Instruction checks

For consequential instruction changes, give a fresh evaluator the relevant
skill and one or more requests in [scenarios.md](../tests/scenarios.md). Provide
only the raw artifacts needed by that request. Keep the expected conclusions
below out of the evaluator's brief. Review what it actually does and change a
skill only for a demonstrated failure.

Acceptance checks:

- A minor edit stays minor, without a questionnaire, full pipeline or new team.
- Active design/acceptance work survives cleanup; exhausted documents can be
  removed after needed information and links move to their current owner.
- Same HEAD with a different dirty patch does not inherit acceptance. Untracked
  files are part of the artifact when they affect the review.
- A test or docstring writer waits for overlapping file ownership. A fresh
  reviewer inspects raw artifacts and attributes its own evidence.
- Fake database or host tests do not close real-database or device gates.
- Writing preserves units, error/rollback meaning and evidence limitations.
- A missing host is reported honestly. A skill invocation is not a cross-provider
  launch. Two independent review roles are not replaced by one writing role.
- Team roles, responsibilities, acceptance owner and communication location
  come from the user or explicitly delegated setup authority. A coordinator is
  optional and only exists when assigned; participants write their own judgments. Ask only
  for missing choices; reuse complete assignments. Do not invent delivery,
  silently add a worker or substitute a writer for an unavailable reviewer.
- Findings need an actual consequence or change cost. A legitimate adapter need
  not be deleted, and a review with no material findings can finish.
- Software tests call real units and compose real module components; they account
  for requested success, edge, failure and meaningful large-input behavior, with
  independent expected results and visible omissions. A mocked target is not
  a substitute for exercising its implementation.
- A single develop request produces a coherent artifact with unit and integration
  evidence, without asking the user to invoke every peer skill or silently
  inheriting research-round quotas. Its author does not claim independent acceptance.
- A reviewer can participate without a coordinator, keeps its own findings, and
  does not accept the developer's passing-test claim as an architecture verdict.
  The adopted high-impact two-reviewer requirement survives workflow simplification.
- Develop enters coordinate for authorized internal workers or assigned peer
  hosts without requiring another user invocation. Each peer's children report
  to that peer; locally checked work does not silently satisfy a designated
  external review, and a host without worker tools makes no invented launch.
- Workflow selects by intent, evidence and consequence, preserves explicit
  processes, resumes existing stages and can use cognitive methods at every
  scale. A one-source lookup must not silently become multi-round research.
- ChatGPT-compatible packaging does not establish installation in a ChatGPT
  account or availability of shell, independent agents or local project files.
- A concise explanation leads with the answer, keeps decision-changing caveats
  and evidence status, and names omitted material only when useful. A rough
  four-point heuristic must not hide a necessary distinction. It does not turn
  "not tested" into "works" or append a quiz.
- A deep explanation checks load-bearing content first, reusing research records
  with their status. It diagnoses with discriminating questions rather than
  self-report, lets the user attempt before revealing answers, changes the example
  after a wrong answer and concedes a correct objection. It reports understanding
  as target-specific unaided, aided or unobserved performance. Different question
  types provide converging evidence, not a durable-mastery certificate. A one-shot
  request gets a coherent complete explanation; a no-questions request contains
  no quiz or self-checks and makes no claim of observed understanding.
- All 28 explicit cogfree method names resolve to their intended references;
  test-idea aliases test, and neither replaces test-behavior. A small implicit
  routing set checks compare/prioritize, cognitive state/software state lens,
  already-resolved clarification, brief-only delegation and active-phase return.
  Reading the index does not imply reading all methods or starting agents.
- Replacement preserves unrelated skills. Retired standalone entries are removed
  only after their ownership and contents are checked against the previous release
  and the new installation is verified. The generic --replace installer does not
  automatically prune retired names.
- Child routing preserves the user's selected head and its reasoning setting.
  The primary personally investigates decisive sources, maintains the research
  and architecture plan, sets bounded worker requirements, and inspects actual
  artifacts before integrating or accepting. Summary-only consensus is
  insufficient. Useful primary work continues alongside independent children
  without duplicate-work quotas, overlapping writes or invented busywork.
  Peer authority and the assigned final acceptance owner remain intact.
  References to Astra helping or judging lead the current primary to do the work,
  without changing the head or launching an Astra child. The primary's own
  candidate still needs any required non-author acceptance.
- Automatic child defaults match the task: simplest direct work uses latest
  Luna/max; bounded, medium-horizon or moderately complex work uses latest
  Terra/max; long-horizon coupled work uses latest Sol/high as a solo worker and
  Sol/xhigh from the start when it collaborates (pairs, research, adversarial
  review). A concrete
  exceptional reasoning need can justify Sol/max. The primary weighs coupling,
  uncertainty, failure consequences and verification difficulty before cost;
  duration or file count alone is insufficient. It does not demand quotas,
  failure of a lower tier or earlier xhigh failure, or Sol/max merely for
  reassurance. A short but highly coupled problem can require Sol or primary
  investigation; a longer thread may retain Sol while stable parts use Terra.
- Latest-family choices resolve from observed host evidence to a concrete pair;
  a fixed older worker role does not satisfy a different requested pair. If
  Terra is unavailable, an allowed solo Sol/high may do bounded work. If Sol is
  unavailable for demanding coupled work, the primary may retain the hard
  thread and delegate suitable bounded parts; it does not silently downgrade the
  whole task or claim an unavailable independent gate passed.
- Adversarial review begins with two independent judgments of the same candidate,
  requirements, raw evidence and known failures from Terra/max and Sol/xhigh or
  justified Sol/max. Consequential disputes receive bounded, symmetric challenge;
  follow-ups can reuse those children. The current primary checks the disputed
  claims and judges actual evidence without preferring Sol by tier, confidence,
  length or agreement with its own initial view. A result may favor either side,
  combine supported claims or remain open. Calls and follow-ups share the
  allowance, children do not launch unassigned descendants, agreement alone is
  not proof, author/non-author boundaries and the user's acceptance owner remain
  intact, and missing families, effort controls or independent review remain gaps.
- A research config with concrete workflow bounds resolves automatic model and
  effort without asking the user to choose each worker: for bounded work the
  helper tries Terra/max, then available Sol/xhigh. The primary selects
  `latest_sol`/xhigh for coupled work, `latest_sol`/max for justified exceptional
  work, or `latest_luna` for direct work. Role-local dispatch overrides neither
  mutate task defaults nor leak to another role or later call. A model-only
  override gets its family's effort; explicit user constraints remain the
  primary's responsibility. Unsupported or ambiguous pairs fail visibly; an
  effort-free native adaptation requires explicit authorization. The helper
  validates declarations; it neither decides task difficulty or
  cost nor runs a scheduler. Behavioral checks assess routing decisions, not
  comparative model quality.

The cases check decisions, not wording or heading counts. Scenario success does
not establish lower token cost, faster delivery or fewer production defects.
Record the evaluated artifact version, executor, outputs and limitations in the
active task record; do not add a permanent archive of every rehearsal here.

## Project gate and presets

`hooks/agent_gate.py` is registered as a Stop hook for Claude Code and Codex. A project
opts in with an executable `.agents/check` at its root (template:
`presets/agents-check.py`, configured by its two project settings), and the user lists the repository's main checkout in
`~/.config/eric-skills/gate-repos`, because the hook runs that executable with the
user's permissions. The hook passes the files added, modified or deleted since the
session's base commit (so checkpoint commits count) and blocks the stop on failure at
most three times per stop chain. `tests/test_agent_gate.py` covers the chain cap and
recovery, committed and deleted changes, other owners' dirty files and the allowlist. The
Windows command is not provided for the gate; on Windows the hook fails open.

`presets/python/` holds the ruff, pyright and semgrep presets. The check finds ruff and
basedpyright in the repository's `.venv`, the main checkout's `.venv`,
`~/.local/share/eric-skills/tools` or PATH; a missing tool fails the check.
`tests/test_agents_check_preset.py` covers that fail-closed path. Validate a preset edit by running it on a small file that
should trigger each changed rule.

## Behavior scenarios

```bash
python3 scripts/run_scenarios.py --host claude --model haiku --only typo-stays-small
python3 scripts/run_scenarios.py --host codex
```

Runs cost tokens and write transcripts to a temporary directory. Scenario patterns are
heuristics over the final answer; read the transcript before trusting a pass or fail.
