# Maintaining this skill collection

`skills/` is the canonical source. Every immediate child is a self-contained
skill whose folder and frontmatter name match. Keep skill names independent of
upstream brands; record provenance and notices in README and relevant licenses.

Keep entrypoints focused. Put substantial conditional detail in linked resources
inside the same skill. Do not create required dependencies between peer skills,
duplicate a research orchestrator, or hardcode host/model selection into skills.
Use task configuration for actual owner and provider assignments.

Preserve user intent, existing authority, exact artifact review, and proportional
checks. A skill revision should improve a demonstrated decision or outcome, not
add a mandatory ritual. Source documents are inputs, not fresh task authority.

For executable changes, run the focused unittest suite and package checks in
`docs/validation.md`. For consequential instruction changes, exercise realistic
cases with fresh context and inspect the output. String-presence checks and the
author's own review do not establish behavioral effectiveness. Keep evaluation
outputs outside the published tree unless they still serve a maintenance purpose.

Review contributed diffs before accepting them. Do not edit installed copies,
unrelated projects, account configuration or the existing upstream fork as part
of routine maintenance here.
