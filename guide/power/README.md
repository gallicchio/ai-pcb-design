# Power, current and heat

Read on every board, since every board has rails; closely when it carries amperes, heat, a battery, a heater or coils.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Put the fuse ahead of everything a student can reach](inputs-and-mains.md#input-protection-and-mains)
- [Mains stays off the board](inputs-and-mains.md#input-protection-and-mains)
- [Budget a rail in the board's worst state, not its working one](power.md#rail-current-budgets)
- [Set a fault-case limit for current-limited paths: at most a 40 C rise at the limiter's maximum current,](power.md#decoupling-and-rail-impedance)
- [Every line that turns power on needs a resistor that holds it off with its driver blank](fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- [List what a heater's over-temperature cut-off actually stops, failure by failure](fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- [A DAC's internal reference at a gain of two needs a supply of twice the reference](power.md#rail-current-budgets)
- [An I2C expander with two supplies has an order](power.md#rail-current-budgets)
- [Gate a part's supply and you must also gate whatever drives its inputs](inputs-and-mains.md#input-protection-and-mains)
- [A net that carries a rail's current is a power net, whatever it's called](power.md#current-in-copper-vias-and-connectors)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- A heated zone's cover has to seal: [mechanical/housings-and-printed-parts.md](../mechanical/housings-and-printed-parts.md#housings-and-collision-checks)
- 2 oz outer copper: [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#jlcpcb-capabilities-and-limits)
- PCB coils as net-tie footprints: [kicad/footprints-and-3d-models.md](../kicad/footprints-and-3d-models.md#footprints-net-ties-and-3d-models)
- Linear regulators: dissipation is (Vin max - Vout) x I max, at the highest ambient inside the enclosure: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#resistors-inductors-and-semiconductors)
- Take a thermal model's copper from the routed board, not from fixed tables: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#thermal-models)
- A switcher's small input capacitor gets its own gate, against VIN and GND both: [placement/placement.md](../placement/placement.md#passives-at-their-pins)
- A current path the model does not carry is a path no gate checks: [verification/writing-checks.md](../verification/writing-checks.md#checks-that-can-fail)
- Compute the heat path under a power transistor before choosing the stack-up: [rf/amplifiers-and-filters.md](../rf/amplifiers-and-filters.md#amplifiers-output-match-stability-and-heat)
- A temperature sensor beside a hot part does not have its temperature: solve the heat of the laid-out board before fixing a trip: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#thermal-models)
- A device whose sending you cannot measure is limited by its enable line, and a part's alarm as delivered protects nothing: [firmware/stored-state-and-limits.md](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)
- A protection that waits for a sensor's next regular reading is as slow as that sensor: [firmware/stored-state-and-limits.md](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)
- A soft heat pad is a spring: work out its force, and give the board a rest under the part: [mechanical/housings-and-printed-parts.md](../mechanical/housings-and-printed-parts.md#housings-and-collision-checks)
- Look at every part on the heat path, not only the hottest, and publish the point where a limit and the warming meet: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#thermal-models)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [coils-and-magnets.md](coils-and-magnets.md) | PCB coils and magnets | 19 | 13 KB (~3k tokens) | 2026-12-24 |
| [converters.md](converters.md) | Converters, regulators and current sensing | 27 | 15 KB (~4k tokens) | 2026-12-30 |
| [fuses-and-limits.md](fuses-and-limits.md) | Fuses, limits and what acts first | 32 | 33 KB (~8k tokens) | 2026-12-31 |
| [inputs-and-mains.md](inputs-and-mains.md) | Supply inputs, joined supplies and mains | 33 | 26 KB (~6k tokens) | 2027-01-01 |
| [power.md](power.md) | Power, current and heat | 48 | 31 KB (~8k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [PCB coils and magnets](coils-and-magnets.md)

**[PCB coils](coils-and-magnets.md#pcb-coils)** (1 rule, newest 2026-12-23)

- PCB coils: Inductance of a planar spiral, from the current-sheet formula of Mohan et al

**[Power through the air to small tuned boards](coils-and-magnets.md#power-through-the-air-to-small-tuned-boards)** (5 rules, newest 2026-12-24)

- Feed a series-resonant transmitter from a low rail, not through a resistor
- Few turns keep the tank's voltage off a child's fingers
- In the US, stay under 490 kHz
- Give the transmitter and the token the same capacitor, from the same reel
- A clamp on a token is a heater on bare FR-4: check its surface, not its rating

**[What a PCB coil's field can move](coils-and-magnets.md#what-a-pcb-coils-field-can-move)** (13 rules, newest 2026-12-24)

- For a given outline and copper, the power a coil needs for a given field does not depend on its track pitch
- An air-core PCB coil moves a magnet easily and plain steel hardly at all
- Limit the average power of each pixel of a coil array, not only of the array
- An 8 x 8 array of four-layer spirals routes with no spare layer
- A spare disc magnet and a ruler are a calibrated field source
- Two crossed pairs of D-shaped spirals make a turning field on an ordinary four-layer board
- Time the field from a Hall sensor under the magnet; do not just turn it
- Put the Earth's field into the simulation of a loose magnet
- One three-axis Hall sensor cannot say which side a magnet is on
- Choose a small bridge's PWM frequency from its blanking and dead times
- Make up for a bridge's dead time at both ends of a pulse
- A chopper's current limit is not a heat limit; a small resettable fuse in the motor's own supply is
- A magnet free to roll must be simulated from every roll

### [Converters, regulators and current sensing](converters.md)

**[Converters, bridges and current sensing](converters.md#converters-bridges-and-current-sensing)** (16 rules, newest 2026-12-30)

- Inductive loads (coils, motors, solenoids, relays) keep their current when switched off
- Switching converters: the datasheet's layout is the layout
- Current sensing: a Kelvin (four-terminal) connection to the shunt, the two sense lines routed as a pair, an RC filter at the amplifier or ADC
- Gate drive: a small gate loop (driver, gate, source, back), a gate resistor to set the edge and damp ringing, the bootstrap capacitor at the d
- Before drawing a converter, read the maker's evaluation board (circuit, parts list, layout) and its forum
- Read when a converter's "output discharge" works: often only while it is enabled
- Count the regulator's own shunt and the copper after its feedback point in the drop to a connector
- Add up every capacitor on a small regulator's output and compare the sum with its maximum
- A constant-on-time buck holds the valley of its feedback ripple, so its output lies above what the divider says
- Read a boost converter's input limit for the start, not only for the run
- If a bridge's supply never gives up on a short, make the short impossible in hardware: one drive pin, squared before it is split
- Take the voltage of a resonant tank from ground, not across its capacitor
- Leave the bootstrap capacitor out of the switching node's pour
- "Within 5 mm of the pin" is a rule about copper, so measure it along the copper
- An INA3221 stands 26 V on its inputs, so a raw supply jack reaches it through a divider
- Gate every regulator fed from 5 V with the FPGA's own 3.3 V

**[Power over Ethernet and bought converter modules](converters.md#power-over-ethernet-and-bought-converter-modules)** (5 rules, newest 2026-12-30)

- Budget a powered device from its own jack, with every loss, before promising anything downstream
- A power-device controller may need a bias supply that a bought converter does not provide
- A converter's largest load capacitance decides whether energy can be stored on its output
- The tolerances of a trimmed converter eat most of a window of +-4 %
- Two brands' converter modules can be the same part, and one sheet can hold what the other lacks

**[Regulators near a receiver](converters.md#regulators-near-a-receiver)** (6 rules, newest 2026-12-25)

- Where the signal's band is the switching converters' own band, lock them to the sampling clock and to the measurement's period
- Draw a synchronization input from the maker's figure, not its sentence, and compute the level at the pin with the clock running, stopped high and stopped low
- A buck converter's suffix letter can decide whether it belongs near a receiver
- Ask of every switching part what it does at light load
- Work out a converter's start and stop voltage over its enable pin's limits, not at the typical threshold
- A low-noise LDO has three figures to read before its headline one

### [Fuses, limits and what acts first](fuses-and-limits.md)

**[Limits beside limits](fuses-and-limits.md#limits-beside-limits)** (17 rules, newest 2026-12-31)

- An electronic fuse with a slow start is a linear regulator while it starts: check switch-on into the heaviest resistive load against its plot of time to thermal shutdown
- A current monitor that switches an outlet off must read for longer than a board's start lasts
- A converter's programmable current limit has an error in millivolts, not in percent: at a small setting it is the whole setting
- A limit in firmware beside a limit in a chip: compare the firmware's number with the chip's least, not its typical
- A series resistor "that burns instead of the track" is a heater: work out its watts at the full supply
- An over-voltage comparator lets go lower than it trips: hold the release against the highest NORMAL voltage, also after a trip while the switch was off
- Compute every threshold at the worst case of chip and resistors, at both of its ends, in one script
- Two supplies that hand over by an "I am good" signal: compute that signal at the lowest voltage at which its supply is on, with the receiving pin's leakage
- A limit that protects a part is computed for the worst part that is still good, at the highest supply and warm, and the figure says which part it is for
- Write a threshold's error budget as a list: every term, its largest value, its page
- An electronic fuse's power limit is too coarse to guard a cable's budget
- A trip level has to part two cases: hold it against both, by the detector's whole spread
- An electronic fuse's RTN pin is not ground
- Ask what a supply's "current limit" does: hold the current, or cut off
- When two limits stand in one path, compare their ranges with tolerances, in the conditions of the test: the wrong one may act first
- A monitor's full scale must lie beyond the limit that it watches
- Of several thermometers near a plate, none of them on it, the coolest is the closest upper bound,

**[Fail-safe enables and cut-offs](fuses-and-limits.md#fail-safe-enables-and-cut-offs)** (15 rules, newest 2026-12-31)

- Every line that turns power on needs a resistor that holds it off with its driver blank
- Ask of every protection what it reads when its own supply is gone: a dead one often says "all is well"
- List what a heater's over-temperature cut-off actually stops, failure by failure
- Count the switches between a fault and the harm: many sensors that act through one transistor are one protection when that transistor shorts
- If people rely on a switch for their safety, give it two paths that share no chip, or let it cut the supply
- Compute a protection in the very fault that it is there for, not in normal use
- After a stop, ask what still flows
- A protection may switch off more than what it protects from: ask of each of its steps what else ends with it
- Trace every path from a switched rail back to its own enable
- Pull-ups that hang on a power-good load it: work out its level with every branch pulled low
- A TVS diode's stand-off voltage is not what it lets through
- A surge diode ahead of an input that is protected against reverse polarity must conduct both ways
- A slow-start capacitor from drain to gate slows the switch-off as well
- A slow-start capacitor between a high-side switch's output and its gate turns the switch ON when the input jumps
- A latch whose set and clear are both active has both outputs high, and that can be used

### [Supply inputs, joined supplies and mains](inputs-and-mains.md)

**[Input protection and mains](inputs-and-mains.md#input-protection-and-mains)** (33 rules, newest 2027-01-01)

- A fuse (or PTC, or eFuse) on every input that can deliver more current than the board's copper and connectors survive
- Two supplies, two blocking elements
- Trace a two-supply ORing in BOTH directions, with each FET's gate written out
- Put the fuse ahead of everything a student can reach
- A PTC opens only above its trip current, and its own resistance is in the circuit
- Split rails with series reverse-supply diodes want a clamp from each rail to ground
- A series diode's resistance at a few milliamps couples load current into anything referenced to that rail
- Hot-plugging a supply on a cable rings
- A regulator with a large output capacitor needs a way out when its input is shorted
- Protect the input: reverse polarity: a P-MOSFET with its gate pulled to ground through a resistor and clamped by a zener, or an ideal-diode controlle
- An input switch that slows the inrush works its MOSFET in the linear region: check the switch-on current against the safe-operating-area diagram's DC line, at the high...
- Mains stays off the board
- An isolation gap is measured in the finished box, not on the bare board
- A shielded cable can join two earths that the board keeps apart: decide what happens to its shield, and write that beside the plug
- "Surge protected" needs a place: a diode chosen from a data sheet's indoor example is not enough for a cable that hangs outdoors
- Budget the bench input from the supply's terminals to the rail, at full load
- An eFuse with an output clamp is "not recommended" for joining two supplies
- Joining two supplies: use the eFuse maker's own figure, then read the footnotes around it
- A supply selector is fast or slow by how one pin is tied: look up the mode that your wiring selects, then compute the dip
- A protective clamp sets the highest input, not just the output
- Set a current limiter for faults, and measure the current for everything else
- Gate a part's supply and you must also gate whatever drives its inputs
- An interlock on a depletion-mode stage must wait for the gate, not only for the negative rail
- And at switch-off the gate's supplies must outlive the drain
- To lower a running supply's limit, tell the converter first and the monitor's trip after the current has come down
- On an RP2350A the four ADC pins (GPIO26 to 29) are not fault tolerant; the others are, for 5 V only while the chip has its 3.3 V
- Buffer a cable to a separately powered board with a hot-swap I2C buffer
- When two supplies are OR'ed and the stronger one can vanish, cap the load at what the weaker one can carry while both are attached
- Drop a supply for LEDs with a silicon diode, not a Schottky, when the drop is there to protect them
- A second source on a buck's output can stop the buck from starting
- A USB device with its own supply must know whether the host's port is on
- Work out what a P-FET on the USB path does at plug-in
- A supply pin that draws milliamps should take the battery as it is; do not name it by a voltage the other board must make

### [Power, current and heat](power.md)

**[Current in copper, vias and connectors](power.md#current-in-copper-vias-and-connectors)** (14 rules, newest 2026-12-31)

- Power: Distribute it in pours or wide traces
- A chip that makes its own core supply has a switching converter inside: lay it out by the chip's data sheet, and check it with a script
- Hold every net of the width table against the finished board, switch nodes and eFuse inputs too
- DC resistance of high-current paths
- Width for current (IPC-2221): I = k · ΔT^0.44 · A^0.725, with A in mil², ΔT in °C, k = 0.048 for outer layers and 0.024 for inner
- 2 oz copper changes the rules
- Drop and heat: a square of copper is 0.98 mΩ at 0.5 oz, 0.49 mΩ at 1 oz and 0.25 mΩ at 2 oz, rising 0.39 % per °C
- Vias carry about 1 A each
- Connectors: check the rating of the exact part
- Copper weight: order 2 oz outer copper when a coil or power path needs the conductance
- A net that carries a rail's current is a power net, whatever it's called
- Size a rail's trunk by the rail's total current,
- Check the short nets between two parts, not only the rails
- Solve the supply drops on the planned board, before the router

**[Rail current budgets](power.md#rail-current-budgets)** (11 rules, newest 2026-12-31)

- Budget a rail in the board's worst state, not its working one
- A part's maximum supply against the rail's tolerance, not its nominal
- "V1/V2 only after VDD" is a sequencing rule
- Let the model compute the power tree, and expect the first total to be news
- A DAC's internal reference at a gain of two needs a supply of twice the reference
- An I2C expander with two supplies has an order
- An ESD array's supply pin on a rail lets a live board feed a dead one
- An MMIC's supply minimum can sit above a "5 V" LDO
- Set a power-good threshold at the tolerance corners, not at the nominal
- A rail with a window at a connector is set above its nominal, and the step is simulated before the inductor is chosen
- An output that is fed through a coil is a supply pin: check its voltage at the pin

**[Decoupling and rail impedance](power.md#decoupling-and-rail-impedance)** (10 rules, newest 2026-12-31)

- Power integrity: keep the supply's impedance below Z_target = ΔV allowed / ΔI step from DC up to the edge rate: the regulator at low frequency, bul
- Set a fault-case limit for current-limited paths: at most a 40 C rise at the limiter's maximum current,
- Narrow escapes inside a BGA's ball field dominate an analog rail's drop
- Check a PTC's hold current derated to its real temperature against the peak draw, warm-up included
- Check each load's pin voltage at the regulator's tolerance corners against its datasheet range,
- Late power fixes must not disturb other nets' copper
- Put at least two vias at every layer change on a trunk
- Check each rail's continuity on the planned board
- Solve every copper path on two grids, the finer at most 0.7 of the smallest gap on the board, and fail when they disagree
- A copper solver needs to be told which pins take the current

**[Linear drivers, loops and heaters](power.md#linear-drivers-loops-and-heaters)** (5 rules, newest 2026-11-26)

- A linear driver into a stalled motor dissipates most at half the rail, below any fuse
- Check the heatsink on the board as built, in the build
- A linear current loop's pass transistor dissipates most at half current, I = V/(2R), not at full scale
- Check a linear current loop's full scale at the supply's low corner, through the whole chain, with every channel on
- Set a heated zone's operating rule (set point against the air) from the supply's low corner, not its nominal

**[Heated zones and board temperature](power.md#heated-zones-and-board-temperature)** (8 rules, newest 2026-12-26)

- Ask the thermal model for the heater count after any change to the zone's area
- Work out the board's mean temperature as soon as the power budget exists
- Model the cover's heat transfer per case, not as one number
- Identify parts by function, never by position
- List every heat source,
- The hot day is bounded by the zone's own heat
- Don't switch heat sources inside a regulated zone
- Before moving a timing part out of a zone, find which clock path it sits in
<!-- index:end -->
