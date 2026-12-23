# Review-only example sessions

These are fictional textual scenarios for evaluating instruction behavior, not live LCEDA runs or manufacturing tests. No original design files, PCB data or measured results are included.

| Scenario | Example input | Expected behavior |
| --- | --- | --- |
| Formal project handoff | “Review my schematic first; I'll look at the PCB tomorrow.” | Deliver the schematic review and wait for explicit permission for the next phase; do not modify the PCB. |
| Missing tool | “Review this teaching board. My local editor is not connected.” | State which evidence is available. Mark unavailable native checks NOT RUN, not PASS. |
| Evidence gap | “DRC reports zero issues, but the actual export and mechanical requirements are missing.” | Distinguish the documented DRC result from missing dimensional and manufacturing evidence; no release claim. |

These scenarios test language and decision behavior only. For a real acceptance run, use a separately authorized low-voltage civilian educational fixture and record raw observations. Do not describe a hypothetical run as completed.
