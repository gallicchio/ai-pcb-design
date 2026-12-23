# Pin audit: the brief for each board (2026-11-16)

**Why.** ECP5-2ADC-2DAC rev A came back from JLCPCB with its USB programming port dead. The FT2232H's VPHY and VPLL
(pins 4 and 9) were fed 1.8 V, but the data sheet says 3.0-3.6 V. Its D+ and D- were also swapped: the generator
wrote `u.pin("8")` for DM, but pin 7 is DM. The author's pin audit and five LLM design reviews all passed both faults.
Jason (2026-11-16) asked for those checks to be run over that board and every other board in the tree, with any
red flag recorded where it belongs. The rules are "Checks no board ships without" at the top of
`guide/verification/gates.md` in this repository, and gate 2a-2c of its numbered gates. Read them first.

This is the brief each auditing agent was given that day, with the paths changed to this repository's.

## What to run on each board

1. **Power pins, by voltage** (`tools/pin_audit/pin_audit.py`, the shared engine; its docstring gives
   the config format):
   - Write `tools/pin_audit/boards/<project>_<board>.py`.
   - **PARTS: every IC's supply, reference and ground pins, by pin number**, transcribed from the data sheet's pin
     table. Each entry gets the allowed range from the recommended operating conditions, not the absolute maximum,
     and the source as `'file:line "quote"'`.
   - Where the data sheet is not on disk, find it (the project's `datasheets/` or `docs/`). Failing that, fetch the
     manufacturer's PDF into the scratch area and run `pdftotext -layout` on it. If neither works, write the range
     from knowledge and mark the source `MEMORY (not checked against the data sheet)`. Count those rows in the
     report.
   - **RAILS: each rail's voltage derived from its source, not from its name.** That means the regulator's part
     number and fixed output, or its feedback divider and the data sheet's VREF (state the arithmetic), the
     connector's input, or a measured value where the bring-up logs have one.
   - **A rail whose name disagrees with its derived voltage is a red flag in itself.**
   - Rails behind a bead, an inductor or a resistor of 10 ohm or less are inherited automatically and named.
2. **Pair polarity, connector to chip** (the same config's PAIRS and PASSTHRU):
   - Cover every USB D+/D-, every LVDS, TMDS, MIPI and SATA P/N pair, Ethernet MDI+/-, CAN H/L, RS-485 A/B, every
     differential clock, and every differential analog input or output (an ADC's VIN+/VIN-, a DAC's IOUTA/IOUTB,
     a fully differential amplifier's sense).
   - For analog chains, also check that the sign through each stage is what the design notes claim. Trace it
     through the netlist and state it.
   - For ESD arrays and switches, put their data sheet's internal pin pairing in PASSTHRU.
3. **By reading, in the same report:**
   - **Pin numbers that the generator chose by number** (`pin("8")`, a pin map, a dict): check every one against
     the data sheet's table, by function.
   - **Discrete pinouts:** every transistor's B/C/E or G/D/S, every diode's and LED's A/K, every regulator's
     IN/OUT/GND/EN/FB, against the land pattern's numbering and the part's data sheet. SOT-23 and SOT-89 variants
     differ between makers.
   - **Logic levels between chips:** each driver's I/O rail against each receiver's VIH and absolute maximum.
     Also any pin tied to a rail above its absolute maximum, and any enable, reset or strap pin left floating
     where the data sheet forbids it.
   - **Each regulator:** its input range against its supply, its output against what it feeds, and its dropout at
     the minimum input.

**What does not count as evidence:** a schematic note, a generator comment, a README, "verified" in a review brief,
or a previous review's conclusion. Re-derive from the data sheet.

## Where things go

- **Configs:** `tools/pin_audit/boards/`. Run each with
  `python3 tools/pin_audit/pin_audit.py <config> -v > <name>.out`
  and keep the output file.
- **The netlist:** use the project's own, but check it is current. Its date must be newer than the schematic's, or
  it must match the shipped/ordered revision; say which. If there is none, export it to the scratch area with
  KiCad 10.0.7 (or 9.0.9.1 for KiCad 9 projects):
  `kicad-cli sch export netlist -o <scratch>/x.net <file>.kicad_sch`, with
  `KICAD_CONFIG_HOME=<scratch>/kicadcfg`.
  Never write into a project's build output, and never run a project's build script: they rewrite files under
  review.
- **The report:** `PIN_AUDIT.md` in each project's directory (a repo holding several boards gets one file with a
  section per board). Write it in this order:
  - **the red flags first**, as a table: severity, board, the finding in one sentence, evidence (the netlist pins
    and the data sheet line), what it does on a built board, and a workaround or rework if the board exists;
  - then what was covered, in counts;
  - then what was not checked and why;
  - then where the configs and outputs are.

  Severity:
  - **BLOCKER:** the board cannot work, or a part is damaged.
  - **HIGH:** a function is dead or out of spec.
  - **MEDIUM:** a margin is gone.
  - **LOW**, **INFO**.
- **The project's own rev-B or issues list** (REVB.md, REVB_CHANGES.md, ISSUES, a README section): only for
  **BLOCKER and HIGH**, append **one row or line** that points to `PIN_AUDIT.md`. Use a small exact edit, never a
  rewrite: other sessions may have these files open. If the project has no such list, `PIN_AUDIT.md` is enough.
- **Rules:**
  - Read anything in the board repositories.
  - Write only the configs, the outputs, `PIN_AUDIT.md`, and those one-line pointers.
  - Change no design file, generator, gateware or bench file.
  - Commit nothing.
  - Touch no instrument.
  - Some projects are public repositories (GPiBridge, gps-gh-adapters, others): write nothing in them but
    `PIN_AUDIT.md`.
- **Parts not fitted (added 2026-11-16 afternoon):** the engine checks the board as built and with each DNP part
  fitted (see its docstring). Mark DNP parts the netlist does not mark in the config's `DNP`. Give a pair line that
  exists only through a DNP part its `needs` set.
- **Also run the third check** (item 3 of "Checks no board ships without"): every standard connector (Pmod, SYZYGY, HDMI, USB-C, JTAG) against its standard's drawing, from the placed pads.
- **Be honest about false positives.** A failure that turns out to be the table's mistake gets its row fixed, not
  hidden. A finding you are unsure of is marked *uncertain*, with what would settle it.
