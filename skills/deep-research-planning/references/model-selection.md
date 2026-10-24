# Selecting an actual evaluator

`recommended_evaluator` is a policy placeholder. Follow the user's current
assignment and the host's routing rules before choosing a concrete model. Record
the observed provider/model identity and supported effort controls in the task
configuration. A model name or preference in this document cannot make a model
available on the user's account.

Use a suitable independent evaluator for the actual difficulty and cost of the
decision. Keep bounded factual work with the ordinary available tier; reserve a
stronger tier for ambiguous contracts or costly mistakes when local policy allows
it. Do not choose models from a stale vendor table or sort names to guess which
is newest. Use the host's observed catalog or a verified explicit mapping.

The task configuration can assign a native model within one host. Assigning a
foreign provider ID to a Codex subagent does not start Claude or Gemini. For a
cross-host evaluation, arrange a real separate session, give it the actual inputs
and artifact, and record its provenance, findings and limits. The config helper
validates supplied declarations; it does not establish an external connection.

Only request effort levels supported by the actual invocation. If no effort
control is available, an inferred choice can use `null`. An explicit unsupported
choice needs resolution with the user; do not silently lower it or replace the
requested model. A documented fixed model can satisfy only a matching profile.

Fresh context and independent judgment are separate from model selection. Give
the evaluator the goal, raw materials, constraints and known negative evidence,
then the actual candidate. A different model label or an author's second pass
does not establish independence. If independent evaluation cannot be arranged,
state that the full workflow's completion gate remains unmet.
