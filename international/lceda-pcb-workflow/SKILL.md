---
name: lceda-pcb-workflow
description: Organize and review LCEDA Pro schematic and PCB deliverables for standalone civilian low-voltage educational electronics. Use when a user asks for schematic review, library and footprint verification, evidence-based acceptance, or stage-gated PCB review in LCEDA Pro. Read-only evidence review only. Stop before each unapproved phase.
---

# LCEDA Pro workflow with review gates

## Scope and prerequisites

Use for independent civilian educational electronics, such as a low-voltage environmental sensor board. Do not use for weapon-specific systems, hazardous assemblies, or safety-critical designs. Do not assume LCEDA Pro is installed, connected, or controllable from this agent. If the configured local tool is absent, provide a manual review checklist and mark native checks **NOT RUN**. Never bypass a permission boundary.

## Entry decision

Before inspecting content, establish standalone use, low voltage, educational purpose, owner authorization and allowed storage. Exclude propulsion, launch, motion control and unrelated projects. Decline out-of-scope work. For unknown scope ask first. Never edit a design, place or route, change rules, submit, order or publish here. Any change needs a separate explicit decision outside this workflow.

List requested checks and inputs as present, missing, conflicting or stale. Match document ID and revision, requirements and their sources, full views, part and net records, enabled rules and raw logs. For an authorized PCB phase add mechanical constraints, native boundary evidence and matching export views. When a dependency is missing, stop that check, request the specific evidence and report unaffected authorized observations separately. Keep the gate closed until discrepancies are resolved and a human confirms.

## Workflow

1. Confirm the intended project and authorized phase. Record goals, constraints, deliverables and source of each requirement. Distinguish confirmed requirements from assumptions. Record the exact permitted revision and stop on ambiguity.
2. Verify tool availability, target document and version read-only. See [tooling](references/tooling.md). A successful tool call is not proof of an engineering outcome. Record evidence from the target document and do not invent a result.
3. For the schematic, review actual artifact readability, correspondence of identifiers and component/footprint records, netlist evidence, and check output, using the [schematic review](references/schematic-review.md). Hand incomplete evidence and unresolved warnings back to the user.
4. Stop after schematic review in a formal project. Require explicit user approval for the specific next PCB phase. Vague instructions to continue or a later review do not grant approval. Only a separate, explicitly approved teaching exercise may proceed through more than one phase without a new stop. Approval to review never grants approval to modify.
5. For the approved PCB phase, review against the user-provided mechanical and manufacturing requirements, with the [PCB review](references/pcb-review.md). Save only approved evidence. Where a second phase requires approval, stop. Production submission is always a separate decision.
6. Return an evidence-based acceptance table. Use [acceptance](references/acceptance.md) and [examples](references/examples.md). Classify each requirement separately: PASS, FAIL, UNVERIFIED, NOT RUN, or NOT APPLICABLE. A passing configured DRC is not a manufacturing or functional sign-off. Never represent an unverified item as a pass.

Write human-facing reports in the user's language. Keep exact LCEDA UI labels, file names, identifiers, and raw evidence when helpful.


## Offline rehearsal

Read the [record contract](references/record.md) for the optional synthetic consistency exercise. Run `python3 scripts/check_record.py examples/normal.json` from this directory only for the exercise. Never feed it design files. See the [中文指南](references/guide-zh.md).
