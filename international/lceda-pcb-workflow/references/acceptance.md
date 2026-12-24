# Acceptance report

Provide one row per requirement, not a single global pass.

| Requirement | Basis / applicability | Observed result | Evidence (revision, source) | Status |
| --- | --- | --- | --- | --- |
| Example: approved schematic revision | User-approved document | Artifact not supplied | None | UNVERIFIED |

Statuses: **PASS** (sufficient evidence for only the named requirement); **FAIL** (observed mismatch); **UNVERIFIED** (evidence missing or insufficient); **NOT RUN** (check did not execute); **NOT APPLICABLE** (explain why).

For each row record ID, phase, revision, criterion with units, requirement owner and source revision/section. Label assumptions explicitly and request confirmation before relying on them. Log editor/build, mode, time with zone, action, settings, rule source/version, enabled scope, exclusions, severity overrides, counts including warnings and unrouted items, and original messages. Unknown counts stay unknown. See [Pro schematic rule settings](https://prodocs.lceda.cn/cn/schematic/design-design-rule/index.html).

Keep authorized raw records unchanged locally under distinct run IDs. Index each by relative location, revision, timestamp, SHA-256 where permitted and a precise locator. Keep interpretation and redacted excerpts separate. Describe repeatable inspection steps and expected versus observed values. Never collect secrets. If retention is disallowed, state the evidence limitation.

| Classification | Decision and follow-up |
| --- | --- |
| Artifact mismatch | Cite counterexample, FAIL the affected requirement and request owner review. |
| Configuration | Identify omitted rules or version drift. Hold broader conclusions as UNVERIFIED pending comparable evidence. |
| Requirement | Identify conflicting sources or assumptions and ask the owner to resolve them. |
| Evidence | List missing, stale or illegible items. Mark UNVERIFIED. |
| Execution | Separate NOT RUN from attempted but indeterminate. Preserve diagnostics. |

After an externally authorized correction, obtain a newly authorized revision. Preserve the old row, link old and new run IDs and repeat affected and dependent checks, including readability, connectivity and any approved outline/export comparisons. Compare the same rule set or explain changes and re-establish the baseline. Record new failures and unresolved warnings. Close a finding only with fresh evidence and human review. End with supported passes, failures, gaps, unrun checks, decisions required and the next authorized action. Always stop before an unapproved phase or release.
