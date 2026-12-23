# LCEDA PCB Workflow — English edition

A human-reviewed, evidence-based workflow for **LCEDA Pro (嘉立创 EDA 专业版)**. It is intended for standalone, civilian, low-voltage educational electronics such as environmental sensor boards. It helps an agent organize a schematic review and, only when explicitly approved, review subsequent layout and manufacturing deliverables. It is not an autonomous PCB designer or manufacturing approval service.

## Start here

- [Chinese README](README.md) and [original Chinese Skill](.agents/skills/lceda-pcb-workflow/SKILL.md) remain unchanged.
- [English Skill](international/lceda-pcb-workflow/SKILL.md) and its supporting references form the proposed international distribution.
- LCEDA Pro desktop is required for real checks; an agent host must expose the user's configured local LCEDA tools. The documented baseline was Windows, LCEDA Pro 4.1.100, semi-offline mode, and Codex project-level Skills. Other versions and hosts are unverified.
- For a local Codex installation, copy only the English package's `lceda-pcb-workflow/` directory into the target project's `.agents/skills/` directory. Do not install both language editions in the same project. Invoke `$lceda-pcb-workflow`.
- [Official CLI guide](https://prodocs.lceda.cn/cn/api/guide/cli.html). The Skill does not install software, connect accounts, or make production orders.

## Prior evidence and limitations

The original repository documents one independent two-layer 5 V input / 3.3 V I²C environmental sensor practice board: component and footprint lookup, native schematic/PCB editing and readback, native checks and manufacturing-data export. The documented final electrical check and PCB DRC reported zero items and zero unrouted connections. Ground copper was rebuilt in the editor and its main reference path was manually reviewed. These are historical results, not a fresh test of the English edition. Full CAM verification, physical power-on, automatic placement/routing, pure API copper rebuilding, STEP export and Agensi integration have not been demonstrated.

The English edition carries forward the original review workflow, not new contest functionality. The [review examples](international/lceda-pcb-workflow/references/examples.md) are textual training scenarios, not new PCB projects or live measurements.

## Distribution

The international distribution is currently a draft. No Agensi upload has been made. Licensing and publication require the author's confirmation. A public GitHub repository does not by itself establish an open-source license.
