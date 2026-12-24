# Schematic review gate

For an independent civilian teaching-board review, record the confirmed input material, the schematic revision and the expected deliverable. Do not reverse-engineer an unrelated production project.

- Review whether the drawing is easy for a human to follow. Preserve the intent of the approved source; identify unclear labels or missing evidence. Do not infer a connection from visual proximity alone.
- Compare the approved parts list, displayed labels, and library records. Note incomplete or conflicting metadata without substituting a different part on the user's behalf.
- Compare the approved connectivity record with the actual netlist when both are available. Report differences, uncertain data and expected exceptions separately.
- Record the original electrical-check output, enabled rules, unresolved warnings and evidence. A clean report is limited to the conditions under which it was run.
- Deliver the review report and stop before the next phase. Obtain express approval for a change, then verify the changed artifact and its related checks.

## Drawing evidence

Inspect the full sheet at intended reading size plus a legible detail. Cite sheet, grid, endpoint identifiers, zoom or print scale and view ID. Trace a local signal from end to end. Check clipped text, overlaps, ambiguous junctions and crossings, and where each label continues. Record exact examples and the inspected coverage. A cropped detail cannot establish whole-sheet readability.

If nearby endpoints are represented solely by repeated labels and the reader cannot follow the local path, report a readability FAIL against the agreed legibility criterion even when connectivity checks pass. Traceable cross-sheet references may be intentional. Record both ends and the basis for accepting them. Without adequate views use UNVERIFIED. Never infer an open or connected net from label appearance. Assess connectivity separately from a revision-matched record. See [Pro wire semantics](https://prodocs.lceda.cn/cn/schematic/place-wire/index.html).
