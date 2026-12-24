# The boards the lessons came from

One row per board, oldest first. Status is as of 2026-12-22; when a board's status or its
"best example of" changes, change its row ([MAINTAINING.md](../MAINTAINING.md)).

Each board is a repository of the same name, expected to be cloned beside this one. All are
public at `https://github.com/gallicchio/<Repository>` but the three marked private. Files are named relative to the
board's repository. "S" and "G" are the two tool lineages of
[../tools/README.md](../tools/README.md), which points at each board's best scripts.

| board | what it is | how far it got | best example of | records worth reading |
|---|---|---|---|---|
| **AI UNLEASHES CHAOS** `ai_unleashes_chaos` | An analog Lorenz-attractor circuit, in two- and four-layer versions. The first S board. | **Built, works.** Built by JLCPCB and worked first time, including the RGB lamp and the sync input. Rev B on the bench in a photo of 2026-11-06. | A pinout check against the datasheet and a second source; a self-test stage. Its other scripts are superseded by later copies. | `CLAUDE_CODE_CHAT.md`, `docs/MANUFACTURING.md`, `docs/DESIGN_REVIEW.md` |
| **GPSDO-PYNQ-Z2** | Thirteen 10 MHz and twelve 1 pps inputs compared by DDMTD on a PYNQ-Z2. Four layers, one channel tile repeated 13 times. | **Brought up, in use.** Rev A ordered 2026-09-15, built and reworked. Rev B ordered 10-22, built, and recorded on a roof for 121.9 hours in December (taken down 12-20). | One `gen/design.py` feeding schematic, XDC, driver and handbook; a handbook whose pictures are checked against the silkscreen; a statement of what is byte-identical on rebuild (the `build.py` docstring). | `HANDBOOK.md` (generated), `REVB_CHANGES.md`, `REVC_NOTES.md`, `PIN_AUDIT.md`, `design_review/`, `docs/DESIGN_LOG.md` |
| **IcepiZeroADCDAC**, maximal and minimal (in a private repository) | Two versions of one design with a BGA. | **Abandoned:** the BGA would not escape with an autorouter. | Why a BGA's escape is planned and never left to a router. | Not public. |
| **Icepi Zero JLC rebuild** (`jlcbuild`, in the same private repository) | The rebuild of that project that JLCPCB assembled. | **Built** by JLCPCB, after a wrong switch stopped the line. | An order stopped by one wrong part. | Not public. |
| **ECP5-2ADC-2DAC** | A six-layer FPGA board: ECP5 (caBGA256), dual ADC, dual DAC, gigabit Ethernet, SDRAM, FT2232H, HDMI, Pmods. | **Brought up, with faults.** Ordered 2026-10-08, arrived 11-05, board A powered 11-16. It works after two reworks: the FT2232H's supply pins were on the wrong rail and its D+ and D- were swapped. The Pmod sockets are mirrored. | BGA escape, bus "rivers" and FPGA pin swap by construction, proved by placing and routing a pin-plan design; JLCPCB's placement preview computed from the CPL; a bring-up bench whose `--sim` is the RTL plus fake instruments with faults, and a written list of what that dry run does not prove. | `CLAUDE.md`, `BRINGUP.md`, `bringup/REVB.md`, `bringup/PIN_AUDIT.md`, `docs/DESIGN.md`, `DESIGN_REVIEW_RESPONSE.md`, `design_review/` (six reviews; none found the USB faults) |
| **GPiBridge** and **GPiBridge Lite** | A USB-C to GPIB adapter, Prologix-compatible: RP2354A, two transceivers, the plug under the board, a printed housing. Two variants and two revisions from one pipeline. | **Brought up.** Rev A ordered 2026-10-06, two assembled of each variant; bring-up from 11-15; three boards driving real instruments on 11-19. Rev B (42.7 x 18.45 mm, parts on both sides) released 11-21, not ordered. | Firmware compiled for the host as a simulated board on a pseudo-terminal, shared by unit tests, bring-up, third-party libraries and Windows programs under Wine; variants by environment variable; a collision-checked housing; an agent guide that states every gate. | `AGENTS.md`, `PLAN.md`, `DESIGN_NOTES.md`, `BRINGUP.md`, `bringup/STATUS.md`, `bringup/REVB.md`, `REVB_SIZE.md`, `firmware/BOARD_ID.md` |
| **OWLternatingCurrent** ("the Halloween board") | A Halloween board set for a young child: six boards on one two-sided panel (an RP2354A base, tree, perch, bat, two tokens) with LEDs, wireless power, pendulum coils, a bat levitated under a PCB coil and a printed owl. The first with real power: 12 V and amperes into PCB coils. | **Brought up.** In design from 2026-10-07, released 10-09, arrived 11-05, the bat hovering on 11-11. | Panelisation; the fullest release script; late pin assignment from the placed board; physics models that write firmware tables for host tests; an openEMS study with validation cases; printed parts re-measured from their meshes; a build that prints which numbered gates it does not hold. | `PLAN.md`, `DESIGN_REVIEW.md`, `reviews/review_*/`, `BRINGUP.md`, `HANDOFF.md`, `bringup/REVB.md`, `sim/antenna/README.md`, `sim/physics/README.md` |
| **Hertz to Heart** | A Valentine's Day set for a young child: a 120 mm heart whose tuned coil lights battery-less heart tokens through the air (452 kHz), touch pads for holding hands, a pulse sensor, LEDs soldered at home; nine boards on one panel. | **Designed 2026-12-24, not ordered.** | Resonant power through the air with every limit set by hardware; a heat model of the copper as drawn (`sim/physics/heat.py`); firmware tested against a simulated board; a build whose steps run side by side. | Not public yet. `PLAN.md`, `docs/REV_A_RISK.md`, `docs/DATASHEETS.md`, `sim/physics/`, `tools/board_check.py`, `firmware/README.md` |
| **gps-gh-adapters** | Two small two-layer JST-GH GPS-port adapters: Holybro 10-pin to Cube 8-pin, and an any-to-any debugging hub. | **Ordered.** Designed 2026-10-08/09. The tag `revA` reads "rev A, ordered" (10-09). No record of arrival. | The smallest complete G project (25 scripts, two boards, one build): the one to copy for a simple board. | `ORDER.md`, `HANDBOOK.md`, `docs/PINOUTS.md` (generated), `research/PINOUT_EVIDENCE.md` |
| **CostasLink-PYNQ-Z2** ("CostasLink rev A") | A 5 GHz low-latency transceiver on a PYNQ-Z2's header. 120 x 100 mm, four layers. | **Brought up.** Ordered 2026-10-17, back 10-28, two boards run as a link (the README's measured table; `bringup/BRINGUP_LOG.md`). | An ordered JLCPCB release in one script; a logged bring-up bench with a simulated board; documents' numbers checked against the build. | `PLAN.md`, `BRINGUP.md`, `bringup/BRINGUP_LOG.md`, `bringup/REVB.md` (each change a rev B needs, with its measurement), `bringup/FINDINGS.md`, `PIN_AUDIT.md`, `docs/NEXT_BOARD_PLAN.md` |
| **op-amp-pcb** (LAoE Discrete Op-Amp, "the op-amp board") | The discrete op-amp of *Learning the Art of Electronics*, Lab 5L, from six SOT-23 transistors. Two layers, 100 x 100 mm; the silkscreen is the schematic. | **Built, works.** Designed 2026-10-24; review round 1 applied 10-27; pre-order checks 10-29; a rev A board amplified a sine by hand on 11-10. A scripted bring-up was rehearsed on a simulated bench on 11-15 and has not yet met a board. | Independent reviews with their own scripts; documents whose quoted numbers are checked by the build; the strictest CPL overlay check. | `docs/DESIGN_NOTES.md`, `docs/HANDBOOK.md`, `docs/MANUFACTURING.md` (generated: the order form field by field), `design_reviews/`. `BRINGUP.md` and `bringup/` are not yet committed. |
| **motor-pid** (LAoE PID Motor Control Loop, "the PID motor board") | Lab 10L of the same book: a motorized fader held to a target by P, D and I. 170 x 120 mm, silkscreen as schematic; seven LM321, a D2PAK push-pull on 2 oz copper. | **Built, works.** Designed 2026-10-24/27; review round 1 closed; pre-order checks 10-29; working in the README's video of 11-10. | Simulating the circuit as drawn (a SPICE deck from the exported netlist); a thermal model that gates the build. | `docs/DESIGN_NOTES.md`, `docs/HANDBOOK.md`, `design_reviews/` (three reviewers) |
| **AMOD-and-RFMOD** ("the tiles") | Nine 100 x 100 mm boards of analog and RF tiles: one circuit per cell between SMA jacks, its wiring drawn on the silkscreen. | **Ordered, barely tested.** Ordered from 2026-10-29; some arrived, untested as of 11-16; AMOD-P's tiles were then swept from the ECP5-2ADC-2DAC board. The rev A Pmod plugs are mirrored. | A circuit declared once (the tile netlist) with schematic and layout both checked against it; nine boards from one pipeline; generated handbooks; a bring-up plan as data that writes its own visit cards; mutation testing of gateware tests; an RF layout survey. | `PLAN.md`, `PLAN_LEVEL2.md`, `BRINGUP.md`, `bringup/VISITS.md`, `bringup/REVB.md`, `docs/HANDBOOK_<board>.md`, `docs/DOA_<board>.md` (dead-on-arrival risks), `docs/REVIEW_BRIEF.md` |
| **earth-nmr-pcb** | An Earth's-field proton magnetometer. Four layers, 243 x 150 mm. | **Designed only.** The author's review applied 2026-11-03; not ordered. | Design arithmetic as the single source (`sim/design.py` feeds the schematic's values, the circuit check and the documents). Holds the newest S copies of several scripts. | `docs/DESIGN_NOTES.md`, `docs/HANDBOOK.md`, `design_reviews/` (one review) |
| **DroneChirp-TXR** ("the pod") | A drone-borne calibration transmitter for radio telescopes, a SYZYGY pod for the Opal Kelly Brain-1: two 3.75 Gb/s lanes retimed on a GPS-disciplined clock, switched filter bands, two GNSS front ends, a heated zone. Six layers, 80 x 161.5 mm, 995 parts. | **Release candidate, not ordered.** In design from 2026-11-22. RC2.1 (11-27) passed every gate and was never ordered. RC3 was written on 12-18 and awaits the owner's review. Every specification is simulated; nothing is built. | A routed-board gate suite with a planted-fault proof for every rule; a finish that repeats byte for byte; six-layer RF with 2D and 3D field solves, PDN, cavity and thermal-timing gates; a release package with JLCPCB's placement preview computed. | `docs/HANDOFF.md` (current; the README's status is stale), `PLAN.md`, `docs/RC3_PLAN.md`, `docs/review/DECISIONS.md`, `docs/review/RC3_GATE_MAP.md`, `docs/CLAUDE_PCB_AUDIT.md`, `docs/LAYOUT.md` ("RC3's recipe") |
| **DroneChirp-ECP5** | The same transmitter on one board: a Lattice ECP5-5G (caBGA381) at 5 Gb/s, SDRAM, eMMC, Ethernet, 7 to 26 V input, plus the pod's RF circuits. Eight layers, 80 x 236 mm, 1,411 parts, open toolchain. Forked from the pod on 2026-11-25 and kept in step by `tools/parity_check.py`. | **Designed; routing not closed.** Netlist and placement frozen 2026-12-18. The best routing seed left 103 nets in pieces (12-19). No release. The gateware meets timing and passes its testbenches. | A BGA escape planned ball by ball; one FPGA pin plan, checked against two vendor sources, feeding the LPF, the gateware and the documents; a small `build.py`; a host tool tested against the real firmware on a board model; forking a board by overlay tables (`gen/*_board.py`). | `PLAN.md`, `docs/HANDOFF_ROUTING.md` (19.9 and 19.c first), `docs/STACK_8LAYER_PLAN.md`, `docs/PARITY.md`, `gateware/README.md` |
| **CostasLink-FMC** | CostasLink rev A's successor as an FMC card: one 5 to 6 GHz radio link, 7 fast inputs, 6 fast outputs. 168 x 68.5 mm, eight layers, about 830 parts. | **Release written, not ordered.** In planning from 2026-11-25; designed, routed and released by the hand-off of 12-16. One gate is knowingly not met: the RF chain is 1.7 dB short at 5.2 GHz. | The circuit as a model with rules in every power state; one gate runner and a self-test of the gates; as-laid RF simulation as a gate; repair tools for what the router leaves; outside design review by other models, graded. | `HANDOFF.md`, `PLAN.md`, `docs/METHOD.md` (earlier boards' faults by kind, and the method), `docs/DESIGN_NOTES.md` (17 to 19), `docs/ORDER_NOTES.md`, `design-reviews/` (`EVALUATION.md` grades round 1) |
| **meteor-passive-radar** (private) | A receive-only radio node of several boards. | **Design started** (2026-12-15). One board's schematic is drawn; nothing is built. | System simulation before any board; one pipeline for several boards. | |
| **CostasLink-Kria** | A carrier board for an FPGA module. | **Plan and floorplan only** (2026-12-16). | Reading a sibling repository's tables instead of copying them. | |

Not a board: `zynq-usb-wifi` holds USB WiFi drivers cross-built for PYNQ-Z2 kernels, with
deploy scripts. It works on two images, and GPSDO's roof board uses it. Its record is its
`README.md`.

## Names used in citations

Rules in `guide/` name the board that taught them, often by a short name.

- **Lorenz**, "the Lorenz board": AI UNLEASHES CHAOS (`ai_unleashes_chaos`).
- **GPSDO**: GPSDO-PYNQ-Z2.
- **ECP5** with a P or R number, and "ECP5-2ADC-2DAC board A" (the first one powered):
  ECP5-2ADC-2DAC. DroneChirp-ECP5 is a different board and is always written in full.
- **Icepi**, "Icepi jlcbuild": the `IcepiZeroADCDAC` boards and their JLC rebuild. "The Icepi
  Pmod adapter" is a small adapter board in AMOD-and-RFMOD (`icepi_adapter/`).
- **CostasLink**, **CostasLink rev A**, "CostasLink Prompt 31", "CostasLink Response 15":
  CostasLink-PYNQ-Z2.
- **CostasLink-FMC**, "CostasLink-FMC rev B", "CostasLink-FMC D+2": all CostasLink-FMC, which
  is rev B of the CostasLink design. D+2 is its name for the input and output set chosen in
  December 2026, when the board was laid out again at 168 mm.
- **GPiBridge Lite** is a variant of GPiBridge; **GPiBridge rev B** the smaller revision of
  2026-11-21; **GPiBridge A1** one rev A board on the bench.
- **The Halloween board**, **OWL**, "OWLternating Current": OWLternatingCurrent, whose working
  name was `halloween1`.
- **The op-amp board**: op-amp-pcb. **The PID motor board**: motor-pid.
- **AMOD-P**, **AMOD-A** and the other AMOD names, **RF-MOD**, **PhMOD**, **IQ-MOD**, "the
  tiles": boards of AMOD-and-RFMOD. AMOD-2 was renamed PhMOD.
- **The pod**: DroneChirp-TXR. **DroneChirp** alone: the two DroneChirp boards together.
  RC2.1 and RC3 are the pod's release candidates; "DroneChirp-TXR rev B" (2026-11-23) is its
  second design revision, before them.

The numbers:

- **P7** is the owner's seventh prompt in that board's session log, under the heading
  "Prompt 7": `CLAUDE_CODE_CHAT.md` in most boards, `docs/DESIGN_LOG.md` in GPSDO-PYNQ-Z2. A
  "Response" number is the agent's reply to the prompt of that number. Icepi's log is not
  public.
- **r29**, on GPSDO only, is entry R29 of `GPSDO-PYNQ-Z2/docs/DESIGN_LOG.md`, the numbered
  rounds of that design.
- **ECP5 R9** (three rules use this form) is finding R9 in
  `ECP5-2ADC-2DAC/DESIGN_REVIEW_RESPONSE.md`.
- A citation with only a date, such as "(GPiBridge rev B, 2026-11-21)", gives the day the
  lesson was recorded.

[history.md](history.md) is the old lessons file's own table of boards and its status notes,
kept verbatim.
