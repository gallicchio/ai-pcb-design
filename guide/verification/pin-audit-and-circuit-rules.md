# Pin audits, electrical rules and the rail resistance tool

Checks of three kinds that several boards share: a part's pins against a second witness, rules on the circuit model, and
resistance along the copper. How to write a check that can fail is in `writing-checks.md`, how to show that it does in
`planted-faults.md`.

## Pin audit against the distributor

- **Compare every symbol's pins with the distributor's drawing.**  AMOD-and-RFMOD's `scripts/check_pinouts.py` reads the
  pin names of each LCSC code from EasyEDA and sets them beside the schematic symbol's: on AMOD-C it found a dual
  transistor whose pins were another part's order and a SAW filter whose output was on a ground pad.  The rest of its
  differences are naming ("+" against IN+); read each against the maker's table and say so in the board's DOA list. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Keep the polarised two-pin parts in the pin-name check.** (motor-pid rev A, 2026-10-29)
  - AMOD's `check_pinouts.py` skips Device:D, LED and C. On motor-pid the diodes, LEDs and electrolytics are exactly where a numbering difference hurts.
  - JLCPCB's KT-0805G numbers its anode 1, so a pin-number fit says +180; at 0, their cathode pad lies on ours, as GPiBridge's preview showed.
- **EasyEDA's `c_spicepin` is the SPICE order, not always the printed pin number.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - Pairing names by it made the PAM8302's pin 2 read IN- and its pin 8 NC.
  - The printed number is the pin group's numeric text; use that when the two differ.
- **A second witness for a part's pins need not be a second transcription.** KiCad's library and an earlier board's
  library are symbols drawn by someone else from the same data sheet, and a built board's symbols have been proven
  by the board. Compare by program, pin number against name, and only read a sheet twice where no such symbol
  exists. Three traps in that comparison: a library names a symbol by part and package, and the same part in
  another package has the same pin count and a different numbering, so match the package; a symbol with unnamed
  pins (an op-amp, a gate) witnesses nothing; and a fuzzy match on names will pair AVDD with DRVDD, so match
  supplies exactly. (CostasLink-FMC, 2026-11-25)
- **JLCPCB's symbol server refuses automated requests** (HTTP 403 on 2026-11-25). Do not plan on it as a witness. (CostasLink-FMC, 2026-11-25)
- **What the second witness found.** A second, independent reading of 23 pin tables agreed with the first on every
  pin. What the comparison did catch was the wrong variant, and my own comparison code pairing the wrong supplies.
  Expect a second witness to catch what was read, not how. (CostasLink-FMC, 2026-11-25)
- **Check every copper pad on the PCB for a net,** not only the netlist. Footprints missing from an exposed-pad table
  left two bucks' and an ADC's thermal pads unconnected. pcb_check now lists no-net pads. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Electrical rules on a circuit model

- **A pin held only by resistors is a level nobody drives, so somebody must compute it.** An enable limited to
  5.5 V on a divider from a 12 V bus, a pull-up to a rail above the pin's maximum: make the model (the typed
  circuit model of "Make the circuit a typed model before anything is drawn",
  `guide/build-system/generators-and-build.md`) solve every
  such net with its supplies at their highest and compare with each pin's limit. (CostasLink-FMC, 2026-11-25)
- **A rule that fails correct circuits will be switched off, so make it right.** The first level rule compared a
  driver's output at its rated load current (12 or 24 mA) with a CMOS input that draws none, and took one rail at
  its lowest for the driver and its highest for the receiver. It failed every translator on the board. Use the
  data sheet's 100 uA row when the load is inputs and resistors of 1 kohm or more, and one voltage for a rail both
  pins share. Then re-run the deliberately wired faults ("Test the rules with faults wired in on purpose") to see
  that the rule still bites. (CostasLink-FMC, 2026-11-25)
- **Run every electrical rule on every pin in every power state, and name the states.** Here: each I/O voltage a
  carrier can give; that voltage off (a blank EEPROM); the auxiliary supply alone; the jack alone; the jack and the
  carrier together; the wrong supply in the jack. A fault that exists in one state only (3.3 V into a pin whose
  supply is off) is found by none of the others. (CostasLink-FMC, 2026-11-25)
- **Test the rules with faults wired in on purpose.** A file of small circuits, each with one fault and the rule
  that must catch it (a 3.3 V output on a 1.8 V pin, a crossed pair, a trigger line with no pull-down, an LDO with no
  headroom, an enable pulled up to 12 V). Re-run it whenever a rule changes: a rule relaxed to stop false alarms must
  still catch its fault. (CostasLink-FMC, 2026-11-25)
  The same for a rule of layout: a track under a shield's wall stopped being a fault when tracks in the wall's gaps were allowed. Planted again, it
  lay in a gap. (a private radio project, 2026-12-30)
- **A split-supply part's ranges are across two pins.** A TLV3801 or OPA2388 on +2.5 and -2.5 V has 2.5 V on its
  positive pin, under its 2.7 V minimum, and 5 V across it, inside. The model's supply rule takes a definition's
  "relative_to" pin; without it every such part is a false error or, worse, a waived one. (CostasLink-FMC, 2026-11-25)
- **A parts list checked against itself passes whatever it says.** Compare the assembly file with the parts on the panel's own board file, both ways, and count the parts marked
  "not fitted" there. (RabbitEars, 2026-12-24, found by an outside review.)
- **Outputs that share a line with their own selects are not two drivers.** The rule allows several outputs on a
  net when each is declared released by a different select (a DAC chain's and an ADC's data-out on one MISO). (CostasLink-FMC, 2026-11-25)
- **A supply-state check must model what the other board drives, and the milliseconds in which this board's own supply is
  still rising.** The checker had states for "running", "host unpowered" and "regulator off", and passed. The host's lines
  were typed as passive contacts, so it could not see that a hot-plugged module with a soft-start switch has its host's
  3.3 V on its logic pins for 13 ms before its own supply arrives. Typing the contacts as outputs of the host's rail and
  adding the state "plugged in, load switch still rising" found the pin at fault (an ADC input rated to its supply + 0.3 V;
  10 k in series limits the current and does not bring the voltage within the rating, as an outside review pointed out: the connection was removed), and showed that the bus pins of three other parts are rated to 5.5 V or more whatever their supply.
  Test such a check by giving it a known fault. (RabbitEars, 2026-12-23.)
  **Nor may the other board's outputs take their supply from the rail this board is handed at the same connector**:
  switching this board off in the model then switches its neighbour's drivers off with it. A radar head's check
  passed "head unpowered" that way. Given the controller as a board on its own supply and a state "head off,
  controller driving", it listed the four synthesizer inputs an outside review had named (rated to 0.3 V over the
  supply; 9.6 mA through each 330 ohm) and a fifth the review had not: the amplifier's enable, whose data sheet says
  "turn off PA enable prior to turning off VCC". Mend the check before answering the finding: it knows the netlist
  better than the reviewer. A state that no part on the board can prevent is listed at every build as notes, beside
  the interface rule that forbids it and the logic that keeps the rule. (DroneSAR, Kimi K3.1 Pro's review, 2026-12-24)
- **Give the model a state for each moment of power-up: "3.3 V is up and the supplies it switches on are not yet",** and let an input with no stated limit take 1 mA
  there, not 10. Two oscillators' I2C pull-ups went to the system's 3.3 V, which rises before the oscillators' own regulators; their sheet wants the pull-ups on
  the part's own supply. The model had seven states, none of them this one, and its default of 10 mA hid the 1.5 mA in another. With the state and the lower
  default the rule finds the fault when it is planted. (ECP5-white-rabbit, found by an outside review, 2026-12-24)
- **Before a design gets its first 0 ohm link or not-fitted option, run the whole build on one.** Two links that choose a
  regulator's voltage (one fitted, one not) stopped the build four times, each at a check that had never met one: the passive
  picker had no code for 0R; the circuit model called the net that only the not-fitted part completes a one-pin net; the
  silkscreen check found the board's title over the new pad; the release's value check divided the ordered value by the
  asked one. The model now holds a net completed only by a not-fitted part to be an option, and the release compares by
  difference. (DroneSAR-C, 2026-12-24; `gen/model.py` is BenchRF's, so its next user meets the same)
- **A check that remembers what it has seen must remember all that it compares.** One skipped the codes it had read, so a wrong part with a code that is right elsewhere on the board passed.
  Only a planted fault showed it. (DroneSAR-D, 2026-12-25)
- **A planted copy differs from the original in its fault alone, its file name too, and the test asks for that fault's own message.** Copies with other names stopped the release because
  the plots are named after the board, not because of the fault. (DroneSAR-D, 2026-12-25)
- **When a gate's limit is lowered for one region, another gate must ask there what the first no longer asks.** Between a 0.8 mm ball grid's vias no gap can be 0.5 mm wide, so the neck check asks 0.15 there,
  and the supply solution asks 2 A/mm of all the gaps together. Then run the changed gates on the old, faulty board: they must still fail it. (DroneSAR-D, 2026-12-25)

## Rail resistance tool

- **A copper graph's T-junction test: the copper's overlap, not the end point inside the other track** (same day).
  A rail-resistance tool joined a track's end to another track's body only when the end point lay within the other's
  half width. A 0.2 mm track ending exactly on another's edge (0.1000 mm from its centre line) failed that by the
  float's last digit, though the two overlapped by 0.2 mm and DRC joined them; a chip pin read "unreached". Test the
  distance against both half widths less the minimum overlap the thin-join check asks (0.05 mm). (CostasLink-FMC rev B, 2026-12-09)
- **A rail resistance tool that makes one node of a net's whole pour on a layer shorts its islands together** (same
  day). CostasLink-FMC's rail_drop linked every via and pad inside any of a rail's fill polygons on a layer to one
  zero-resistance node. A supply poured on the power layer in fifteen separate pieces then read as one sheet:
  3V3_D's far end showed a 35 mm jump for 12 mOhm, and seven pins on three other rails (N2V5 up to 323 mOhm, a
  2.5 V rail 53 mV at its current) passed the gate on every board until then. Make each filled polygon (each island)
  its own node, and join the tracks that end in or cross an island. Each island is still one point, so the figure
  stays a lower bound. Test a resistance tool on a rail you know is broken in pieces before trusting its passes. (CostasLink-FMC D+2, 2026-12-16)
- **DRC's `connection_width` says a neck is thin, not whether anything needs it.** Shrink every filled polygon by half the limit and count each net's pieces again: the
  same count means every neck was spare copper. Call `Unfracture()` first: a filled polygon's holes are joined to its edge by slits, and shrinking opens them into false
  cuts. (KiCad 10.0.7, a private radar receiver board, 2026-12-23)
