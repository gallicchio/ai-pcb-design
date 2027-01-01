# RF

Read when any signal on the board is above about 100 MHz, or a millimetre of copper matters.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Ground, not a supply plane, under every RF chain](lines-launches-and-layout.md#ground-supplies-and-isolation)
- [The stock SMA footprint is wrong for a launch above a GHz, and it has bitten twice](launches-and-taps.md#rf-connector-launches)
- [Above about 3 GHz, an RF jack at the board's edge is an end launch, not a through-hole SMA](launches-and-taps.md#rf-connector-launches)
- [A part in a matching network sits on the pin's own pad, or on the line at the pin, never on a branch](lines-launches-and-layout.md#laying-out-the-rf-chain)
- [A 6 mm stitching grid lets plane pairs ring at 11 GHz](lines-launches-and-layout.md#ground-supplies-and-isolation)
- [Never leave an RF filter's shunt arms to the autorouter](amplifiers-and-filters.md#lumped-filter-design-and-layout)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Two jacks side by side couple whatever is routed (-47 dB at 6 GHz at 14 mm), and a cascade of windows with one jack each does not show it; find the way it goes with barriers in the model: [simulation/cascades-and-part-files.md](../simulation/cascades-and-part-files.md#whole-chain-s-parameter-cascade)
- An LCSC category or title is not a drawing: read the drawing and the frequency rating before choosing an RF connector: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#connectors-and-parts-worth-knowing)
- A control whose idle must be safe rests where an absent host leaves it: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#straps-and-safe-idle-states)
- And every RF net's length against the shortest path through its pads: [routing/cleanup-and-checks.md](../routing/cleanup-and-checks.md#net-length-and-detour-checks)
- On a latency board, the fast path is placed and routed first, and measured pin to pin: [routing/cleanup-and-checks.md](../routing/cleanup-and-checks.md#net-length-and-detour-checks)
- Give a sensitive receive input a keep-out that the router obeys: [routing/planned-copper.md](../routing/planned-copper.md#keep-apart-halos-for-sensitive-nets)
- An end-launch connector clamps the board's edge, so its slot is a board-thickness requirement: [mechanical/mechanical.md](../mechanical/mechanical.md#connector-drawings-and-footprints)
- Measure the mask dam between an RF pad and a ground land on the plotted gerbers: [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#jlcpcb-capabilities-and-limits)
- A bring-up plan is a table from the dead-on-arrival list to the stage that retires each risk: [bringup/bring-up-plans.md](../bringup/bring-up-plans.md#bring-up-plans-and-documents)
- Every RF path simulated as laid out: [verification/gates.md](../verification/gates.md#the-numbered-gates-1-to-33)
- A comparator has a floor; put it in the budget: [analog/accurate-analog.md](../analog/accurate-analog.md#comparators-level-shifting-and-dividers)
- A no-fill rule area empties every zone under it, the protected net's own included: [kicad/kicad.md](../kicad/kicad.md#zone-fills-and-rule-areas)
- Do it for every path that carries a frequency where a millimetre matters: [simulation/circuit-and-system.md](../simulation/circuit-and-system.md#simulate-the-circuit-the-copper-makes)
- The as-laid simulation's own lessons: [simulation/circuit-and-system.md](../simulation/circuit-and-system.md#simulate-the-circuit-the-copper-makes)
- The 50 Ω copper is laid first and never moved, so check it before the routing finishes: [simulation/cascades-and-part-files.md](../simulation/cascades-and-part-files.md#whole-chain-s-parameter-cascade)
- A termination node carries the signal; route it as part of the RF chain: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#edge-rates-lines-and-impedance)
- Every check rev A had asked whether things were connected and correctly sized; none asked what they did together: [verification/writing-checks.md](../verification/writing-checks.md#checks-that-can-fail)
- A buck converter's suffix letter can decide whether it belongs near a receiver: [power/converters.md](../power/converters.md#regulators-near-a-receiver)
- JLCPCB's 8-layer stack-ups can be read: search before calling something unavailable: [routing/stackup-pours-and-fanout.md](../routing/stackup-pours-and-fanout.md#stack-up-ground-and-layout-basics)
- The as-laid chain's shortfall, localised by sections: [simulation/cascades-and-part-files.md](../simulation/cascades-and-part-files.md#whole-chain-s-parameter-cascade)
- A simulation fed a measurement by hand goes stale at the next route: [simulation/circuit-and-system.md](../simulation/circuit-and-system.md#simulate-the-circuit-the-copper-makes)
- Before choosing how far a radio hops, ask how many calibrations the chip stores and when it may calibrate: [firmware/radio-chips-and-protocols.md](../firmware/radio-chips-and-protocols.md#reading-a-radio-chips-data-sheet)
- Hopping inside a packet makes long packets weaker, and the other rules for protocols of hopping radios: [firmware/radio-chips-and-protocols.md](../firmware/radio-chips-and-protocols.md#protocols-for-hopping-radios)
- Compare the drawn circuit with the circuit that was simulated: [schematic/checks-and-resting-levels.md](../schematic/checks-and-resting-levels.md#pin-checks-and-netlist-walks)
- A trip level on reflected power has to part a poor antenna from an open jack, by the detector's whole spread: [power/fuses-and-limits.md](../power/fuses-and-limits.md#limits-beside-limits)
- Let every circuit solution say where its watts go, element by element: [simulation/cascades-and-part-files.md](../simulation/cascades-and-part-files.md#whole-chain-s-parameter-cascade)
- Ask how the maker defines his efficiency, and where he measured it: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#thermal-models)
- A limit on heat is one sum over one sliding window, built on the longest packet that the format allows: [firmware/stored-state-and-limits.md](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)
- When a figure stands above an absolute maximum, decide: [reviews/design-reviews.md](../reviews/design-reviews.md#acting-on-review-findings)
- Beside a limit, say what it limits and what enforces it: [firmware/stored-state-and-limits.md](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)
- What a part may do and what it gets are two numbers: publish the second: [firmware/stored-state-and-limits.md](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program)
- A limit that protects a part is computed for the worst part that is still good, and the figure says which part it is for: [power/fuses-and-limits.md](../power/fuses-and-limits.md#limits-beside-limits)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [amplifiers-and-filters.md](amplifiers-and-filters.md) | Power amplifiers and lumped filters | 36 | 23 KB (~6k tokens) | 2026-12-31 |
| [antennas-and-regulation.md](antennas-and-regulation.md) | Antennas, harmonics and regulation | 32 | 23 KB (~6k tokens) | 2026-12-30 |
| [latency-links.md](latency-links.md) | Low-latency links, detectors and time transfer | 28 | 15 KB (~4k tokens) | 2026-12-29 |
| [launches-and-taps.md](launches-and-taps.md) | RF connector launches, and pads and taps on a line | 26 | 19 KB (~5k tokens) | 2026-12-30 |
| [lines-launches-and-layout.md](lines-launches-and-layout.md) | RF lines, ground and layout | 49 | 32 KB (~8k tokens) | 2026-12-30 |
| [parts-filters-and-links.md](parts-filters-and-links.md) | RF parts, filters and synthesizers | 50 | 28 KB (~7k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Power amplifiers and lumped filters](amplifiers-and-filters.md)

**[Amplifiers: output match, stability and heat](amplifiers-and-filters.md#amplifiers-output-match-stability-and-heat)** (12 rules, newest 2026-12-31)

- Design the output match and the filters behind it together, for the least heat at the power that is used,
- The choke that feeds a drain is a part of the match: put its value into the search
- A maker's load-pull figures may be simulated: compare them with its measured boards, and derate
- Bound an optimiser to the load contours that were measured, and count the points outside
- Judge stability at the transistor, with its networks attached, and from 10 MHz
- A zener diode that guards a gate goes behind the RF resistor, not at the gate
- Compute the heat path under a power transistor before choosing the stack-up
- Without a signal an amplifier can get hotter than with one
- A chip load's 20 W is a promise about its lower face, not about the board
- Ask of every amplifier what it does into the antenna's worst mismatch at any phase, and whether its sheet says
- An output that levels off does not mean that the stress does: plot both against the drive
- Say of each limit whether it binds the average or the peak

**[Lumped filter design and layout](amplifiers-and-filters.md#lumped-filter-design-and-layout)** (24 rules, newest 2026-12-31)

- A switch behind an antenna has three power limits: with both supplies, with one, with none; and the sheet gives them at 2 GHz
- A switch that must have no direct voltage on its contacts needs a coil to ground, not a resistor, when a supply step can come through the coupling capacitor
- Ask what a switch bears while it turns: its sheet may give a figure only for standing still
- Make a multi-throw switch pair's geometry do the decoding
- A filter switched between bands has to be refitted with the switch in it
- A narrow stop band inside a wide pass band needs a tapped resonator
- Real coils and capacitors stop filtering above their resonance: look at the fifth harmonic, not only the second
- Parts within +-5 % act like a band shifted by +-5 %: leave that much at both edges
- Choose coils that two makers build to one outline, and use two side by side where the network needs a value that only one makes
- A ladder of resonators hanging off a row needs its sides tracked
- Never leave an RF filter's shunt arms to the autorouter
- Extract the layout and refit before ordering
- When a search ends at the coarse steps of the parts list, lengthen the list before changing the board
- End a search with the question "is this the best that this structure can do?"
- Put every use of a shared filter into its goal
- Before believing a filter bank, leave all its parts out and solve what still gets across
- A row's arms set the rows' spacing
- An RF switch's control pins can face into its own bank
- A standard on a switch throw is seen only from that switch's common pin: draw which way each calibration standard faces
- Every throw of a switch that follows a power amplifier ends in a part that can take the amplifier's power, or the logic refuses that state
- Above 2 GHz a resistor to ground is not a load: build a dummy load as a ladder of small ones, and solve it on its own copper
- A filter's data sheet holds on the maker's test board: give its lands the same capacitance to ground, not more and not the least
- A power written as an attenuator setting is one typical board's: sum the chain at each stage's minimum and maximum before a limit is a number in the firmware
- A 6.35 mm ceramic notch in a filter row needs the arms on one side

### [Antennas, harmonics and regulation](antennas-and-regulation.md)

**[Antennas, harmonics and regulation](antennas-and-regulation.md#antennas-harmonics-and-regulation)** (32 rules, newest 2026-12-30)

- Antennas: A chip or PCB antenna sits at a board edge or corner, with every layer cleared to the vendor's keep-out, and the ground plane size
- A GNSS receiver on the same aircraft or in the same box: hold every clock's multiples against L1 (1575.42 MHz, GLONASS 1598 to 1606) before choosing it
- Harmonics: keep the vendor's low-pass at the PA output, and look at the harmonics with a spectrum analyser
- Regulatory (US): a certified module keeps its FCC ID only with its own or its listed antennas
- For a transmitter that is not a certified module, find the rule that authorizes the transmission before choosing the band, and read the rule's own text
- Buy the dish: Below 24 GHz a bought reflector beats a home-designed patch array on gain, bandwidth, effort and risk
- Solve an antenna with the plate, screws and cables that will hold it
- Solve a dipole with its cable run the way it will really run: a balun stops the current that comes through the jack, not the current that the cable picks up from the air
- Keep everything but air 1.5 mm off an antenna's feed lines: plastic is part of a line it touches
- Leave the solder mask off a patch that sits on a thin board over air, or put it into the model
- Before trusting an antenna's simulated frequency, solve it on three meshes, and solve a built and measured antenna of the same kind the same way
- An antenna's outline is a loop
- RF over a twisted pair
- Two slots that feed one patch in two polarizations do not fit under it side by side: check that before solving
- Two dual-polarized panels that must not hear each other go corner to corner, or side by side with a metal sheet between; never back to back
- Put flat dipole arrays that must not hear each other end to end along their dipoles, not side by side
- Make a patch antenna's air gap out of a short spacer and shims
- Give a patch antenna's feed a path to ground at DC, and print on the board that it is there
- Choose an array's size from the feed as well as from the beam
- Ask how far the platform leans before choosing an antenna's gain: more elements put a null inside the lean
- A wire-outline model gets a flat plate antenna's match right and misses how its gain varies round the plate: quote least, mean and most over azimuth, never one number
- For an antenna worn on the body, solve it beside a block of tissue, and move the antenna as well as the block
- Look up two makers' largest board before choosing a printed antenna's size, and bend the longest element back at its tips if it is a little too wide
- Never tune a printed antenna on VSWR alone: print efficiency or gain beside it
- Tune a matching network for the power delivered, not for VSWR, and check the circuit once against a full field solve
- Before trying other matching parts on a solved impedance, make the circuit reproduce the solve that has the real parts
- A fast stand-in for the field solver has to carry the material's loss before it can rank designs
- Look at the centre of the reflection curve before its peaks
- When a wideband antenna has narrow spikes, split its far field by symmetry before tuning anything
- Two crossed linear antennas with one radio on each port are not polarization diversity
- Behind a 90 degree hybrid, what two antennas reflect goes to the other port, and what they couple into each other goes back to the sender
- Ask in the first hour which way the partners' antennas stand, and write the plain arrangement down before a clever one

### [Low-latency links, detectors and time transfer](latency-links.md)

**[Latency links and decision thresholds](latency-links.md#latency-links-and-decision-thresholds)** (28 rules, newest 2026-12-29)

- Before choosing a faster host, add up every term of the latency chain for each host, the FPGA's sampling included
- The decision SNR of a zero-IF arm is P / (kTF B), B its baseband noise bandwidth
- A link that idles counts false events per hour, not errors per decision
- For latency, a decision boundary should pass through the idle point, not the origin
- No receiver decides sooner than t ≥ z²·N0 / P
- In a latency link, selectivity costs delay at both ends: about order/(2π·f_c) each
- Budget the whole chain before buying radio nanoseconds
- A coherent receiver's "RSSI" from an averaging ADC works only when locked
- A transceiver (SERDES) buys throughput and timing resolution, not latency
- In free-space optics, pointing is a latency knob, and the terminal's length is latency
- A link's rise time is the transmitter's and the receiver's together
- A decision that is not referenced to the signal's own mean turns amplitude into time, in software as well as in hardware
- A cable's dielectric is a latency choice
- A symbol with several levels cannot be decided on its first threshold crossing
- The idle must sit on one of the levels of each axis
- Drive a multi-level transmitter with equal-weight lines
- The direction with many levels needs the bandwidth; a direction with two or three messages does not
- Change a link's band at the antenna, not in the radio
- For a decision on a multi-level signal, a comparator's dispersion matters more than its delay
- A latency board's copper has a floor: twice the distance from the antenna jacks to the FPGA's connector
- The bought board's own traces belong in the latency sum, as a number and not as a guess
- A sine reference squared by a fast comparator adds jitter that the synthesizer multiplies
- Two-way time transfer cancels only what is reciprocal
- A path shared by the transmitter and the local oscillator does not cancel in two-way time transfer
- Slots taken in turn and simply subtracted are wrong by v x spacing / 2c
- A limiting receiver needs a separate signal that says "there is a pulse"
- Let a pulse detector's threshold follow the pulse's own peak
- A log detector's output may fall only as fast as its load pulls it

### [RF connector launches, and pads and taps on a line](launches-and-taps.md)

**[RF connector launches](launches-and-taps.md#rf-connector-launches)** (15 rules, newest 2026-12-30)

- Every jack gets launch voids in every plane under its pads, receive inputs included
- Judge a jack in the band its signal uses
- Match the jack with copper before adding a part
- The stock SMA footprint is wrong for a launch above a GHz, and it has bitten twice
- Check the RF launches in the plotted gerbers, not in the board's settings
- A new stack or a new connector means the launch study is run again, not copied
- A vertical SMA on the same face as its line has its grounded base on the line: solder the pin on the far face and come back through a via
- Above about 3 GHz, an RF jack at the board's edge is an end launch, not a through-hole SMA
- An end launch's land is the maker's; the launch under it is yours to solve
- Calibration standards on a board: the SHORT gets no launch void
- A floating jack needs its legs on their own net and a void on every layer
- An end launch's taper lies beyond the voids, over the first plane, and is a capacitance: make it short
- Leave a strip of the first inner ground across an end launch's void, right at the board's edge
- Orient a receive chain so its input sits nearest the jack
- Count the vendor's stabilization network in the noise budget

**[Pads and taps on a line](launches-and-taps.md#pads-and-taps-on-a-line)** (11 rules, newest 2026-12-30)

- A test-point MMCX hangs on a resistive pick-off whose pad sits on the line
- On a thin top dielectric, relieve the plane under every passive pad on a 50 Ω line
- The parts behind a jack need the relief too, the ESD diode's pad included, and In2 can be the floor
- Never lay a matching part's hot pad over ground copper, and solve the match with its real copper
- Keep the ground pour out of the gap between the two lands of every part that carries much power at radio frequency
- Lay the joint between a tap and its RF line as fixed copper, and fail the build on thin track on an RF net
- Judge each element in the band its signal uses
- A tap's pad on its line beats any branch
- A resistive pick-off costs more than it looks
- A tap's pad goes directly on its line,
- A tap line ending at a reflective switch is an open stub when not selected

### [RF lines, ground and layout](lines-launches-and-layout.md)

**[Reference layouts and RF lines](lines-launches-and-layout.md#reference-layouts-and-rf-lines)** (13 rules, newest 2026-12-30)

- Copy the radio vendor's reference layout exactly
- Lines: grounded coplanar waveguide (CPWG) on L1 over a solid L2, a fence of ground vias on both sides at no more than λ/10 in the dielect
- The 0.29 mm / 0.25 mm CPWG is 52.9 ohm as built,
- Pad capacitance to the plane
- Open stubs lose about 0.2 dB more at the band top than a lossless circuit model says
- A tile's RF rules belong in the generator, not in each tile
- A 50 ohm line may leave its tile, but its ground must go with it
- Narrow a fine-pitch RF part's pads rather than the RF class
- Field-solve the line formulas before trusting them,
- When a shared line formula is corrected, check every script that imports it
- Draw the quarter wave that leaves a microstrip T longer than a quarter wave: electrically it begins outside the crossing line's middle
- Sanity-check line-loss figures: FR4 50 ohm microstrip near 1.5 GHz is about 0.08-0.1 dB/cm; an inner-layer stripline is about 0.12 dB/cm; a via is about 0.02 dB
- Run a wide 50 ohm line that carries power over the third layer of a four-layer board, the second cut away

**[Ground, supplies and isolation](lines-launches-and-layout.md#ground-supplies-and-isolation)** (18 rules, newest 2026-12-30)

- Give low-level RF lines a clearance class of their own
- Ground, not a supply plane, under every RF chain
- Ground: many vias in an RF chip's exposed pad and along every RF line; no floating copper (Rosenberg: islands resonate); no slots; shield-
- Isolation: the PA away from the LNA and the crystal; RF supplies through LC or ferrite-plus-capacitor filters (read the bead's impedance at i
- RF grounds join the pour solidly: no thermal reliefs on the top or the inner layers
- A 6 mm stitching grid lets plane pairs ring at 11 GHz
- Printed stubs at 1.19 mm pitch couple through the pour fingers between them
- Printed stubs behind a switch need compensation
- A section of series parts at tight pitch gets no via fence from a per-segment fencer
- Two-piece shields keep "no hand soldering"
- Cross a shield's wall on an inner layer, not through a gap
- Choose a can by its first resonance, before the placement
- A can that rings outside your band can still make an oscillator: ask what gain the amplifier under it has at the ring
- Count a fence side by side: the ground on each side of a line needs vias of its own, and a via across the line is none
- Fence only the microwave lines
- In a bus of switched RF lines, order the tracks by which two can be on at once, and count their vias too
- Ground vias between two parallel lines are worth 7 dB, not a total cure
- No supply plane runs from one RF launch to the next: make that layer ground along the edge

**[Laying out the RF chain](lines-launches-and-layout.md#laying-out-the-rf-chain)** (18 rules, newest 2026-12-30)

- Put the long run on the baseband side, not the RF side
- A 50 Ω line needs a neck into a 0.5 mm pitch pin
- Two chips with pins numbered the same way round, side by side on one face, meet pin for opposite pin
- The ADL5380 and ADL5375 have their RF and LO pins on opposite sides
- A part in a matching network sits on the pin's own pad, or on the line at the pin, never on a branch
- A shunt part's ground return is part of its value
- An RF IC's supply pin sees an inductance the vendor chose
- A bias choke's cold end gets its RF bypass on its own pad, before any via to a plane
- One supply island per RF chain, and ground under the RF lines
- Stitch the pours: ground vias no more than λ/10 apart near RF and along every pour's edge; λ/20 is the goal
- The isolation budget is a design number
- RF matching, decoupling and bias parts are anchored by hand to the pad they serve, and the build measures the distance
- Leave rework room on rev A
- Controlled impedance is necessary, not sufficient
- At microwave frequencies, "next to the pin" is a distance with a phase
- Supply networks are RF circuits too
- CostasLink's RF gates on boards of internally matched blocks
- Lay out first, then take the lines' lengths into the level plan

### [RF parts, filters and synthesizers](parts-filters-and-links.md)

**[Matching, RF parts and test ports](parts-filters-and-links.md#matching-rf-parts-and-test-ports)** (22 rules, newest 2026-12-30)

- Always leave a tuning network and a test port
- Parts: C0G capacitors, high-Q wire-wound or thin-film inductors (Murata LQW/LQP), self-resonances well above the band, and the makers' S-
- Crystals: the radio's ppm budget sets the crystal (Espressif asks for 40 MHz ±10 ppm)
- An ESD / DC shunt on a microwave line must stay inductive across the band
- Read the gain block's P1dB at the operating frequency, for the largest constellation point
- Weak capacitive ports beat buffers in a crowded tile
- Two single-direction couplers back to back make a dual directional coupler
- A step attenuator can have switches and SPI at once
- A pad is only its rated attenuation when it is loaded by its rated impedance
- A PA's bias pin is part of its rating
- The makers' own application circuits are the first source for RF values
- A bias tee's RF bypass belongs at the RF choke's cold end, judged with its mounting inductance; a capacitor at a power choke's cold end can make things worse
- Two gain stages on one supply rail are one circuit: ask whether the pair is stable with the rail as laid, not each stage alone
- "Absorptive" is a claim about a switch's throws. Look for what its common pin shows when nothing is selected, and which control code gives the state
- A logic buffer that drives a 50 ohm jack wants a series capacitor
- Size a jack's blocking capacitor for the charge it passes when DC is plugged in live, not only for its corner
- An ESD diode at a jack with a blocking capacitor goes on the chip's side of the capacitor, at 0 V DC
- Ask of every RF pin what it sees at DC, and check it with a script
- Solve the copper as laid before ordering a radio board, even where every match was computed
- Rate the next chip against an amplifier's table at your supply, plus saturation
- Read a maker's whole product table before giving up a family
- Read the footnotes under a balun's power rating, and treat the figure as an absolute maximum

**[Front ends: protection, detectors and gain](parts-filters-and-links.md#front-ends-protection-detectors-and-gain)** (11 rules, newest 2026-12-30)

- A single PIN limiter diode needs a way back to ground for its direct current
- A small directional coupler loses 6 dB with each octave downwards
- A log detector's enable pin may not stand above its supply, and enabling it gives a false peak
- Judge a band's low-pass filter at twice the band's lower edge,
- No front-end filter removes the image of a receiver with a low intermediate frequency
- Behind enough gain, an amplifier and a star of resistors can replace a transformer splitter
- The gain slopes of cascaded amplifiers add up
- Write a limit for the place where it is measured, and ask whether that value can occur there
- One pair of Schottky diodes to ground is not a clamp for 0 dBm
- Where one set of band lines sets two filter banks with different edges, check every channel against both banks, in both directions
- Say what a level is measured against

**[Synthesizers and LO outputs](parts-filters-and-links.md#synthesizers-and-lo-outputs)** (17 rules, newest 2026-12-26)

- Give the transmit/receive switch and the modulator's mute a control line each
- A synthesizer's stated output power belongs to its stated load
- A synthesizer loop filter for two bands at once
- A synthesizer with its oscillator inside cannot make a wide, unbroken sweep
- An FMCW radar's calibration path on its own board has to be chopped
- In a homodyne radar, more transmitted power can buy only more noise, so the isolation to ask for follows the power
- A fractional-N sweep that crosses integer boundaries draws lines at one Doppler frequency, and the start frequency chooses which
- LMX2491: five things its register map settles before any firmware is written
- A modulator's carrier leaks out as soon as its chain is switched on, before any signal
- Before spending cells on a splitter, look for the output the chip already has
- Inverting one arm of a quadrature receiver is a mirror, not a rotation: re-derive every loop sign after it
- An unused differential output of a synthesizer is tied to its supply
- Before fixing the line rate of a one-bit pattern that serves as an RF source, find where every copy of its spectrum falls against the filters' real passbands
- Before paying for a quiet oscillator, ask the loop model which part is largest at the offsets that matter
- Put the maker's worked example through your own loop calculation once, and keep it as a test
- Ask of every clock in which phase it returns after a new lock
- Compute an analog loop's phase margin from the netlist, not from its description
<!-- index:end -->
