# The pin audit

The checks that [guide/verification/gates.md](../../guide/verification/gates.md#checks-no-board-ships-without)
says no board ships without, as a table-driven script. It lives here because its first home is
not public. Written 2026-11-16, after a board went to the fab with a dead USB port that an
author's audit and five model reviews had passed; run that day over every board in the tree.

| file | what it is |
|---|---|
| `pin_audit.py` | The engine. `python3 pin_audit.py CONFIG.py [-v]`, exit 1 on any failure. Its docstring gives the config format. It reads a KiCad netlist and checks: every IC supply, reference and ground pin against the range in the board's table; every differential or signed pair from connector to chip, through series parts and pass-through parts; every complementary pin pair on a part that no row of the table walks (listed, or a failure with `PAIR_COVERAGE = True`); rails of different voltage joined through a bead, an inductor or a resistor of 10 ohm or less; and diode paths that conduct from one rail to another. Parts marked do-not-fit are checked both absent and fitted. |
| `BRIEF.md` | The brief an auditing agent is given for one board: how to transcribe the tables from the data sheets (each row quotes its line), what else to check by reading, and how to report. |
| `BRIEF_CONNECTORS.md` | The brief for the third check: every connector that follows a standard, against the standard's drawing, from the placed pads. |
| `boards/` | Example tables, for four public boards: GPiBridge (full, Lite, and end to end), gps-gh-adapters (two boards), op-amp-pcb, motor-pid. Each finds its netlist in the board's repository, cloned beside this one. |
| `connectors/` | The connector checks for the same four boards, and the helper they share (`_pcbs7_lib.py`: placed pads, with its own self-check of the pad transform). |

What it needs: Python 3 and a KiCad netlist (version D or E). The connector checks also read the
`.kicad_pcb`. Nothing else.

What a new board does: copy a table from `boards/`, transcribe its own parts from their data
sheets, and add the run to its build as a gate. A supply pin missing from the table fails; so
does a rail of unknown voltage.

The engine is the one of 2026-11-16 with what DroneChirp-TXR's copy had added by 2026-12-01
(the pair-coverage section and `WALK_NETS`); tables written for the first engine run unchanged.
As recorded on 2026-11-16 and reproduced here with this engine on 2026-12-22: six of the seven
example tables pass; `GPiBridge_GPiBridge.py` fails two rows, a true finding (the bus
transceivers' 4.75 V minimum against a rail that can reach 4.737 V). The four connector checks
report no failure.
