# Interface standards and mezzanines

## Pmod

- **Take a Pmod connector's pins from where the pads are, in the frame of the specification's figure, never from pad numbers.**
  In the specification 1.3.1, figure 2 is a module's plug seen from the component side with its pins pointing left: pin 1 is at the
  top, 1-6 run down the row farther from the board's edge, 7-12 down the row at the edge. Figure 5 is a host's socket on a right-hand edge, pin 1
  also at the top. For three right-angle 2 x 6 parts this gives:

  | part and footprint | pin k (1-6) | pin k+6 |
  |---|---|---|
  | plug PZ254R-12-12P (C492434), JLCPCB's numbering | pad 2k | pad 2k-1 |
  | host socket, KiCad's `PinSocket_2x06_P2.54mm_Horizontal` | pad 13-2k | pad 14-2k |

  - **What it cost:** AMOD-A, RF-MOD and six more rev A boards were laid to mate with ECP5-2ADC-2DAC rev A's socket, which is itself mirrored
    end to end. The two fit each other and nothing else: in a standard host 3.3 V and ground meet I/O lines. Two of our boards agreeing
    proves only that they agree. (Found 2026-11-16, corrected in rev B, 2026-12-30)
  - **Two checks that cannot share a mistake:** `check_pmod.py` compares the placed pads with figure 2 and knows nothing of any host;
    `check_mating.py` lays every plug against every host's socket from both board files and knows nothing of the specification. The first
    catches six planted faults and all eight rev A boards; the second finds rev B fitting each standard host and rev A fitting none of them. (AMOD-and-RFMOD, 2026-12-30)
  - **Side by side:** ports are 22.86 mm apart, so a module wider than its port must have its plug within 12.7 mm of the corner on pin 1's
    side, or it blocks the next port on both sides.
- **A passive board can take a little power from the Pmod.**  A step attenuator (150 uA) and an oscillator (2 mA) run on
  the host's 3.3 V through the board's own plug, with no USB tile (Jason: "If something can run on 3.3V, it could still
  be plugged into the PMOD port").  Pour the 3.3 V on an inner layer and give it a PWR_FLAG in the schematic: no
  regulator pin drives it. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)

## SYZYGY

- **When a carrier leaves room, the pod's shape is a design variable.** (DroneChirp-TXR, 2026-11-22)
  - The Brain-1's transceiver port is alone on its edge, but its corner holes sit where a pod wider than 50 mm would
    cross the carrier.
  - A T works: the standard 50 mm tongue over the carrier and a wider body beyond its edge. The body gave the filter
    rows and the routing room.
  - Read the carrier's mechanical drawing, not the spec's pod width, before deciding.

## FMC modules and their carriers

**A mezzanine module is designed against the carriers on the shelf, not against the standard**

- **Ask first which carriers and instruments are on the shelf.** A ZC706, a ZedBoard and a second ZCU102 came out in
  the second prompt. They turned "design a carrier, then test" into "test on four boards already here", and added a
  requirement (the module's I/O at 2.5 V as well as 1.8 V) that the first plan did not have. (CostasLink-FMC, 2026-11-25)
- **Read every target carrier's pin map before assigning one pin.** The standard gives 34 pairs. The ZCU102's second
  site connects 30 and spreads the upper half over three FPGA banks. On all five sites in the lab LA00-LA16 is one
  bank, so everything a clockless path combines goes there, and nothing the module needs goes on LA30-LA33. (CostasLink-FMC, 2026-11-25)
- **Two sources for a pin map, compared by a script that fails the build.** Analog Devices' FMC table and Vivado's
  board file disagreed about one pin of the ZCU102 (`tools/fmc_carriers.py`). The user guide's table settled it, and
  the vendor's own board file was the wrong one. Either alone would have been believed; the settled answer goes into
  the script with its page number. (CostasLink-FMC, 2026-11-25)
- **A clock goes only on a pair that is clock-capable on every carrier.** The standard marks four LA pairs "_CC".
  The ZC706's HPC site routes two of them to ordinary pins. Only CLK0_M2C, CLK1_M2C and LA00 are safe on all five. (CostasLink-FMC, 2026-11-25)
- **The I/O voltage is the carrier's, and it differs.** UltraScale+ HP banks stop at 1.8 V. 7-series HR banks
  terminate an LVDS input on the chip only at 2.5 V. A module for both has every VADJ-fed pin in the power-pin audit
  at both voltages. (CostasLink-FMC, 2026-11-25)
- **A blank identity EEPROM is the state every new module arrives in.** JLCPCB fits it blank, and a ZCU102 gives a
  card it cannot identify 0 V of VADJ. So: the EEPROM on the auxiliary 3.3 V alone, the module's own rails never
  waiting for VADJ or for the carrier's power-good, and a script that builds the image and writes it through the
  carrier. (CostasLink-FMC, 2026-11-25)
- **A signal's direction can differ between revisions of a standard.** FMC pins G2/G3 are a clock from the carrier
  in the 2008 text and a clock to the carrier on every AMD board. Take the direction from the carriers' guides. (CostasLink-FMC, 2026-11-25)
- **A carrier's pin map belongs to a board revision.** The ZCU102 moved four FMC pairs between revision D and 1.0
  (AMD's answer record 68050), and Vivado's board file still carries one of the old pins. Ask which revision is on
  the shelf, and write the revision into the generated map. (CostasLink-FMC, 2026-11-25)
- **A third source is a witness, not an oracle.** The user guide was added to the tool as the deciding source, and
  at once "corrected" two pins that the other two sources had right: its PDF text clips "AG10" and "AG11" to "AG1".
  Two of three decide; a ball the text gives to two nets is thrown out; a person's settlement names its document. (CostasLink-FMC, 2026-11-25)
- **The carrier's real mechanics, measured.** A double-width FMCOMMS5 needs spacers on a ZCU102, and two 69 mm
  modules side by side have about 1 mm between them. Before the outline is drawn, a photo of the real board with a
  ruler goes on `docs/TO_FETCH.md`, and a card mock-up is tried on it. (CostasLink-FMC, 2026-11-25)
- **A gate fails on what a carrier enforces and warns on what it does not.** The FMC's rail currents are limits; its
  10 W a module is a thermal convention. The budget script exits non-zero on the first and prints the second, with
  the plan saying what is done about the heat. A gate that can never pass gets ignored. (CostasLink-FMC, 2026-11-25)
- **A standard's power limits are a budget to close before the schematic.** FMC allows a module 10 W and 1 A at
  12 V. A radio with a PA is at that limit: the budget is a script's output, and an auxiliary DC jack is the way out. (CostasLink-FMC, 2026-11-25)
- **When a second site lacks pins, put there what a second module can do without, and say what it loses.** The low
  bits of an ADC and a qualifying threshold went to the four pairs one FMC site does not connect. (CostasLink-FMC, 2026-11-25)

## Debug and telemetry connectors

- **A board for other people carries published connectors, not a custom debug port.** A plan proposed one "bench
  port" header for the console, reset, the telemetry I2C bus and a few rail taps. Jason, 2026-12-22: "If I make a
  bunch of open source boards for different people, I want them to have very standard interfaces -- even if that
  meant plugging and unplugging a few more things. As a consumer of open hardware projects, I'd be turned off by
  someone's custom bench port." No published standard bundles those signals, so use the published one for each:
  - USB-C for power and USB;
  - the Raspberry Pi 3-pin debug connector on a board with one of its microcontrollers: a 3-pin JST-SH carrying
    UART or SWD, marked "UART" or "SWD" (Raspberry Pi's specification RP-003139-SP);
  - a Qwiic or STEMMA QT socket on a telemetry I2C bus: a 4-pin JST-SH with ground, 3.3 V, SDA and SCL;
  - Pmod for digital add-ons (above).

  A Qwiic socket carries 3.3 V on pin 2: a host that has its own supply leaves that pin open, or two powered boards
  fight. (planning a bench power unit, 2026-12-22; from planning, not yet built into a board)

## Pixhawk and CubePilot GPS ports

- **A vendor's interface table can be wrong; its schematic and the firmware decide.**
  CubePilot's own GPS1 table says the safety button is "shorted to GND on press". Their
  Cube Orange schematic has a 1.5 k pull-down on SAFETY, and ArduPilot's IOMCU hwdef says
  `PB5 SAFETY_INPUT INPUT PULLDOWN`: the button pulls up to 3.3 V. Two CubePilot pages also
  swap GPS1's TX and RX against their own carrier schematic.
