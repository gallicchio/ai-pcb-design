# Interface standards

Read when the board plugs into something a standard defines: FMC, SYZYGY, Pmod, a flight controller's GPS port.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- ["Pmod pin k is pad 2k-1" is true of KiCad's numbering only](interface-standards.md#pmod)
- [A blank identity EEPROM is the state every new module arrives in](interface-standards.md#fmc-modules-and-their-carriers)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Every connector that follows a standard, against the standard's drawing, from the placed pads: [verification/gates.md](../verification/gates.md#checks-no-board-ships-without)
- Loads declared outside the PCB follow the budget too: [build-system/generators-and-build.md](../build-system/generators-and-build.md#one-source-of-truth-per-fact)
- Name UART lines by whose they are: [silkscreen/silkscreen.md](../silkscreen/silkscreen.md#header-pin-labels)
- Dual-row headers, and right-angle ones above all, are worked out from geometry, never from pad numbers: [mechanical/mechanical.md](../mechanical/mechanical.md#dual-row-and-right-angle-headers)
- Choose the Pmod pins so the lines nest; do not route around a fixed pin order: [routing/stackup-pours-and-fanout.md](../routing/stackup-pours-and-fanout.md#pours-and-plane-nets)
- An I2C expander with two supplies has an order: [power/power.md](../power/power.md#rail-current-budgets)
- Take a mezzanine connector's orientation on the back from a board a fab has built: [mechanical/mechanical.md](../mechanical/mechanical.md#connector-drawings-and-footprints)
- RF over a twisted pair: [rf/antennas-and-regulation.md](../rf/antennas-and-regulation.md#antennas-harmonics-and-regulation)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [interface-standards.md](interface-standards.md) | Interface standards and mezzanines | 18 | 9 KB (~2k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Interface standards and mezzanines](interface-standards.md)

**[Pmod](interface-standards.md#pmod)** (2 rules, newest 2026-12-30)

- Take a Pmod connector's pins from where the pads are, in the frame of the specification's figure, never from pad numbers
- A passive board can take a little power from the Pmod

**[SYZYGY](interface-standards.md#syzygy)** (1 rule, newest 2026-11-22)

- When a carrier leaves room, the pod's shape is a design variable

**[FMC modules and their carriers](interface-standards.md#fmc-modules-and-their-carriers)** (13 rules, newest 2026-11-25)

- Ask first which carriers and instruments are on the shelf
- Read every target carrier's pin map before assigning one pin
- Two sources for a pin map, compared by a script that fails the build
- A clock goes only on a pair that is clock-capable on every carrier
- The I/O voltage is the carrier's, and it differs
- A blank identity EEPROM is the state every new module arrives in
- A signal's direction can differ between revisions of a standard
- A carrier's pin map belongs to a board revision
- A third source is a witness, not an oracle
- The carrier's real mechanics, measured
- A gate fails on what a carrier enforces and warns on what it does not
- A standard's power limits are a budget to close before the schematic
- When a second site lacks pins, put there what a second module can do without, and say what it loses

**[Debug and telemetry connectors](interface-standards.md#debug-and-telemetry-connectors)** (1 rule, newest 2026-12-22)

- A board for other people carries published connectors, not a custom debug port

**[Pixhawk and CubePilot GPS ports](interface-standards.md#pixhawk-and-cubepilot-gps-ports)** (1 rule)

- A vendor's interface table can be wrong; its schematic and the firmware decide
<!-- index:end -->
