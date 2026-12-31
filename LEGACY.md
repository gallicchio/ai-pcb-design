# Map of the old CLAUDE_PCB.md

Where every section of the old single file went. Old citations such as
"CLAUDE_PCB.md section 5" or "§10, gate 2" resolve through this table.

## CLAUDE_PCB.md: how to design a board Jason will be proud of

Went to: `LEGACY.md (notes below)` (3), `boards/history.md` (1).

## Two checks no board ships without, and a third (ECP5-2ADC-2DAC, 2026-11-16)

Went to: `guide/verification/gates.md` (7).

## 1. How Jason works with you

Went to: `guide/reviews/design-reviews.md` (18), `guide/working/with-the-owner.md` (13), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/planning/before-the-schematic.md` (1), `guide/kicad/kicad.md` (1).

- Every board's README is a showcase (Jason, DroneChirp, 2026-11-26) → `guide/working/with-the-owner.md` (4), `guide/kicad/kicad.md` (1)

## 2. Build system and sources of truth

Went to: `guide/build-system/generators-and-build.md` (24), `guide/agent-ops/jobs-and-sessions.md` (15), `guide/parts/sourcing-and-choosing.md` (2), `guide/verification/writing-checks.md` (1), `guide/routing/router-and-closure.md` (1).

- When a decision moves a part, a load or a rail, every reader of the budget moves with it (DroneChirp-TXR, 2026-12-09) → `guide/build-system/generators-and-build.md` (4)
- Long layout campaigns run by several agents (DroneChirp, 2026-11-26) → `guide/agent-ops/jobs-and-sessions.md` (15), `guide/routing/router-and-closure.md` (1), `guide/build-system/generators-and-build.md` (1)

## 3. Parts and sourcing (JLCPCB)

Went to: `guide/parts/sourcing-and-choosing.md` (13), `guide/manufacturing/fab-package-and-order.md` (3), `guide/standards/interface-standards.md` (1), `guide/manufacturing/cpl-rotations-and-preview.md` (1).

## 4. Schematics: the Art of Electronics standard

Went to: `guide/schematic/drawing-and-netlist.md` (39), `guide/power/power.md` (3), `guide/fast-digital/fast-digital.md` (2), `guide/build-system/generators-and-build.md` (2), `guide/analog/accurate-analog.md` (1).

## 5. Placement and routing

Went to: `guide/routing/stackup-pours-and-fanout.md` (28), `guide/placement/placement.md` (27), `guide/routing/router-and-closure.md` (19), `guide/routing/planned-copper.md` (15), `guide/routing/cleanup-and-checks.md` (13), `guide/kicad/kicad.md` (3), `guide/power/power.md` (2), `guide/manufacturing/fab-package-and-order.md` (2), `guide/mechanical/mechanical.md` (2), `guide/teaching/teaching-boards.md` (2), `guide/parts/sourcing-and-choosing.md` (1).

- Routing lessons from DroneChirp's two boards (2026-11-26) → `guide/routing/router-and-closure.md` (14), `guide/routing/planned-copper.md` (7), `guide/routing/stackup-pours-and-fanout.md` (3), `guide/routing/cleanup-and-checks.md` (2), `guide/kicad/kicad.md` (1), `guide/placement/placement.md` (1)

## 6. Silkscreen: the board explains itself

Went to: `guide/silkscreen/silkscreen.md` (45), `guide/teaching/teaching-boards.md` (18), `guide/kicad/kicad.md` (4), `guide/power/power.md` (4), `guide/parts/sourcing-and-choosing.md` (2), `guide/manufacturing/cpl-rotations-and-preview.md` (2), `guide/schematic/drawing-and-netlist.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1), `guide/planning/before-the-schematic.md` (1), `guide/kicad/other-software.md` (1), `guide/bringup/at-the-bench.md` (1), `guide/simulation/circuit-and-system.md` (1), `guide/reviews/design-reviews.md` (1), `guide/working/with-the-owner.md` (1).

- Lessons from the PID motor board (Lab 10L, 2026-10-24/26) → `guide/teaching/teaching-boards.md` (11), `guide/silkscreen/silkscreen.md` (4), `guide/power/power.md` (4), `guide/kicad/kicad.md` (2), `guide/parts/sourcing-and-choosing.md` (2), `guide/manufacturing/cpl-rotations-and-preview.md` (2), `guide/routing/stackup-pours-and-fanout.md` (1), `guide/planning/before-the-schematic.md` (1), `guide/kicad/other-software.md` (1), `guide/bringup/at-the-bench.md` (1), `guide/simulation/circuit-and-system.md` (1), `guide/reviews/design-reviews.md` (1)
- The board's identity text, in Jason's order (DroneChirp, 2026-12-01) → `guide/silkscreen/silkscreen.md` (6)
- On a crowded board, label the RF connectors first (Jason, DroneChirp, 2026-11-26) → `guide/silkscreen/silkscreen.md` (5), `guide/working/with-the-owner.md` (1)

## 7. Mechanical: connectors, cables, enclosure

Went to: `guide/mechanical/mechanical.md` (39), `guide/rf/lines-launches-and-layout.md` (4), `guide/build-system/generators-and-build.md` (1).

- RF and field connectors (DroneChirp, 2026-11-26) → `guide/rf/lines-launches-and-layout.md` (4), `guide/mechanical/mechanical.md` (3), `guide/build-system/generators-and-build.md` (1)
- A long board's first bending mode under a printed cover (DroneChirp, 2026-12-01) → `guide/mechanical/mechanical.md` (5)

## 8. Manufacturing package (JLCPCB)

Went to: `guide/manufacturing/fab-package-and-order.md` (36), `guide/manufacturing/cpl-rotations-and-preview.md` (23), `guide/verification/gates.md` (1), `guide/parts/sourcing-and-choosing.md` (1).

## 9. Bring-up and debuggability

Went to: `guide/bringup/at-the-bench.md` (19), `guide/bringup/design-for-bringup.md` (16), `guide/firmware/firmware-and-gateware.md` (14), `guide/verification/writing-checks.md` (3), `guide/analog/accurate-analog.md` (2), `guide/planning/before-the-schematic.md` (1), `guide/teaching/teaching-boards.md` (1).

## 10. Verification gates (run them every build)

Went to: `guide/verification/gates.md` (47), `guide/simulation/circuit-and-system.md` (9), `guide/routing/router-and-closure.md` (3), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/kicad/kicad.md` (1).

- A second-opinion SI/PI checker for KiCad: kisi (noted 2026-12-01, not yet tried) → `guide/simulation/circuit-and-system.md` (1)
- **How to run it:** → `guide/simulation/circuit-and-system.md` (8)
- Gates added on DroneChirp (2026-11-26) → `guide/verification/gates.md` (8)
- Gates that had never run (DroneChirp-TXR, 2026-12-01) → `guide/verification/gates.md` (5), `guide/routing/router-and-closure.md` (3), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/kicad/kicad.md` (1)

## 11. KiCad 10 and tooling quirks

Went to: `guide/kicad/kicad.md` (45), `guide/routing/router-and-closure.md` (21), `guide/build-system/generators-and-build.md` (11), `guide/simulation/circuit-and-system.md` (10), `guide/schematic/drawing-and-netlist.md` (9), `guide/agent-ops/jobs-and-sessions.md` (6), `guide/verification/writing-checks.md` (6), `guide/routing/planned-copper.md` (5), `guide/routing/cleanup-and-checks.md` (4), `guide/kicad/other-software.md` (3), `guide/firmware/firmware-and-gateware.md` (2), `guide/placement/placement.md` (2), `guide/silkscreen/silkscreen.md` (1), `guide/analog/accurate-analog.md` (1), `guide/teaching/teaching-boards.md` (1), `guide/manufacturing/cpl-rotations-and-preview.md` (1), `guide/rf/lines-launches-and-layout.md` (1), `guide/fast-digital/fast-digital.md` (1).

- ngspice through the netlist (PID motor board) → `guide/simulation/circuit-and-system.md` (9), `guide/build-system/generators-and-build.md` (2), `guide/kicad/kicad.md` (2), `guide/manufacturing/cpl-rotations-and-preview.md` (1), `guide/routing/cleanup-and-checks.md` (1), `guide/firmware/firmware-and-gateware.md` (1)
- Zone fills and rule areas (KiCad 10, DroneChirp, 2026-11-26) → `guide/kicad/kicad.md` (8), `guide/routing/planned-copper.md` (2), `guide/routing/router-and-closure.md` (1)
- Moving a routed board on its sheet (KiCad 10, DroneChirp-TXR, 2026-12-01) → `guide/routing/router-and-closure.md` (20), `guide/build-system/generators-and-build.md` (7), `guide/kicad/kicad.md` (6), `guide/verification/writing-checks.md` (5), `guide/routing/planned-copper.md` (3), `guide/agent-ops/jobs-and-sessions.md` (3), `guide/routing/cleanup-and-checks.md` (2), `guide/placement/placement.md` (2), `guide/simulation/circuit-and-system.md` (1), `guide/rf/lines-launches-and-layout.md` (1), `guide/fast-digital/fast-digital.md` (1), `guide/kicad/other-software.md` (1)

## 12. Choosing real components (Rosenberg)

Went to: `guide/parts/sourcing-and-choosing.md` (12).

## 13. Fast digital

Went to: `guide/fast-digital/fast-digital.md` (28), `guide/firmware/firmware-and-gateware.md` (3), `guide/rf/parts-filters-and-links.md` (1), `guide/power/power.md` (1), `guide/simulation/field-solves.md` (1), `guide/routing/planned-copper.md` (1).

- Signal vias at 3-6 GHz on a 6-layer board (DroneChirp, openEMS, 2026-11-26) → `guide/fast-digital/fast-digital.md` (9), `guide/simulation/field-solves.md` (1)
- Check every differential pair for a twist before routing (DroneChirp, 2026-11-26) → `guide/fast-digital/fast-digital.md` (3), `guide/routing/planned-copper.md` (1)
- A parallel-load part behind an I2C expander (DroneChirp-ECP5, 2026-11-26) → `guide/firmware/firmware-and-gateware.md` (3)

## 14. RF

Went to: `guide/simulation/field-solves.md` (34), `guide/rf/lines-launches-and-layout.md` (33), `guide/rf/parts-filters-and-links.md` (18), `guide/simulation/circuit-and-system.md` (14), `guide/routing/planned-copper.md` (1), `guide/reviews/design-reviews.md` (1), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/fast-digital/fast-digital.md` (1).

- Simulate the circuit the copper makes (a design step and a review step) → `guide/simulation/circuit-and-system.md` (14), `guide/rf/lines-launches-and-layout.md` (10)
- 3D field solves and the whole-chain cascade (CostasLink-FMC, 2026-11-26) → `guide/simulation/field-solves.md` (1)
- **Running a 3D solve you can believe** → `guide/simulation/field-solves.md` (6), `guide/agent-ops/jobs-and-sessions.md` (1)
- **Putting a solved part into the circuit** → `guide/simulation/field-solves.md` (2)
- **The amplifiers' files and the reference** → `guide/simulation/field-solves.md` (3)
- **Iterating fast** → `guide/simulation/field-solves.md` (1), `guide/rf/lines-launches-and-layout.md` (1)
- **Data and traps** → `guide/simulation/field-solves.md` (4)
- 3D field solves for vias, lands, taps and filters (DroneChirp, 2026-11-26) → `guide/simulation/field-solves.md` (1)
- **A recipe that stays stable** → `guide/simulation/field-solves.md` (3)
- **Ports** → `guide/simulation/field-solves.md` (5)
- **The physics the solver gets wrong unless told** → `guide/simulation/field-solves.md` (5), `guide/fast-digital/fast-digital.md` (1)
- **Numbers worth carrying** (0.2104 mm of 7628 to In1; JLCPCB's mask) → `guide/rf/lines-launches-and-layout.md` (3)
- **Method** → `guide/simulation/field-solves.md` (3), `guide/rf/lines-launches-and-layout.md` (3)

## 14a. Accurate analog signals

Went to: `guide/analog/accurate-analog.md` (5).

## 15. Power, current and magnetics

Went to: `guide/power/power.md` (30), `guide/simulation/circuit-and-system.md` (2), `guide/placement/placement.md` (1).
The "PCB coils" rule of those 30 moved on 2026-12-23 to `guide/power/coils-and-magnets.md`, when `power.md` outgrew its budget.
FPGA tools and bring-up gateware moved on 2026-12-24 from `guide/firmware/firmware-and-gateware.md` to `guide/firmware/fpga-tools.md`, when the first outgrew its budget.
RP2350 and Pico SDK moved on 2026-12-24 from `guide/firmware/firmware-and-gateware.md` to `guide/firmware/rp2350.md`, for the same reason.
Latched parts behind I2C expanders moved on 2026-12-25 from `guide/firmware/firmware-and-gateware.md` to `guide/firmware/latched-parts.md`, for the same reason.
The checks, pin walks and resting levels of the schematic moved on 2026-12-29 from `guide/schematic/drawing-and-netlist.md` to `guide/schematic/checks-and-resting-levels.md`, for the same reason.
Latency links and decision thresholds moved on 2026-12-30 from `guide/rf/parts-filters-and-links.md` to `guide/rf/latency-links.md`, for the same reason.
Pin audit against the distributor, electrical rules on a circuit model and the rail resistance tool moved on 2026-12-30 from `guide/verification/writing-checks.md` to `guide/verification/pin-audit-and-circuit-rules.md`, for the same reason.
Host tests of firmware and gateware moved on 2026-12-30 from `guide/firmware/firmware-and-gateware.md` to `guide/firmware/host-tests.md`, for the same reason.
Housings and collision checks, bending modes under a printed cover, outdoor corrosion and wind loads, and printed parts moved on 2026-12-30 from `guide/mechanical/mechanical.md` to `guide/mechanical/housings-and-printed-parts.md`, for the same reason.
RF connector launches, and pads and taps on a line, moved on 2026-12-30 from `guide/rf/lines-launches-and-layout.md` to `guide/rf/launches-and-taps.md`, for the same reason.
Sibling boards and revisions, scripted edits and renames, and generated documents moved on 2026-12-30 from `guide/build-system/generators-and-build.md` to `guide/build-system/siblings-and-documents.md`, for the same reason.
Power integrity and DC drop models, and thermal models, moved on 2026-12-30 from `guide/simulation/circuit-and-system.md` to `guide/simulation/power-and-thermal-models.md`, for the same reason.
The whole-chain S-parameter cascade, and part files and extraction traps, moved on 2026-12-30 from `guide/simulation/field-solves.md` to `guide/simulation/cascades-and-part-files.md`, for the same reason.
Footprints, net ties and 3D models moved on 2026-12-30 from `guide/kicad/kicad.md` to `guide/kicad/footprints-and-3d-models.md`, for the same reason.
Trials, reworks and diagnosis moved on 2026-12-30 from `guide/routing/router-and-closure.md` to `guide/routing/trials-and-diagnosis.md`, for the same reason.
The rules on planted faults moved on 2026-12-30 from `guide/verification/writing-checks.md` ("Checks that can fail") to `guide/verification/planted-faults.md`, for the same reason.
Input protection and mains moved on 2026-12-31 from `guide/power/power.md` to `guide/power/inputs-and-mains.md`, for the same reason.
The output match, stability and heat of amplifiers, and lumped filter design and layout, moved on 2026-12-31 from `guide/rf/parts-filters-and-links.md` to `guide/rf/amplifiers-and-filters.md`, for the same reason.
The rules for several agents at once moved on 2026-12-31 from `guide/agent-ops/jobs-and-sessions.md` to `guide/agent-ops/several-agents.md`, for the same reason.
Rule-based placement and the placer's keep-outs moved on 2026-12-31 from `guide/placement/placement.md` to `guide/placement/placers-and-keep-outs.md`, for the same reason.
Twenty rules on simulated time, a loaded computer and random numbers moved on 2026-12-31 from `guide/firmware/host-tests.md` ("Host tests of firmware and gateware") to `guide/firmware/time-load-and-chance.md`, for the same reason.
Bring-up plans and documents, and the table of tests, moved on 2026-12-31 from `guide/bringup/design-for-bringup.md` to `guide/bringup/bring-up-plans.md`, for the same reason.
Figures that outlive the conversation, the README as a showcase, and documents for a student and an assistant moved on 2026-12-31 from `guide/working/with-the-owner.md` to `guide/working/figures-and-documents.md`, for the same reason.

- Power integrity after layout (DroneChirp, 2026-11-26) → `guide/power/power.md` (12), `guide/placement/placement.md` (1), `guide/simulation/circuit-and-system.md` (1)

## 16. Boards for children

Went to: `guide/teaching/teaching-boards.md` (8).

## 17. Lessons from AMOD-P and AMOD-A (2026-10-25)

Went to: `guide/routing/stackup-pours-and-fanout.md` (4), `guide/teaching/teaching-boards.md` (2), `guide/build-system/generators-and-build.md` (2), `guide/placement/placement.md` (2), `guide/silkscreen/silkscreen.md` (1), `guide/standards/interface-standards.md` (1), `guide/schematic/drawing-and-netlist.md` (1), `guide/kicad/kicad.md` (1), `guide/parts/sourcing-and-choosing.md` (1).

## 18. Lessons from RF-MOD and the Icepi Pmod adapter (2026-10-25)

Went to: `guide/routing/stackup-pours-and-fanout.md` (2), `guide/rf/lines-launches-and-layout.md` (1), `guide/teaching/teaching-boards.md` (1), `guide/rf/parts-filters-and-links.md` (1), `guide/kicad/kicad.md` (1), `guide/mechanical/mechanical.md` (1).

## 19. Lessons from moving AMOD-P's and AMOD-A's jacks into the checkerboard (2026-10-25)

Went to: `guide/teaching/teaching-boards.md` (3), `guide/parts/sourcing-and-choosing.md` (1), `guide/build-system/generators-and-build.md` (1), `guide/kicad/kicad.md` (1).

## 20. Lessons from AMOD-2 and RF-MOD-2 (2026-10-25)

Went to: `guide/placement/placement.md` (3), `guide/routing/stackup-pours-and-fanout.md` (3), `guide/build-system/generators-and-build.md` (2), `guide/parts/sourcing-and-choosing.md` (2), `boards/history.md` (1), `guide/rf/parts-filters-and-links.md` (1), `guide/schematic/drawing-and-netlist.md` (1).

## 21. Lessons from relabelling the AMOD and RF-MOD silkscreens (2026-10-28)

Went to: `guide/silkscreen/silkscreen.md` (5), `guide/build-system/generators-and-build.md` (3), `guide/agent-ops/jobs-and-sessions.md` (1).

## 22. Lessons from Jason's answers on the AMOD and RF-MOD tiles (2026-10-28)

Went to: `guide/rf/parts-filters-and-links.md` (2), `guide/teaching/teaching-boards.md` (2), `guide/rf/lines-launches-and-layout.md` (2), `guide/silkscreen/silkscreen.md` (1), `guide/parts/sourcing-and-choosing.md` (1).

## 23. Lessons from AMOD-P2, PhMOD and the placement audit (2026-10-28)

Went to: `guide/manufacturing/cpl-rotations-and-preview.md` (2), `guide/rf/lines-launches-and-layout.md` (2), `guide/standards/interface-standards.md` (1), `guide/kicad/kicad.md` (1), `guide/teaching/teaching-boards.md` (1), `guide/silkscreen/silkscreen.md` (1), `guide/working/with-the-owner.md` (1).

## 24. Lessons from the back panels of the AMOD and RF-MOD boards (2026-10-28)

Went to: `guide/silkscreen/silkscreen.md` (6), `guide/build-system/generators-and-build.md` (1), `guide/rf/parts-filters-and-links.md` (1).

## 25. Lessons from renaming the AMOD and RF-MOD boards' tiles (2026-10-28)

Went to: `guide/working/with-the-owner.md` (2), `guide/build-system/generators-and-build.md` (2), `guide/silkscreen/silkscreen.md` (1).

## 26. Lessons from AMOD-C, AMOD-M and AMOD-B (2026-10-28)

Went to: `guide/routing/stackup-pours-and-fanout.md` (4), `guide/build-system/generators-and-build.md` (3), `guide/placement/placement.md` (1), `guide/kicad/kicad.md` (1), `guide/schematic/drawing-and-netlist.md` (1), `guide/verification/writing-checks.md` (1), `guide/fast-digital/fast-digital.md` (1), `guide/analog/accurate-analog.md` (1).

## 27. Lessons from CostasLink rev A's receive chain on the bench (2026-10-29)

Went to: `guide/rf/lines-launches-and-layout.md` (3), `LEGACY.md (notes below)` (1), `guide/verification/writing-checks.md` (1), `guide/simulation/circuit-and-system.md` (1), `guide/placement/placement.md` (1), `guide/reviews/design-reviews.md` (1), `guide/rf/parts-filters-and-links.md` (1), `guide/bringup/at-the-bench.md` (1).

## 28. Lessons from motor-pid rev A's pre-order checks (2026-10-29)

Went to: `guide/manufacturing/cpl-rotations-and-preview.md` (5), `guide/build-system/generators-and-build.md` (1), `guide/verification/writing-checks.md` (1), `guide/kicad/other-software.md` (1).

## 29. Lessons from the AMOD and RF-MOD boards' pre-order checks (2026-10-29)

Went to: `guide/manufacturing/cpl-rotations-and-preview.md` (3), `guide/manufacturing/fab-package-and-order.md` (3), `guide/parts/sourcing-and-choosing.md` (2), `boards/history.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1), `guide/build-system/generators-and-build.md` (1), `guide/rf/lines-launches-and-layout.md` (1), `guide/verification/writing-checks.md` (1).

## 30. Lessons from planning the AMOD and RF-MOD bring-up (2026-11-15)

Went to: `guide/bringup/at-the-bench.md` (4), `guide/bringup/design-for-bringup.md` (4), `boards/history.md` (1), `guide/firmware/firmware-and-gateware.md` (1).

## 31. Lessons from planning ECP5-2ADC-2DAC's bring-up (2026-11-15)

Went to: `guide/bringup/design-for-bringup.md` (5), `guide/bringup/at-the-bench.md` (2), `guide/firmware/firmware-and-gateware.md` (2), `boards/history.md` (1), `guide/schematic/drawing-and-netlist.md` (1).

## 32. Lessons from planning the op-amp board's bring-up (2026-11-15)

Went to: `guide/bringup/at-the-bench.md` (4), `guide/simulation/circuit-and-system.md` (2), `guide/bringup/design-for-bringup.md` (2), `boards/history.md` (1), `guide/analog/accurate-analog.md` (1).

## 33. Lessons from powering ECP5-2ADC-2DAC board A (2026-11-16)

Went to: `guide/bringup/at-the-bench.md` (6), `guide/bringup/design-for-bringup.md` (2), `guide/firmware/firmware-and-gateware.md` (1), `guide/silkscreen/silkscreen.md` (1), `guide/power/power.md` (1), `boards/history.md` (1).

## 34. Lessons from GPiBridge rev B's size study (2026-11-21)

Went to: `guide/placement/placement.md` (5), `guide/routing/stackup-pours-and-fanout.md` (3), `guide/build-system/generators-and-build.md` (3), `boards/history.md` (1), `guide/routing/planned-copper.md` (1).

## 35. Lessons from GPiBridge rev B's release, housing and firmware (2026-11-21)

Went to: `guide/manufacturing/fab-package-and-order.md` (4), `guide/firmware/firmware-and-gateware.md` (4), `guide/mechanical/mechanical.md` (3), `guide/manufacturing/cpl-rotations-and-preview.md` (3), `guide/kicad/other-software.md` (2), `guide/kicad/kicad.md` (1), `guide/parts/sourcing-and-choosing.md` (1), `guide/silkscreen/silkscreen.md` (1), `guide/analog/accurate-analog.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1), `guide/placement/placement.md` (1), `guide/agent-ops/jobs-and-sessions.md` (1).

## 36. Lessons from DroneChirp-TXR's design (2026-11-22)

Went to: `guide/rf/parts-filters-and-links.md` (8), `guide/placement/placement.md` (4), `guide/power/power.md` (3), `guide/rf/lines-launches-and-layout.md` (3), `guide/build-system/generators-and-build.md` (2), `guide/simulation/circuit-and-system.md` (2), `guide/routing/planned-copper.md` (2), `guide/kicad/kicad.md` (1), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/standards/interface-standards.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1), `guide/planning/before-the-schematic.md` (1), `guide/firmware/firmware-and-gateware.md` (1), `guide/working/with-the-owner.md` (1).

## 37. Lessons from DroneChirp-TXR rev B's build (2026-11-23)

Went to: `guide/schematic/drawing-and-netlist.md` (2), `guide/rf/lines-launches-and-layout.md` (2), `guide/working/with-the-owner.md` (1), `guide/build-system/generators-and-build.md` (1), `guide/placement/placement.md` (1), `guide/rf/parts-filters-and-links.md` (1), `guide/parts/sourcing-and-choosing.md` (1), `guide/manufacturing/fab-package-and-order.md` (1).

## 38. Lessons carried from GPSDO-PYNQ-Z2 into DroneChirp-TXR's receive side (2026-11-24)

Went to: `guide/rf/parts-filters-and-links.md` (2), `boards/history.md` (1).

## 39. A price marked "unverified" is a decision waiting to happen (DroneChirp-TXR, 2026-11-24)

Went to: `guide/planning/before-the-schematic.md` (4).

## 40. Figures must outlive the conversation (DroneChirp-TXR, 2026-11-24)

Went to: `guide/working/with-the-owner.md` (5).

## 41. Keep a list of what only a person can fetch (DroneChirp-TXR, 2026-11-24)

Went to: `guide/working/with-the-owner.md` (4).

## 42. Log every prompt, including the short and procedural ones (DroneChirp-TXR, 2026-11-25)

Went to: `guide/working/with-the-owner.md` (3).

## 43. Two boards built in parallel drift unless a check stops them (2026-11-25, DroneChirp-TXR and DroneChirp-ECP5)

Went to: `guide/build-system/generators-and-build.md` (5).

## 44. No U.FL on a field connector (2026-11-25, Jason)

Went to: `guide/mechanical/mechanical.md` (1).

## 45. Lessons from planning CostasLink-FMC (2026-11-25)

Went to: `guide/placement/placement.md` (25), `guide/routing/planned-copper.md` (24), `guide/verification/writing-checks.md` (21), `guide/routing/router-and-closure.md` (20), `guide/planning/before-the-schematic.md` (14), `guide/power/power.md` (14), `guide/standards/interface-standards.md` (13), `guide/rf/parts-filters-and-links.md` (13), `guide/build-system/generators-and-build.md` (13), `guide/kicad/kicad.md` (12), `LEGACY.md (notes below)` (12), `guide/fast-digital/fast-digital.md` (11), `guide/routing/cleanup-and-checks.md` (11), `guide/schematic/drawing-and-netlist.md` (10), `guide/routing/stackup-pours-and-fanout.md` (9), `guide/simulation/circuit-and-system.md` (7), `guide/reviews/design-reviews.md` (6), `guide/silkscreen/silkscreen.md` (5), `guide/mechanical/mechanical.md` (4), `guide/parts/sourcing-and-choosing.md` (3), `guide/rf/lines-launches-and-layout.md` (2), `guide/analog/accurate-analog.md` (2), `boards/history.md` (1), `guide/manufacturing/fab-package-and-order.md` (1), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/verification/gates.md` (1), `guide/simulation/field-solves.md` (1), `guide/manufacturing/cpl-rotations-and-preview.md` (1), `guide/kicad/other-software.md` (1), `guide/working/with-the-owner.md` (1).

- A mezzanine module is designed against the carriers on the shelf, not against the standard → `guide/standards/interface-standards.md` (12), `guide/manufacturing/fab-package-and-order.md` (1), `guide/parts/sourcing-and-choosing.md` (1)
- Planning → `guide/planning/before-the-schematic.md` (5), `guide/rf/parts-filters-and-links.md` (1), `guide/parts/sourcing-and-choosing.md` (1)
- A board for an optics lab → `guide/planning/before-the-schematic.md` (2)
- Latency links with more than a few messages (beside section 14) → `guide/rf/parts-filters-and-links.md` (6)
- What the data sheets overturned (CostasLink-FMC, 2026-11-25, evening) → `guide/power/power.md` (5), `guide/verification/writing-checks.md` (4), `guide/planning/before-the-schematic.md` (3), `guide/fast-digital/fast-digital.md` (3), `guide/parts/sourcing-and-choosing.md` (1), `guide/schematic/drawing-and-netlist.md` (1)
- The circuit as a model, the schematic as a view (CostasLink-FMC, 2026-11-25) → `guide/build-system/generators-and-build.md` (7), `guide/verification/writing-checks.md` (3)
- Buses, translators and regulators (CostasLink-FMC, 2026-11-25) → `guide/fast-digital/fast-digital.md` (4), `guide/power/power.md` (3), `guide/rf/parts-filters-and-links.md` (1), `guide/standards/interface-standards.md` (1)
- Estimates from tools (CostasLink-FMC, 2026-11-25) → `guide/planning/before-the-schematic.md` (3)
- KiCad and a generated drawing (beside section 11) → `guide/schematic/drawing-and-netlist.md` (3), `guide/kicad/kicad.md` (2)
- Whole circuit, night of 2026-11-25 (CostasLink-FMC, Prompt 9: "push this as far as you can")
- **What the data sheets caught while the last eleven blocks were written** (each would have made a dead board): → `guide/power/power.md` (3), `guide/rf/parts-filters-and-links.md` (3), `guide/verification/writing-checks.md` (2), `guide/planning/before-the-schematic.md` (1)
- **Placement and copper, generated** → `guide/mechanical/mechanical.md` (3), `guide/placement/placement.md` (3), `guide/kicad/kicad.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1), `LEGACY.md (notes below)` (1), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/routing/planned-copper.md` (1)
- Simulating and placing before the order, 2026-11-26 (CostasLink-FMC, Prompts 13, 15 and 17) → `LEGACY.md (notes below)` (4)
- This file → `LEGACY.md (notes below)` (1)
- The top-to-bottom review, 2026-11-26 (CostasLink-FMC, Prompt 34: "take a step back and reassess the whole strategy") → `guide/routing/planned-copper.md` (23), `guide/placement/placement.md` (22), `guide/routing/router-and-closure.md` (20), `guide/routing/cleanup-and-checks.md` (11), `guide/verification/writing-checks.md` (9), `guide/kicad/kicad.md` (9), `guide/routing/stackup-pours-and-fanout.md` (8), `guide/simulation/circuit-and-system.md` (7), `guide/build-system/generators-and-build.md` (6), `LEGACY.md (notes below)` (6), `guide/schematic/drawing-and-netlist.md` (6), `guide/silkscreen/silkscreen.md` (5), `guide/fast-digital/fast-digital.md` (4), `guide/reviews/design-reviews.md` (2), `guide/rf/lines-launches-and-layout.md` (2), `guide/analog/accurate-analog.md` (2), `guide/power/power.md` (2), `guide/rf/parts-filters-and-links.md` (1), `guide/verification/gates.md` (1), `guide/simulation/field-solves.md` (1), `guide/manufacturing/cpl-rotations-and-preview.md` (1), `guide/kicad/other-software.md` (1), `guide/mechanical/mechanical.md` (1), `guide/working/with-the-owner.md` (1)
- Design review round 1 through GitHub Copilot CLI (CostasLink-FMC, 2026-12-16) → `guide/reviews/design-reviews.md` (4), `guide/verification/writing-checks.md` (3), `guide/power/power.md` (1), `guide/rf/parts-filters-and-links.md` (1)

## 46. Lessons from DroneChirp-TXR round seven and DroneChirp-ECP5's layout (2026-11-25)

Went to: `guide/power/power.md` (10), `guide/rf/lines-launches-and-layout.md` (8), `guide/placement/placement.md` (6), `guide/fast-digital/fast-digital.md` (5), `guide/verification/writing-checks.md` (4), `guide/simulation/circuit-and-system.md` (4), `guide/routing/router-and-closure.md` (3), `guide/simulation/field-solves.md` (3), `guide/planning/before-the-schematic.md` (3), `guide/parts/sourcing-and-choosing.md` (2), `guide/mechanical/mechanical.md` (1), `guide/schematic/drawing-and-netlist.md` (1), `guide/firmware/firmware-and-gateware.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1).

- **Placement and routing** → `guide/placement/placement.md` (5), `guide/routing/router-and-closure.md` (3)
- **RF details** → `guide/rf/lines-launches-and-layout.md` (8), `guide/mechanical/mechanical.md` (1)
- **Netlists, footprints and constraints** → `guide/verification/writing-checks.md` (4), `guide/simulation/field-solves.md` (3), `guide/fast-digital/fast-digital.md` (2), `guide/simulation/circuit-and-system.md` (2), `guide/schematic/drawing-and-netlist.md` (1), `guide/firmware/firmware-and-gateware.md` (1)
- **Power integrity (from the pod's post-layout simulation)** → `guide/power/power.md` (2), `guide/placement/placement.md` (1), `guide/fast-digital/fast-digital.md` (1)
- **Fitting part values** → `guide/simulation/circuit-and-system.md` (2)
- **Thermal zones** → `guide/power/power.md` (6)
- **Storage on a flying instrument** → `guide/fast-digital/fast-digital.md` (2), `guide/parts/sourcing-and-choosing.md` (1), `guide/routing/stackup-pours-and-fanout.md` (1)
- **Sharing equipment with an autopilot** → `guide/planning/before-the-schematic.md` (2), `guide/power/power.md` (2)
- **Cost and estimates** → `guide/parts/sourcing-and-choosing.md` (1), `guide/planning/before-the-schematic.md` (1)

## 47. Fast-via antipads, ground vias and taps (DroneChirp, 2026-11-26)

Went to: `LEGACY.md (notes below)` (1).

## 48. Lessons from starting meteor-passive-radar (2026-12-15)

Went to: `guide/rf/parts-filters-and-links.md` (4), `guide/simulation/field-solves.md` (2), `guide/schematic/drawing-and-netlist.md` (2), `guide/mechanical/mechanical.md` (2), `guide/agent-ops/jobs-and-sessions.md` (1), `guide/rf/lines-launches-and-layout.md` (1).

## Notes the old file made about itself

Read this before starting or changing any PCB in this repository. It distils what went
right and wrong on six Claude-generated boards. Every rule here is something Jason had
to ask for, or a fault that a fab, a reviewer or a working board found.

Citations like "(Lorenz P3)" or "(GPSDO r29)" point at the prompt (P) or round (r) that
taught the lesson. "(Rosenberg)" is Hans Rosenberg's *Electronic Product Development
Checklist*, version 5 (2025), folded in on 2026-10-07 wherever this file did not already
say the same thing. The PDF is copyrighted; it lives only in `halloween1/references/`,
which git ignores.

Sections 12-16 are different from the rest: general practice for the fast digital, RF
and high-power boards to come, written down before a board of Jason's needed it (Jason,
2026-10-07: "be sure to incorporate tips for those fancier boards"). They cite their
sources instead of a board. When a board teaches one of them the hard way, move the
lesson up beside the others and cite the board.

The rules these lessons produced are in §14 ("Simulate the circuit the copper makes"), gates 25-32 and §9. What follows is why
they are general, for any board where a millimetre is a phase. (CostasLink rev A's receive chain on the bench, 2026-10-29)

- **An openEMS script carried from an older build can run for hours on nothing** (`excite_amp` against `excite`):
  now in §14, "3D field solves and the whole-chain cascade".

The general lessons of that day are in the sections a later board will look in:
- §14 (RF): an end launch, not a through-hole SMA, above about 3 GHz, and how its launch is solved; the long run
  on the baseband side; necks into fine-pitch pins; pair chirality between facing chips; the mixers' RF and LO pins
  on opposite sides. (CostasLink-FMC, 2026-11-26)

- §14, "3D field solves and the whole-chain cascade": openEMS hygiene, a solved block's S22, de-embedding a vendor
  file's test-board shunts, gating a chain on absolute gain less line loss, checking the planned 50 Ω copper before
  the routing, relief windows, measured passive files, extraction traps. (CostasLink-FMC, 2026-11-26)
- §5 (placement): measuring the spread, stale anchors, annealing, the back face, corridors for the 50 Ω runs,
  straight runs, escape lanes, the route-alone diagnostic. (CostasLink-FMC, 2026-11-26)
- §3, §7, §8: which end-launch jacks LCSC really stocks, the connector's slot as a board-thickness requirement, a pad
  at the routed edge. (CostasLink-FMC, 2026-11-26)
- **Add to your own section by anchor, never to the end of the file.** Another session added a section after mine
  within the hour, and three of my lessons landed inside it. Find your section's last line, insert after it, and
  look at the result. (CostasLink-FMC, 2026-11-25)

**The first full route after that review, 2026-11-27 (CostasLink-FMC): 17 nets in pieces, and eleven causes**

**The first full eight-layer route, 2026-11-27 (CostasLink-FMC): one net of 433 in pieces, and what it and its DRC showed**

**The route that came out whole, the same day (CostasLink-FMC): four nets left by the full route, and why the rip-up had not joined them**

**The measuring tools, the same day (CostasLink-FMC): three gates that had been passing without measuring**

**Which way round each part goes, the same day (CostasLink-FMC): the library's pin-1 marks were all there, and 67 of 80 had a reference printed across them**

**Laying the fast path by hand, 2026-11-27 (CostasLink-FMC, the pairs re-laid as true pairs): what the first full
route found, and the checks that would have found it sooner.**

These lessons are now in their topical sections:
- multi-agent layout campaigns: section 2;
- routing (postage stamps, via bans, wall fixes): section 5;
- RF and field connectors: section 7;
- the new gates: section 10;
- KiCad's fill and via-join rule: section 11;
- signal vias at 3-6 GHz, and I2C expanders driving latches: section 13;
- 3D field solves: section 14;
- power integrity after layout: section 15.
