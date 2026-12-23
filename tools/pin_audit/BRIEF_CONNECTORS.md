# Check 3, connectors against their drawings: the brief for each board (2026-11-16)

**Why.**
- **The fault.** ECP5-2ADC-2DAC rev A's Pmod sockets J303/J304 appear to be mirrored end to end against the Pmod
  spec. The netlist is right: Pmod pin k is on pad 2k-1. But the footprint is turned 180 degrees at the board's east
  edge, so pad 1, and with it IO1, ends up at the south end. The spec's figure 5 puts pin 1 at the north for a host
  port on an east edge, seen from the top.
- **The consequence.** A bought Pmod plugged in the usual way meets +3V3 on its IO1 pin, and its own VCC and GND land
  on FPGA lines.
- **Why nothing caught it.** Netlist checks cannot see this: every net is right and only the placement is wrong. It is
  item 3 of "Checks no board ships without" in `guide/verification/gates.md` and gate 2d of its numbered gates.
- **The request.** Jason (2026-11-16): "Go through all of the boards and look for that 'third kind of error' about
  connector orientations." Read `BRIEF.md` beside this file for the rules that also apply here: severities, where
  things go, and public repositories.

## What counts

Every connector or mated part whose correctness depends on **where its pads are**, not only on which nets they carry:

1. **A standard connector against the standard's drawing:**
   - Pmod (host socket and module plug, 6- and 12-pin);
   - SYZYGY (pod and carrier);
   - Raspberry Pi 40-pin (HAT on the bottom side, or a socket);
   - Arduino shield and Nucleo morpho headers;
   - PYNQ-Z2 shield headers;
   - JTAG and debug headers (ARM 10- and 20-pin, Xilinx 14-pin, Lattice or FTDI 2x5);
   - Qwiic and STEMMA QT, which are pin-ordered JST-SH;
   - USB-C, micro-B and A;
   - HDMI;
   - RJ45 with magnetics;
   - microSD;
   - barrel jacks (centre polarity, and which pad is the centre);
   - GPIB / IEEE-488;
   - DB9 RS-232;
   - FMC.
2. **A board that mates with another board,** whether ours or bought:
   - the PYNQ-Z2 shields on the PYNQ-Z2's own headers;
   - the Icepi adapters on the Icepi Zero;
   - a HAT on a Raspberry Pi;
   - plugs into sockets: AMOD and RF-MOD plugs into the ECP5's and the Icepi adapter's Pmods;
   - stacked boards and tree-perch joints (OWL's known REVB 1.9 is this class).

   **Mate them geometrically.** Bring both boards' placed pads into one frame, with the bottom-side mirror and the
   rotation done properly. Check that pad n sits over pin n and that each net meets the net of the same function.
   A scratch script, `stack_check.py`, did this for the Icepi adapters; it was not kept.
3. **A bought module or cable that plugs onto a header:**
   - an AliExpress AD/DA module onto an adapter's J2;
   - a GPS module;
   - a JST-PH battery, where you check the red wire against the + pad;
   - an IDC ribbon, where you check pin 1 to the stripe, which way the key faces, and whether a cable between two of
     our boards arrives mirrored.
4. **A footprint whose pad numbering disagrees with the physical part's own numbering.** Examples are a JST or Molex
   footprint numbered from the other end, a USB-C footprint's A and B sides, and a barrel jack's pad numbers. Check
   these against the part's data sheet drawing.

## How to check

- **Placement:** work from the placed pads in the `.kicad_pcb`, not the netlist. For each connector, record:
  - the side (F or B) and the rotation;
  - every pad's absolute position and net;
  - for right-angle and edge parts, which way the opening faces and which board edge it overhangs;
  - for 2-row right-angle parts, which row is upper and which is lower. On a KiCad horizontal header or socket, the
    odd pads are the row farther from the opening, which is the upper row, because the upper row's leads bend
    farther back.
- **Footprint geometry:** get it from the footprint inside the board file, not from your memory of the library.
- **Parser:** KiCad 5 board files say `(module ...)` and later ones say `(footprint ...)`. Pad positions are relative
  to the footprint and rotate with it. In KiCad, y grows downward. Parts on B.Cu are already mirrored in the file's
  pad coordinates in KiCad 6 and later; check this on one known part before you trust your parser.
- **The truth:** compare against the drawing in the standard or the part's data sheet, and cite the PDF, page and
  figure. Render the page and look at it (`pdftoppm -r 80 -f N -l N -png`). The Pmod spec is
  Digilent's `pmod-interface-specification-1_3_1.pdf`. Figure 2 (page 4) is a module
  plug on a west edge; figure 5 (page 5, detail D) is a host socket on an east edge. Both are top views.
- **No drawing on disk:** fetch the standard or data sheet into the scratch area. Failing that, mark the row
  `MEMORY` and *uncertain*, and say what settles it, for example "buzz a bought module's GND pin to board ground".
- **Second-hand claims do not count:** "verified", a README, a comment or an earlier review is not evidence. Work out
  the placement yourself.

## Where things go

- **Scripts:** write your checker as `tools/pin_audit/connectors/<project>.py`. Keep helpers inside it
  or in `connectors/_<project>_lib.py`, because other agents are writing alongside you; do not create shared
  files. Keep its output as `connectors/<project>.out`.
- **Report:** append a section `## Check 3: connectors against their drawings (2026-11-16)` to the project's existing
  `PIN_AUDIT.md`, or create the file if it has none. Put the red flags first, as a table: severity, board,
  connector, finding, evidence (the pads and the drawing), what it does on a built board, and a workaround or fix.
  After that, give the list of connectors checked, with counts, then what was not checked and why. Edit by
  appending: do not rewrite the earlier sections.
- **Pointers:** for a BLOCKER or HIGH in a private repository, append one row or line to the project's own rev-B or
  issues list that points to `PIN_AUDIT.md`. Make it a small exact edit, because other sessions may have those files
  open. Public repositories (AMOD-and-RFMOD, GPiBridge, gps-gh-adapters, OWLternatingCurrent): write only
  `PIN_AUDIT.md`.
- **Rules:**
  - Read anything in the board repositories.
  - Change no design file, generator or gateware. One separate agent is changing the Icepi Pmod adapter;
    leave that board to it.
  - Run no project build script.
  - Commit nothing, and touch no instrument.
  - Use a scratch `KICAD_CONFIG_HOME` when running KiCad.
- **Honesty:** be honest about false positives and about anything you are unsure of. Mark a row *uncertain* and say
  what measurement or bought part would settle it.
- **Report back:** your final message lists every BLOCKER, HIGH and MEDIUM row, one line each, with its board and
  file. Report LOW and INFO rows as counts only.
