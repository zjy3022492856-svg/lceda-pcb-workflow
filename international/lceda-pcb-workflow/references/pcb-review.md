# PCB review gate

Only for authorized standalone civilian teaching boards. Review the approved requirements and evidence; do not invent mechanical constraints or assume that other projects' dimensions and design parameters are suitable.

- Check that the submitted artifact and the approved schematic revision correspond, and that the reviewed layout is the intended version.
- Request the user-provided dimensional and assembly requirements, layout screenshots, native rule-check report, and relevant export evidence. Separate artifact inspection from actual manufactured-board performance.
- An outline drawn on an image or a file's mere existence is not evidence that it matches the approved geometry. Compare the actual exported outline and relevant manufacturing records against confirmed requirements; if there is no suitable viewer or source of truth, mark the item unverified.
- A passing DRC cannot prove thermal, mechanical, electrical or physical functionality. Do not imply that a board is manufacturing-ready without the necessary independent evidence and separate authorization.
- Keep raw results and human review separate. Stop when critical evidence is missing or conflicting. Do not order or submit fabrication data.

## Boundary evidence

Record the native object type, board-outline layer, document revision, closed contour evidence, gaps or duplicates, cutouts, units and dimensions. Compare against the approved mechanical source and separately inspect the matching exported profile at the same scale. Cite layer/object readback and viewer captures. See [Pro board outlines](https://prodocs.lceda.cn/cn/pcb/place-board-outline/).

A complete, current native inventory confirming no real boundary or an open contour fails the corresponding boundary requirement. A decoration, silkscreen rectangle, screenshot or empty transitional query alone leaves it UNVERIFIED. Block handoff in both cases. Missing dimensional authority leaves fit unverified even if closure is proven. Record mismatched exports separately. A [configured PCB DRC](https://prodocs.lceda.cn/cn/pcb/design-check-drc/) result cannot settle any of these independent questions.
