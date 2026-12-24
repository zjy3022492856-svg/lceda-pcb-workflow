# Offline exercise · synthetic LED indicator

These invented rows model independent observations from two hypothetically authorized reviews. They grant no phase permission. No underlying files, measurements or editor sessions exist. For real reviews use the [human report](acceptance.md).

From the package root with Python 3.9+ and no dependencies, run `python3 scripts/check_record.py examples/normal.json`. Substitute each example below, or run `python3 tests/regression.py` for all cases including mutations.

| Record | Expected exit | Meaning |
| --- | --- | --- |
| [Normal](../examples/normal.json) | 0 | All three simulated criteria met. Human hold remains. |
| [Abnormal](../examples/abnormal.json) | 0 | Two reported failures despite a clean simulated DRC. |
| [Missing](../examples/missing.json) | 0 | Gaps disclosed and native check unrun. |
| [Invalid](../examples/invalid-pass.json) | 1 | Unsupported outline pass rejected. |

Use exactly the fields in the normal fixture. Require synthetic-led-v1, a revision, HOLD and three checks. PASS and FAIL require a basis, observation and matching revision, locator and evidence kind (sheet-view for readability, boundary-inventory for outline, rule-log for drc). UNVERIFIED and NOT RUN require a reason in observation and null evidence. Basis may then be null. All three areas apply, so NOT APPLICABLE is excluded in this exercise.

Exit 0 means the record satisfies these structural rules. Exit 1 means input error or inconsistent record. Duplicate fields and additional keys are rejected. The checker cannot interpret prose, verify a locator or judge whether a stated observation justifies a status. It never inspects EDA data or authorizes release.
