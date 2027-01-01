# Simulation

Read before simulating anything, and before believing a simulation.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Do it for every path that carries a frequency where a millimetre matters](circuit-and-system.md#simulate-the-circuit-the-copper-makes)
- [Never fill a missing part file with a self-resonance from memory](cascades-and-part-files.md#part-files-and-extraction-traps)
- [Take a thermal model's copper from the routed board, not from fixed tables](power-and-thermal-models.md#thermal-models)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Check the heatsink on the board as built, in the build: [power/power.md](../power/power.md#linear-drivers-loops-and-heaters)
- Model the cover's heat transfer per case, not as one number: [power/power.md](../power/power.md#heated-zones-and-board-temperature)
- Keep one scenario that must fail for each thing the scenarios are to catch, and end a run later than the longest delay in it: [firmware/time-load-and-chance.md](../firmware/time-load-and-chance.md#tests-in-simulated-time)
- Simulate a supply that arrives in a microsecond from a charged capacitor, not only a current-limited one: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- End a search with the question "is this the best that this structure can do?": [rf/amplifiers-and-filters.md](../rf/amplifiers-and-filters.md#lumped-filter-design-and-layout)
- A few random runs show the middle and not the tail: [firmware/time-load-and-chance.md](../firmware/time-load-and-chance.md#tests-in-simulated-time)
- A simulator must not be kinder than the board: [firmware/host-tests.md](../firmware/host-tests.md#host-tests-of-firmware-and-gateware)
- When an option's whole gain rests on one assumed figure, print the assumption beside every result, and sweep it: [firmware/radio-chips-and-protocols.md](../firmware/radio-chips-and-protocols.md#reading-a-radio-chips-data-sheet)
- A limit that protects a part is computed for the worst part that is still good, and the figure says which part it is for: [power/fuses-and-limits.md](../power/fuses-and-limits.md#limits-beside-limits)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [cascades-and-part-files.md](cascades-and-part-files.md) | S-parameter cascades, part files and extraction | 21 | 12 KB (~3k tokens) | 2026-12-31 |
| [circuit-and-system.md](circuit-and-system.md) | Circuit and system simulation | 102 | 44 KB (~11k tokens) | 2026-12-31 |
| [field-solves.md](field-solves.md) | 3D field solves | 67 | 42 KB (~10k tokens) | 2026-12-31 |
| [power-and-thermal-models.md](power-and-thermal-models.md) | Power integrity, DC drop and thermal models | 21 | 16 KB (~4k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [S-parameter cascades, part files and extraction](cascades-and-part-files.md)

**[Whole-chain S-parameter cascade](cascades-and-part-files.md#whole-chain-s-parameter-cascade)** (14 rules, newest 2026-12-31)

- A cascade of windows knows only what one window holds: solve two neighbouring jacks in one window before you quote isolation
- Find a leak's way with barriers in the model before you name its cure
- A solved transition goes into the circuit as an S-parameter block, and its S22 is not its S11
- Clip the solved region out of the extraction
- Join a solved block where the solve's port was, and prove it with the block's delay
- Let every circuit solution say where its watts go, element by element, and ask whether each share can be true
- De-embed a vendor amplifier file's test-board shunts when the board has its own
- Gate a whole chain on absolute gain, not on a difference of ripples
- An eye from solved copper is only as good as the pins at its ends: look up each part's capacitance
- A section-by-section check with 50 Ω ports misreads sections built round non-50 Ω parts
- Ask each stretch between two devices for its own match, beside the chain's gain
- Calibrate the solver on the maker's own evaluation board before you let it move a power stage's match
- The 50 Ω copper is laid first and never moved, so check it before the routing finishes
- The as-laid chain's shortfall, localised by sections

**[Part files and extraction traps](cascades-and-part-files.md#part-files-and-extraction-traps)** (7 rules, newest 2026-12-30)

- An amplifier's S-parameter file may already hold the parts of its application circuit
- Compare copper, not hashes, after a rebuild
- Use the makers' measured passive files, and look at them before using them
- Coilcraft's files end just above each part's self-resonance; its SPICE note says how to go on
- Never fill a missing part file with a self-resonance from memory
- Two extraction traps: A line that stops 0.1 mm short of a neck touches it through their round ends, and KiCad calls that joined; an extractor that joins
- A maker's S-parameter file beyond the part's rated band is one sample, not a guarantee

### [Circuit and system simulation](circuit-and-system.md)

**[Simulate the circuit the copper makes](circuit-and-system.md#simulate-the-circuit-the-copper-makes)** (33 rules, newest 2026-12-28)

- Before a maker's SPICE model is asked about stability, compare its open loop with the data sheet's curves where the question is
- Ask an amplifier's model for its data sheet's own closed-loop figures before using its bandwidth, its noise or its step
- Take the capacitance of a slow-looking net from its laid length, about 0.1 pF a millimetre, and never by hand
- Take each part out of an extracted model in turn: a part whose removal changes nothing is not in it
- Model an LM358-class output 2 V from each rail
- 0.29 mm CPWG; - the 0.25 mm gap held along every millimetre
- the 0.25 mm gap held along every millimetre
- solid ground under all of it
- a via fence.  It still lost about 30 dB at 5.8 GHz (bench, 2026-10-29)
- the parts on the lines were not where the vendor's circuit puts them
- the bias chokes fed a supply plane that both chains share
- DRC and ERC; - the net check and the detour check
- the net check and the detour check
- the field-solved launches and the gerber parser
- five design reviews.  A rough simulation of the as-laid circuit shows both faults in an afternoon
- Cut the paths at their ports
- Extract from the written board, not the schematic
- Model every element: Lines: transmission lines, with Z0 and εeff from the stack's formula for each width and gap (`sim/rf_lines.py`)
- Simulate the reference beside it
- Sweep what is uncertain
- Pass criteria, across the band and 20 % either side: - the as-laid path within 1 dB of the reference; - no dip or peak of 3 dB that the reference
- Run the same simulation on the power and ground paths
- Tools: The circuit: plain ABCD cascades in numpy (`bringup/layout/lna_input_model.py`, 80 lines), or scikit-rf with the Touchstone files
- The as-laid simulation's own lessons
- A rough model early beats an exact one late
- Simulate the baseband as well as the RF
- Bound a supply-spur path before modelling it
- A simulation fed a measurement by hand goes stale at the next route
- Solve the coupling you would otherwise assume
- Rerun every simulation after a route, diff its output, and read what each one reads
- Search the simulations for a board's name
- Model vias as the gerbers make them
- Footprints repeat pad numbers

**[ngspice through the netlist](circuit-and-system.md#ngspice-through-the-netlist)** (11 rules, newest 2026-11-25)

- Simulate the exported netlist, not a hand-typed deck
- Take a transistor's dissipation from its own pins
- Report a step's peak, its swing back and where it comes to rest separately
- Make the netlist-to-SPICE step refuse a value it has no model for
- `limit(x, lo, hi)` in ngspice is a random (Monte-Carlo) function
- "+15V" and "-15V" sanitise to the same node name
- An integrator starts railed
- Friction that lets the slider creep is wrong
- Measure the natural frequency from the ringing, not from all the crossings
- Score a refit on the worst Monte Carlo board, not the mean
- Re-derive pad parasitics from EM

**[Model the bench and every setting](circuit-and-system.md#model-the-bench-and-every-setting)** (27 rules, newest 2026-12-31)

- Put the bench in the setting the firmware uses, and tune no constant on another
- A bench that reads a clocked model at the very clock edge races it
- Simulate a feedback loop with its sensor's noise and quantisation before trusting its gains
- Put the bench on the model before quoting a number in a handbook
- Enumerate every switch setting in the model; it takes a tenth of a second
- Every Monte Carlo varies the board as well as the parts
- Play recorded signals through the model, not only made ones
- Give a simulated event a random phase against every clock, and use causal filters
- Give each simulated chip the faults its data sheet allows, or the bring-up program is written for a chip that nobody sells
- Add up everything that takes from a decision's margin, not the noise alone
- A delay budget ends at the antenna, not at the board's edge
- Put your own lab's antennas into the link simulation, as measured
- Limits that were found one at a time may all spend the same reserve: run every known fault together once
- A sliding filter invents data beyond the end of its array
- Simulate the load switched off, too
- Judge a stimulus by what it was made into, and print the limit beside the error
- Build the model from the finished netlist, or compare the two before quoting a result
- Run down the single wild result in thousands
- Work out each converter's loop with what a user may hang on it, not only with its own capacitors
- Short each outlet in SPICE with the copper that feeds its fuse
- Fit a switching node's model to a published waveform before believing its overshoot
- Look at the gates when a simulated change lowers an overshoot
- A simulated clock rounded to whole time units is a tuning quantiser: carry the remainder
- A signal-to-noise ratio has a bandwidth: write it beside the number, and use that bandwidth wherever the number is used
- A model's operating point is read from the firmware's constants, never copied beside them
- An option that can only help must never score worse than its absence: plot both, to the ends of the range
- Before a page quotes a simulated number, run the simulation twice, and find out why the two differ

**[The whole board, run by its real gateware and firmware](circuit-and-system.md#the-whole-board-run-by-its-real-gateware-and-firmware)** (20 rules, newest 2026-12-30)

- Generate the bench from KiCad's netlist
- Give every rail its regulator's own rise and its own voltage
- Firmware polls a rail's monitor up to a time limit; it does not wait a fixed time
- Run the corners of the converters' and memories' timing as whole-board runs,
- Work out a synthesizer's divider input at the tuning rail, not only inside the band: that is where an unlocked loop waits
- A PLL's feedback goes through a real clock buffer in the model,
- Block RAM and registers start at zero on the chip and undefined in a simulator
- A scenario that did not get its settings must fail, not run on the defaults
- A model that watches for overspeed complains after several short periods, not one edge
- Strip the bench's progress marks before searching the console
- A shortened wait shortens everything
- Slowing one clock in the bench to save time breaks the models that watch it
- A bench that stops or speeds up a block during start-up hides how that block recovers
- Simulate the state the board will live in, and every special value of a setting, not only a handy one
- Drive the net, not a name for it
- Take every power stage through every loss of supply
- An I/Q path's image is set by the tolerance of its two filters, so run the Monte Carlo on the pair
- Fly the physics model with the firmware's own C, through a model of the real sensor
- Take a coil's sign from the solved field, never from a typed constant
- Start a contact simulation resting on the surface

**[Second-opinion SI/PI checker: kisi (not yet tried)](circuit-and-system.md#second-opinion-sipi-checker-kisi-not-yet-tried)** (11 rules, newest 2026-12-01)

- every track's impedance against a target taken from the net class name (50Z, 90Z_Diff), with a 2D field solver
- per net: loss, return loss, TDR, via models, crosstalk, pair skew and a linear eye against interface profiles (PCIe, USB, DDR, LVDS, Ethernet)
- power: the regulator chain, DC drop per rail and in the ground return, PDN impedance per IC with its decouplers ranked by loop ind
- Command line, with JSON out, for scripts and agents: `curl -fsSLO https://github.com/riehlies/kisi/releases/latest/download/kisi.mjs`, then `nod
- The browser page, which runs offline; nothing is uploaded
- A KiCad plugin: Claude Code skills: `/plugin marketplace add riehlies/kisi` gives kisi-prepare and kisi-si-pi-review
- Claude Code skills: `/plugin marketplace add riehlies/kisi` gives kisi-prepare and kisi-si-pi-review
- Impedance and vias: em_lib's xsec solves and the openEMS via models
- Pairs: `pair_skew.py`. - Power: dc.py's IR drop, the pdn and cavity checks, the thermal plate model
- Power: dc.py's IR drop, the pdn and cavity checks, the thermal plate model
- A tool to try as a second witness: kisi

### [3D field solves](field-solves.md)

**[Running a believable 3D solve](field-solves.md#running-a-believable-3d-solve)** (20 rules, newest 2026-12-31)

- Check in the first minutes that the port is driven
- Trace every "Unused primitive" warning to its primitive
- A solve's result goes into the simulation record the day it lands
- The smallest cell sets the time step for the whole solve
- An energy that stalls (−32 dB for an hour) is a resonance that is not draining
- End a solve by the length of its record, not by the energy left in the box, when you want the coupling between two ports or the match of an antenna that rings
- Test a suspected cause with a coarse A/B pair before redesigning
- Before blaming the mesh, make everything else equal
- When an array matches worse than its element, solve apart the three things that can do it
- When EM and circuit disagree, first change the circuit, then the EM
- Each solved element becomes a library entry
- Each solve takes 3-5 hours at 5 threads, so queue them
- Solve a frozen copy of the board, and take a window's place from the plan, not from typed coordinates
- A window's edge must not cut a part, a pad or a side arm
- Give a result its model's fingerprint, never only a name
- A shape's drawing function must give the mesh both its ends
- On a shared computer, solve small windows of the board side by side, one or two threads each
- Run the board's design-rule check on the shared geometry before the first long field solve
- Fix the place of the jack, or whatever else the solve hangs on, before the long solves, or ask for it
- Read a worst case from the whole solved curve, not from the round frequencies

**[A stable FDTD recipe](field-solves.md#a-stable-fdtd-recipe)** (9 rules, newest 2026-12-31)

- The recipe that decayed monotonically to -90 dB
- openEMS late-time growth, the usual causes
- openEMS: keep small metal out of the boundaries
- Use `dc_free=True` for every run, and never read a DC-free run at low frequency
- openEMS takes every core unless told
- A file named `ABORT` in the run's folder ends an openEMS solve cleanly, results and all
- Two mesh lines a millimetre apart cost a factor of 3-16 in run time
- Print the smallest mesh step before the run, and end ports ON existing lines
- openEMS 0.37 writes its frequency-domain dumps to HDF5 as complex arrays `FieldData/FD/f0...`, axes in metres, order component-x-y-z

**[Ports in a field solve](field-solves.md#ports-in-a-field-solve)** (23 rules, newest 2026-12-30)

- Keep a port's plane off the absorbing boundary
- Keep it off every pad
- Check that both ends of every port touch copper, and look at every line's loss before joining anything
- Terminate each undriven port in its own impedance,
- Read the impedance of the model's own line before believing a small reflection, and state every S-parameter in 50 ohm
- Check every result for passivity
- Take S as B times the inverse of A over all runs, not as reflected over incident for one run at a time
- Lines extruded side by side out of the model window become a semi-infinite coupled pair
- Put a capacitor's port above the board, where the capacitor is, not between its pads in the copper's own layer
- End a port where the pour begins, and balance the power at low frequency
- Let the script find every node of the mesh that two nets share, and stop
- Before believing a loop's inductance, solve it with the supply's port alone
- A window with metal walls shorts every pour that reaches them
- Copper that nothing holds keeps a little charge for ever, so an energy criterion never ends the run
- Cut a window where the line is plain: not through an opening in the plane, and with every layer that joins its nets
- Ask every passive port of every solve for its own resistance: voltage over current must be -50 ohm
- Count the vias that no mesh line meets, after meshing, and stop on the first
- Rehearse a measurement on solved data before the board is ordered
- A layer thinner than a mesh step needs lines on both faces and in its middle, and a test that they are there
- Balance the power of every solved section: a lumped port takes in whatever copper lies in its box
- A lumped port has a reflection of its own: solve it alone, and read the waves on the line
- Solve every corner before writing a tolerance or a correction rule down
- Test the solver's lumped parts in a two-plate cell before trusting a match

**[What the solver gets wrong](field-solves.md#what-the-solver-gets-wrong)** (15 rules, newest 2026-12-30)

- Model a coupled pair by its coupled impedance, not as two single lines
- A constant-conductivity dielectric has the right loss at one frequency only
- A nearly lossless lumped inductor can make an FDTD run unstable
- A shield can's walls drawn as zero-thickness sheets between mesh lines are silently dropped
- Model the copper as the CAD will build it
- openEMS's far-field centre is in metres, whatever the mesh's unit, and it is more than a phase reference
- The absorbing layer is inside the box: count the air from its inner face
- Ask for the far field at all frequencies in one call
- If a dimension changes nothing, the model is not doing what the drawing says
- Move the structure a fraction of a cell before tuning to a percent: the mesh may be what moves the answer
- Print the largest step between neighbouring cells, and look where a line's edge is
- Print every copper edge that has no mesh line of its own
- Put a mesh line on every face of a lossy block, let the script refuse otherwise, and print the power that the solve does not find
- An efficiency from the far field is noise wherever the port accepts under a few percent of the power: print the accepted fraction beside it
- When a model is laid into the solver by swapping axes, check its handedness

### [Power integrity, DC drop and thermal models](power-and-thermal-models.md)

**[Power integrity and DC drop models](power-and-thermal-models.md#power-integrity-and-dc-drop-models)** (4 rules, newest 2026-12-30)

- A PDN model that finds each pad's ground via by distance hides island ground pads
- Before trusting a DC model's drops, check that its copper islands match KiCad's for every rail net
- Judge current density over the length in which copper spreads its heat, not at one point
- In a grid solver, join a via to all squares under its wall

**[Thermal models](power-and-thermal-models.md#thermal-models)** (17 rules, newest 2026-12-31)

- Take a thermal model's copper from the routed board, not from fixed tables
- Take every part that crosses a thermal model's insulated boundary from the placement, not from memory
- Hold the watts that a thermal model places against the watts that the supply budget takes in, and stop when they differ
- Compute a heat plate at its drawn shape before a design leans on it
- Hold a thermal model to the maker's figure for the maker's own board before believing it for yours
- Take an amplifier's heat from its efficiency curve at the power it will send, and run the model for the stack as it flies
- A temperature sensor beside a hot part does not have its temperature: solve the heat of the laid-out board before fixing a trip
- To keep a spot that no sensor touches below its limit, use its difference from the nearest sensor, in kelvin for each watt, not its height above the air
- If a thermal model gives only the settled state, give its cells a heat capacity and compute the time as well; then test the control with times ten times off
- A margin smaller than the error of the computation is no margin: put the sensitivities beside it, and buy margin where one unit buys most
- Look at every part on the heat path, not only the hottest: two on one plate can need opposite rules
- When a limit falls with temperature and the temperature rises with use, publish the point where the two meet, not a limit
- One heat solution with the source at the thermometer answers for every hot part
- Solve a box's wall as a sheet, not the box as one lump
- Compute a sun shade; "without sun" is not "with a shade"
- Fins need the gap that their height asks for
- Before choosing a cure for heat, ask at which step the degrees are lost
<!-- index:end -->
