# LCEDA PCB Workflow — international review candidate 0.2.0-rc1

Use this read-only draft for independent civilian low-voltage classroom electronics. Start with the [English Skill](international/lceda-pcb-workflow/SKILL.md) and [Chinese guide](international/lceda-pcb-workflow/references/guide-zh.md). Ask for a schematic evidence review first. Identify the revision, authorized phase, required checks and missing records. Wait for human review at the gate.

For a future authorized local trial, the package directory is `international/lceda-pcb-workflow/`. Place a single language edition under the project's `.agents/skills/` and invoke `$lceda-pcb-workflow`. No install is needed for the offline exercise. From the directory containing SKILL.md run

```sh
python3 scripts/check_record.py examples/normal.json
python3 tests/regression.py
```

See the [record contract](international/lceda-pcb-workflow/references/record.md). The examples represent invented LED review notes only. Consistency has no bearing on fabrication or function.

The earlier Windows Pro 4.1.100 semi-offline setup is historical context. See [capability checks](international/lceda-pcb-workflow/references/tooling.md) before assuming access. No native editor, MCP session, agent behavior, physical board, CAM or marketplace integration was validated here. Publication and licensing remain the author's decisions.
