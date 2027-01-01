# Fast digital

Read when the board has edges faster than about a nanosecond, differential pairs, memories or an FPGA.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [A control whose idle must be safe rests where an absent host leaves it](fast-digital.md#straps-and-safe-idle-states)
- [Every pad hung off a fast line forms a branch, so model the branch tree at the line rate](fast-digital.md#fast-vias-stubs-and-branches)
- [Walk each pair's pads, station by station, and record which side P is on](fast-digital.md#differential-pair-skew-and-twist)
- [A clock buffer's minimum input edge rate is a requirement to check like a voltage](fast-digital.md#edge-rates-lines-and-impedance)
- [Match differential pairs in delay, not length, and keep both legs on one layer class](fast-digital.md#differential-pair-skew-and-twist)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- A router that cannot see the plane splits will run a fast lane under a supply pour: [routing/stackup-pours-and-fanout.md](../routing/stackup-pours-and-fanout.md#pours-and-plane-nets)
- Power integrity: keep the supply's impedance below Z_target = ΔV allowed / ΔI step from DC up to the edge rate: the regulator at low frequency, bul: [power/power.md](../power/power.md#decoupling-and-rail-impedance)
- Model a coupled pair by its coupled impedance, not as two single lines: [simulation/field-solves.md](../simulation/field-solves.md#what-the-solver-gets-wrong)
- A transceiver (SERDES) buys throughput and timing resolution, not latency: [rf/latency-links.md](../rf/latency-links.md#latency-links-and-decision-thresholds)
- Work out a line's resting voltage with the pulls that no drawing shows: [schematic/checks-and-resting-levels.md](../schematic/checks-and-resting-levels.md#resting-levels-of-control-lines)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [fast-digital.md](fast-digital.md) | Fast digital | 60 | 31 KB (~8k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Fast digital](fast-digital.md)

**[Edge rates, lines and impedance](fast-digital.md#edge-rates-lines-and-impedance)** (14 rules, newest 2026-12-31)

- Check every net's edge rate against the fast-net list
- Edges, not clocks, set the bandwidth
- Sweep the drive strength of every unterminated bus before ordering, with the routed copper
- A slow serial bus behind a fast level translator still needs a series resistor; the FPGA's gentle drive ends at the translator
- A trace is a transmission line
- Impedance comes from the fab, not from a formula
- Wide pads (AC-coupling capacitors, connector pads) drop the impedance: void the reference plane under them
- Simulate the risky nets
- A termination node carries the signal; route it as part of the RF chain
- Read every fast net on the routed board for what hangs on it
- A clock buffer's minimum input edge rate is a requirement to check like a voltage
- One oscillator for two chips: add up both loads and the line, and hold the sum against the load on its sheet
- A node that several drivers join is a line, and its source impedance is theirs in parallel
- An assumed driver edge can invent a shortfall: get the maker's IBIS model before acting on an edge rate

**[Return paths, pairs and buses](fast-digital.md#return-paths-pairs-and-buses)** (8 rules, newest 2026-12-30)

- The return current runs in the plane directly under the trace
- Differential pairs: routed together at constant spacing, on one layer where possible
- Groups: match delays (per layer, not just lengths) to the interface's timing budget: DDR data and mask to their strobe within the byte lan
- DDR3/DDR4: fly-by topology for address, command, control and clock, with VTT termination at the far end; data point to point; byte lanes over a solid reference
- Crosstalk: long parallel runs at least 3 widths apart, centre to centre; keep aggressor-victim parallel lengths short; stripline for long bus
- Fibre weave: at 5-10 Gb/s and up, one line of a pair over glass and the other over resin skews the pair
- A push-pull output cannot share a bus
- Before parts share a serial bus, find out how each one latches

**[Fast vias, stubs and branches](fast-digital.md#fast-vias-stubs-and-branches)** (14 rules, newest 2026-12-31)

- Vias at multi-Gb/s: an unused via stub is a quarter-wave resonator at c / (4·L·√εr): about 26 GHz for a 1.4 mm stub in FR4, harmless below 10 Gb/s on
- as built: 0.26 nH / 0.29 pF
- 0.6 mm antipads: 0.17 / 0.19
- 0.8 mm antipads: 0.07 / 0.12
- F to B: 0.36 nH / 0.10 pF
- The unused stub costs more than the barrel
- Where a via must change to an inner layer, antipad every plane layer past its joined span
- Each fast via needs its own ground via
- A branch on the via node costs more than any antipad recovers
- Two specs: at most -20 dB to 6 GHz, and -15 dB to 12 GHz
- Every pad hung off a fast line forms a branch, so model the branch tree at the line rate
- A through via that leaves on an inner layer leaves a stub below it
- Put the resistor of an option at the chip that drives it
- Every fast signal via needs a ground via within about 1 mm,

**[Differential pair skew and twist](fast-digital.md#differential-pair-skew-and-twist)** (4 rules, newest 2026-12-30)

- A coupled pair can't untwist without a crossover
- Walk each pair's pads, station by station, and record which side P is on
- Check that each pair's two DC blocks sit side by side
- Match differential pairs in delay, not length, and keep both legs on one layer class

**[Clocks, switching noise and EMC](fast-digital.md#clocks-switching-noise-and-emc)** (3 rules, newest 2026-12-29)

- Clocks: inner layers between planes, away from board edges and connectors, series-terminated at the source, one load per output (or a fan-
- Simultaneous switching: spread a wide bus over banks with enough ground pins, and terminate it
- EMC: every cable is an antenna

**[FPGA outputs and banks](fast-digital.md#fpga-outputs-and-banks)** (7 rules, newest 2026-12-24)

- The attributes of an FPGA's hard blocks are part of the schematic: list each against the circuit at its pins
- An output's "standard" does not tell you what kind of source it is
- Put each latency path in one FPGA bank, and time the crossing where it cannot be
- An LVDS output was no slower than a single-ended one
- Several identical sources that are always on make equally spaced levels, whatever their source resistance
- On an ECP5 the clamps to the bank's supply are always there on the left and right banks, and off by default on the top and bottom ones and bank 8
- A line simulation that marks lines without failing the build is read once

**[Straps and safe idle states](fast-digital.md#straps-and-safe-idle-states)** (8 rules, newest 2026-12-30)

- Straps against an FPGA that is still configuring
- A control whose idle must be safe rests where an absent host leaves it
- A dual-supply translator's control pins belong to one side
- A line that must rest off needs its pull-down on both sides of a translator
- A logic chain between an unconfigured FPGA and a jack needs its own off state
- A strap resistor's limit is in the configuration guide, not in the pin's logic levels
- A line that two boards pull low must never pass a push-pull level shifter
- Let the cable choose the voltage of a level shifter

**[SD and eMMC storage](fast-digital.md#sd-and-emmc-storage)** (2 rules, newest 2026-11-25)

- SD speed classes are guaranteed per bus mode
- A removable card plus a soldered eMMC behind one controller and a pin mux
<!-- index:end -->
