# Board histories, as the old lessons file told them

Moved verbatim from `CLAUDE_PCB.md`. The curated index of boards is [README.md](README.md).

| board | outcome | where the history is |
|---|---|---|
| **AI UNLEASHES CHAOS** (Lorenz attractor, `ai_unleashes_chaos`) | Built by JLCPCB; worked first time, including the RGB lamp and the sync input | its `CLAUDE_CODE_CHAT.md`, `docs/MANUFACTURING.md`, `docs/DESIGN_REVIEW.md` |
| **GPSDO-PYNQ-Z2** | Built by JLCPCB; brought up; rev B list from real measurements | `GPSDO-PYNQ-Z2/README.md` (rounds and prompts), `REVB_CHANGES.md`, `DESIGN_REVIEW_RESPONSE.md`, `HANDBOOK.md` |
| **Icepi Zero JLC rebuild** (`IcepiZeroADCDAC/jlcbuild`) | Built by JLCPCB after a wrong switch stopped the line | `IcepiZeroADCDAC/jlcbuild/README.md` |
| **ECP5-2ADC-2DAC** | Designed, five LLM reviews reconciled, not yet ordered | `ECP5-2ADC-2DAC/CLAUDE_CODE_CHAT.md`, `DESIGN_REVIEW_RESPONSE.md` |
| **IcepiZeroADCDAC** (maximal/minimal) | Abandoned: the BGA would not escape with an autorouter | `IcepiZeroADCDAC/README.md` |
| **GPiBridge** and **GPiBridge Lite** (USB-C to GPIB; designed here, then moved to its own public repository, github.com/gallicchio/GPiBridge, cloned beside this one at `../pcbs/GPiBridge`) | Both ordered from JLCPCB on 2026-10-06, 2 assembled of each; received in November; bring-up prepared 2026-11-15 (every step run against the firmware on a simulated board, seven firmware faults fixed before any board had power), no board powered yet | its `CLAUDE_CODE_CHAT.md`, `PLAN.md`, `DESIGN_NOTES.md`, `BRINGUP.md`, `bringup/STATUS.md`, `bringup/REVB.md`; its `CLAUDE_PCB.md` is a public snapshot of this file |
| **Halloween board** (`halloween1`: a cute, physics-y board for a young child, the first with real power: 12 V, amperes into PCB coils) | In design from 2026-10-07 | its `CLAUDE_CODE_CHAT.md`, `PLAN.md` |
| **GPS GH adapters** (`gps-gh-adapters`: JST-GH GPS port adapters, Holybro 10-pin to Cube 8-pin and an any-to-any debugging hub; public, github.com/gallicchio/gps-gh-adapters) | Designed 2026-10-08/09, rev A, not yet ordered | its `CLAUDE_CODE_CHAT.md`, `research/PINOUT_EVIDENCE.md` |
| **LAoE Discrete Op-Amp** (`op-amp-pcb`: the Lab 5L op-amp of *Learning the Art of Electronics* from the book's six SOT-23 2N3904/2N3906 on a 100 x 100 mm board whose silkscreen is the schematic, for a first electronics lab; public, github.com/gallicchio/op-amp-pcb) | Designed 2026-10-24, rev A; design review round 1 (author, Gemini 4 Argon, Kimi K3) closed and applied 2026-10-27 (`design_reviews/`); the 741-style current limit replaced by one 330 ohm resistor inside the loop 2026-10-28; pre-order checks of 2026-10-29 (JLCPCB's drawings overlaid by the upload CPL, pin names, pages fitted, one rail missing simulated) passed; ordered, and a rev A board amplified a sine by hand on 2026-11-10; bring-up planned and rehearsed on a simulated bench 2026-11-15, not yet run on a board (section 32) | its `CLAUDE_CODE_CHAT.md`, `docs/DESIGN_NOTES.md`, `docs/HANDBOOK.md`, `BRINGUP.md`, `bringup/REVB.md` |
| **LAoE PID Motor Control Loop** (`motor-pid`: Lab 10L of *Learning the Art of Electronics*, a motorized fader held to a target by P, D and I on a 170 x 120 mm board whose silkscreen is the schematic; seven LM321 singles, a D2PAK push-pull on 2 oz copper, a PTC fuse ahead of DRIVE; public, github.com/gallicchio/motor-pid) | Designed 2026-10-24/27, rev A, design review round 1 closed (three reviews applied); pre-order checks from the newer lessons 2026-10-29 (section 28), BOARD_DATE 2026-10-29, being ordered | its `CLAUDE_CODE_CHAT.md`, `docs/DESIGN_NOTES.md`, `docs/HANDBOOK.md` |
| **DroneChirp-TXR** (`DroneChirp-TXR`: a SYZYGY transceiver pod for the Opal Kelly Brain-1 that retimes two GTP lanes in NB7V52M flip-flops into a four-band filter bank, 10 MHz-1.9 GHz, for a drone-borne calibrator over radio telescopes; heater-regulated zone) | In design from 2026-11-22; moved to six layers and routed to DRC 0 (release candidate 1, 2026-11-25); a fix round for pair skew, power and taps, then release candidate 2 | its `CLAUDE_CODE_CHAT.md`, `PLAN.md`, `docs/LAYOUT.md`, `docs/SIMULATION_PLAN.md`, `design_reviews/` |
| **DroneChirp-ECP5** (`DroneChirp-ECP5`: DroneChirp-TXR's one-board twin, an LFE5UM5G-45F driving the same filter rows at 5 Gb/s, with SDRAM, microSD, eMMC and Ethernet; kept in step with the pod by `tools/parity_check.py`) | In design from 2026-11-25: schematic, placement and planned copper done, thermal accepted; routing campaigns under way | its `CLAUDE_CODE_CHAT.md`, `docs/HANDOFF_ROUTING.md`, `docs/PARITY.md` |
| **CostasLink-FMC** (`CostasLink-FMC`: CostasLink rev A's successor as a single-width FMC module, one low-latency 5 GHz link with eight window comparators, an ADC that closes its loops in the FPGA, detector inputs and Pockels triggers; for the ZCU102, ZC706, ZedBoard and a later carrier) | In planning from 2026-11-25: the specification, the FMC facts and the carriers' pin maps; no schematic yet | its `CLAUDE_CODE_CHAT.md`, `PLAN.md`, `docs/research/`; section 45 here |

Two second-level boards, twenty-one tiles, laid tile by tile in one session and taken to ERC 0, DRC 0 and every fab
check.  What they taught (AMOD-2 and RF-MOD-2, 2026-10-25):

Section 28's KF301 finding was fixed here the same day (CPL +180, body 3.7 / 4.0, a wire-face check in `check_outputs.py`).
What follows is what the nine boards' checks added. (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)

Nine boards, 104 tiles, about 200 jacks, and Jason at the bench only in short windows between other bring-ups ("it'll be
easy for me to get confused when I pop in and change some physical configuration, so you'll need to always remind me of
where we're at so that I can sit down and *correctly* do what needs doing").  Written before any of the boards was
powered: what the planning itself taught.  The plan and its tool are `AMOD-and-RFMOD/BRINGUP.md` and `bringup/`. (AMOD and RF-MOD bring-up plan, 2026-11-15)

Two assembled boards, ten days in their bag, and the same constraint as section 30 (Jason: "The limiting factor will be
my time in the lab").  Written before either was powered.  Section 30's visits, status file, pictures and rehearsal
apply here too and are not repeated; these are what this board added.  The plan is `ECP5-2ADC-2DAC/BRINGUP.md`, the
tool `bringup/bench.py`, the rev B rows they produced `bringup/REVB.md`. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)

Assembled rev A boards, one already working by hand, and the constraint of sections 30 and 31 (Jason's minutes at the
bench).  Written before the scripts met a board.  The visits, the status table, the pictures and the rehearsal on a
simulated bench are sections 30's and 31's and are not repeated; these are what a small analog teaching board added.
The plan is `op-amp-pcb/BRINGUP.md`, the tool `bringup/`, the rows it produced `bringup/REVB.md`. (op-amp board bring-up plan, 2026-11-15)

- **USB PROG was dead on arrival.** The FT2232H's VPHY and VPLL were on 1.8 V, not 3.3 V, and its D+ and D- were
  swapped. Both are now the block at the top of this file and gate 2a-2c of section 10: scripts that fail the build,
  and checks every review brief asks reviewers to redo from the data sheets. (ECP5-2ADC-2DAC board A, 2026-11-16)

A board cut from 60 x 25.5 mm to 42.7 x 18.45 mm, parts on both sides, a QFN-60 with 0.4 mm pitch, routed by plan plus
the grid router. It closed (1 KiCad item, the same on both variants) after these were learned. (GPiBridge rev B, 2026-11-21)

The pod's docs/gnss_timing/GPSDO_LESSONS.md maps each lesson. Two of them are general (GPSDO-PYNQ-Z2 and DroneChirp-TXR, 2026-11-24):

The successor to CostasLink rev A is an FMC module (`CostasLink-FMC`). These came out of its plan, before any
copper. Its `docs/research/FMC_FACTS.md` has the sources. (CostasLink-FMC, 2026-11-25)
