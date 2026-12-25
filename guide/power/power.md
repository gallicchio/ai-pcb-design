# Power, current and heat

## Current in copper, vias and connectors

- **Power.** Distribute it in pours or wide traces. GPSDO's +3V3_A lost 109 mV in 1.4 m
  of 0.5 mm track because the "plane" was never poured (GPSDO REVB #5, ECP5 P2).
  - Check the regulator's dropout from the **worst** input. A USB port can give 4.75 V,
    less a fuse and a diode.
  - Measure the drop, not the width: a script that walks each rail's copper as a
    resistance network from its source to every supply pin (ECP5 `tools/power_path.py`)
    answers "is enough power getting there?" with millivolts, and finds the 0.127 mm
    feed nobody remembered (ECP5 P28: 102 mΩ to VCCAUX, 4 mV, fine).
  - The analog rails get planes, not traces: an LDO 16 mm from its converter on 0.4 mm
    track is 45 mΩ, op amps fed 60 mm from one bead share 0.2 Ω, and the fix is a
    patch on the power layer from the regulator to the chip, a via per pin (ECP5 P30:
    45 → 5 mΩ, 206 → 5 mΩ, and the router finished in half the time).
    Such a model must join copper by overlap, as KiCad's connectivity does: a via on
    a track's interior, a track ending inside a through-hole pad on the back layer.
    An endpoint model reports opens that are not there; find the construct, do not
    explain the report away (ECP5 P29).
  - Measure every rail's width in the shipped file, by net, and compare it with the
    rule. ECP5's router narrowed a whole net to the narrowest pad it touched: one
    0.25 mm LQFP pin laid 200 mm of +3V3_ADC at 0.23 mm, and +5V and +3V3 the same,
    through 27 builds that all said "0.4 mm rails" (ECP5 P26). Do not fix it in the
    router: every rule that routed the rails wide and narrowed them near the fine pads
    took the room the converters' own signals needed (three build-28 runs each lost two
    to five nets). Route at the pad's width as before, then widen each track toward
    its class width wherever the copper round it leaves clearance (`pcb/fatten.py`): no
    route moves, DRC sees the same board or more room, and the long runs come out wide.
- **Hold every net of the width table against the finished board, switch nodes and eFuse inputs too.** CostasLink-FMC's table asked 0.8 mm for two converters'
  switch nodes; a stage that joins near pads had laid them first at 0.10 mm, and the wide stage found the net joined. DRC, the rails' drop and three reviews passed 0.6 mm of
  0.10 mm track with 1 A: a switch node is no "supply", and a drop in millivolts hides a short neck. `tools/neck_check.py` takes the widest strip that gets
  from each source to each load. It found a third, an eFuse's input on one via. (seen by a reviewer in a picture, 2026-12-24)
  Make it complete: every net on a coil, ferrite, fuse, regulator or supply pin has a modelled current or a written reason, or the gate fails. The first
  run found two mast feeds at 0.10 mm for 0.58 A behind a second coil, under another net name.
  "0 open, 0 errors" is not width: 3 A on 0.13 mm, unlisted (DroneChirp-ECP5, 2026-12-24).

- **DC resistance of high-current paths:** count the squares and compute the drop,
  return path included (Rosenberg; `guide/power/`). GPSDO's +3V3_A below is the example.

The Halloween board (2026-10-07) is the first of Jason's boards with real power: a 12 V
brick and amperes into PCB coils. Until it has been built, these are rules from the
standards and app notes, with the arithmetic checked.

- **Width for current** (IPC-2221): I = k · ΔT^0.44 · A^0.725, with A in mil², ΔT in
  °C, k = 0.048 for outer layers and 0.024 for inner. For a 10 °C rise in 1 oz outer
  copper: 1 A needs 0.30 mm, 2 A 0.78 mm, 3 A 1.37 mm, 5 A 2.77 mm; 2 oz halves those.
  Inner layers need about 2.6 times the area (3 A in 1 oz inner: 3.6 mm), and JLCPCB's
  inner layers are 0.5 oz unless ordered thicker. IPC-2152, which replaced 2221's
  charts, allows more on boards with planes; 2221 is the safe side. Compute it per net
  in the build and fail on a narrower track (`guide/verification/gates.md`, gates 11 and 16).
- **2 oz copper changes the rules.**  JLCPCB's 2 oz track and gap minimum is 8 mil, so the
  board's 0.2 mm rules go to 0.21; the order form's "Outer Copper Weight" must say 2 oz
  (generated, with the reason); and KiCad's Python cannot set the stackup
  (`GetStackupDescriptor()` is a bare SwigPyObject), so write the `(stackup ...)` block into
  the saved file, or the gerber job file says 0.035 mm.
- **Drop and heat:** a square of copper is 0.98 mΩ at 0.5 oz, 0.49 mΩ at 1 oz and
  0.25 mΩ at 2 oz, rising 0.39 % per °C. 100 mm of 2 mm track in 1 oz is 50 squares,
  25 mΩ: 75 mV and 0.23 W at 3 A. Count the squares of every high-current path, its
  ground return included (Rosenberg).
- **Vias carry about 1 A each** (0.3 mm drill, for a 10 °C rise): use an array at every
  power layer change (at least four for 3 A), and thermal vias under hot parts.
  DroneChirp-TXR's limits say the same: at most 1.0 A a via (0.25 mm drill), two or more
  at 1 A, three or more at 2 A. Single vias at 1.6 A in its heater feed came out at 57-79 °C
  in simulation at the trip current (2026-11-26).
- **Connectors:** check the rating of the exact part. Barrel jacks run from 1 A to 5 A
  and more; 2.54 mm headers about 3 A a pin; screw terminals by their datasheet.
- **Copper weight:** order 2 oz outer copper when a coil or power path needs the
  conductance. It costs extra and raises the fab's minimum track and gap for the whole
  board (by how much, and what else it changes: "2 oz copper changes the rules"). Say so
  on the order, and in the release notes Jason pastes.
- **A net that carries a rail's current is a power net, whatever it's called.** The regulator-to-shunt nets
  (ISNS_*) were routed as 0.15 mm signals, and the rails ran 80-90 mm on 0.2 mm inner (15 um) copper. Five of six
  rails failed a 1-3 % drop limit, one IC fell under its minimum supply at the tolerance corner, and the 5 V entry ran
  76-79 C over IPC-2152. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - Give the router current classes: 0.6 mm at 0.3 A or less, 1.0 mm to 1 A, a pour at 2 A.
  - Put long runs on the outer layers.
  - Use 2 or more vias per layer change at 1 A, 3 at 2 A.
- **Size a rail's trunk by the rail's total current,** up to its first branch, not by its largest single load. A
  router that sized each hop by its own load put 2.9 A on 0.6-0.8 mm (35-80 C rise). A narrow fallback width used at
  fine-pitch pins must be widened right after the pin, or it stays narrow for the whole run (113 mm at 0.4 mm). (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Check the short nets between two parts, not only the rails.** A solver of every rail's copper passed while the switch
  nodes of three buck converters ran to their inductors on two 0.15 mm lines (1.5 A, 7.5 A/mm), and a 0.55 A supply left its
  sense resistor on another: their nets are named after pins, so no list of rails had them. List every net on a
  converter's switch, input, sense resistor, fuse and diode. Fail above about 5 A/mm on 35 um copper, measured on the
  copper that is there: divided by the solver's cell instead, the same lines read 3.8 and passed. (`tools/ir_drop.py`, a private radar receiver board, 2026-12-23)
- **Solve the supply drops on the planned board, before the router.** A net check calls a supply joined when the router has patched it with a 0.25 mm track. Solved before routing, two supplies
  were seen in pieces: the 3.2 A path from the switch-over to its shunt, cut by the 5 V pour, and a cage's supply, cut by the fibre's pair. Another 1.5 A supply went
  through one via, because its field of vias stood where the output capacitors had been two revisions before. (ECP5-white-rabbit, 2026-12-24, computed)

## Rail current budgets

- **Budget a rail in the board's worst state, not its working one** (GPSDO rev B,
  2026-10-10). A self-biased unbuffered LVC gate draws about 10-15 mA at its threshold
  (rev A measured 180 mA from 14 of them), not the 3 mA the sheet had assumed. Rev B
  biases a replica gate on every channel all the time. With nothing driven and nothing
  parked, all 26 gates sit at threshold: 290-420 mA on a 300 mA LDO. Put the measured
  number on the sheet, the instruction in the bring-up steps, and keep the input fuse
  sized for its fault job, not the current.
  - **Check which state the instruction actually produces.** The first version said "fit
    every shunt (50R or PARK) before the first power-up". A 50 Ω termination shunt does
    not quiet an AC-coupled, self-biased gate: with its source off, the gate still sits
    at threshold. Only PARK does. Writing the bring-up step by step, with the expected
    reading at each, is what caught it (2026-10-10, order day): "0.25-0.35 A with every
    channel parked" cannot be written for a board with eleven 50R shunts and no sources.
- **A part's maximum supply against the rail's tolerance, not its nominal.** (DroneChirp-TXR, 2026-11-22)
  - The PE4259's VDD is 1.8-3.3 V. A 3.30 V LDO at +-1 % is 3.33 V, outside it, and the pin audit would have failed it.
  - The fix was to run it from the 2.5 V rail. Its control input then may not exceed VDD + 0.3 V, so a 74LVC on the
    same rail buffers the pMCU's 3.3 V.
  - Read the maximum before choosing the rail, and check the control inputs' limit against the new rail.
- **"V1/V2 only after VDD" is a sequencing rule.** Meet it by putting the switch's VDD and whatever drives its controls
  on one rail (the ADRF5040 here, on +3V3 with the pMCU), not with firmware timing. (DroneChirp-TXR, 2026-11-22)
- **Let the model compute the power tree, and expect the first total to be news.** With every rail made by a named
  regulator from a parent rail, and every part carrying its data-sheet current, the tree is a by-product. Here it
  said 0.9 A of the FMC's 1 A before any block but power was drawn. A hand-kept budget from earlier the same day
  still showed 0.64 A, because it took the 3.3 V rails from a supply the design had since stopped using: a table
  kept beside the design goes stale the day the design changes. (CostasLink-FMC, 2026-11-25)
- **A DAC's internal reference at a gain of two needs a supply of twice the reference.** The DAC60508's 2.5 V
  reference at gain 2 wants VDD of 5.0 V or more; on a 4.98 V LDO it raises a reference alarm and drives every
  output to 0 V, which no rule checker would have flagged and no bench would have explained quickly. Check the
  reference headroom of every DAC with an internal reference before choosing its rail. (CostasLink-FMC, 2026-11-25)
- **An I2C expander with two supplies has an order.** The TCA6408A asks for VCCP before VCCI, or SDA may stick low.
  On a mezzanine the carrier's auxiliary 3.3 V (and its I2C) is up long before the module's own rails, so a
  stuck SDA would also have hidden the identity EEPROM and left a ZCU102 unable to set VADJ. A hot-swap buffer
  (TCA4307) on the always-on rail, enabled by the module's logic rail, with the expanders wholly on that rail. (CostasLink-FMC, 2026-11-25)
- **An ESD array's supply pin on a rail lets a live board feed a dead one.** On a debug or sensor socket the array's
  steering diode leads from the other board's driven pin straight into the unpowered 3.3 V rail. Where the lines have no
  resistance before the array, leave that pin open (the array's own Zener diode still clamps) or put the resistor on the
  socket's side. A netlist check of back-powering knows no board beyond the connector: give it one, at the most a board may
  put on each signal pin. (BenchPower, 2026-12-23)
- **An MMIC's supply minimum can sit above a "5 V" LDO.** The PMA3-83LN+ wants 5.0 to 6.0 V; a 4.98 V low-noise
  rail is below it. They run from the 5.5 V switcher bus through beads. Read the minimum, not the nominal. (CostasLink-FMC, 2026-11-25)
- **Set a power-good threshold at the tolerance corners, not at the nominal.** Each TPS7A94's PG was set at 94.7 %
  of its output. With the sheet's limits (FB_PG 0.19 to 0.21 V, 100 nA leakage), 1 % resistors and the set
  current's 1 %, the trip can sit above the output, and the five PGs together gated the SPI translator: one low
  and the card cannot be programmed. Put the worst-case trip below the worst-case output with room for ripple
  (about 90 %), and do not let one regulator's PG hold the whole control bus. (CostasLink-FMC design review round 1, 2026-12-16)
- **A rail with a window at a connector is set above its nominal, and the step is simulated before the inductor is chosen.** An SFP radio
  module wants 3.20 to 3.45 V at its contacts through 600 mA steps. Set to exactly 3.30 V, every filter tried fell below the window: 1.75 % of
  tolerance, the inductor's resistance and the contacts use up the 100 mV. At 3.33 V with 1 uH of 30 mohm and 200 uF it fits; 4.7 uH rings out
  of it both ways. (ECP5-white-rabbit, 2026-12-24; computed.)

- **An output that is fed through a coil is a supply pin: check its voltage at the pin.** A mixer's two outputs took 32 mA each through 82 nH 0402 coils of 2.24 ohm and stood below
  their 3.10 V minimum at the low end of the host's supply, while the check passed because it looked only at pins typed as power. Coils of the same value and size run from 0.9 to 2.2 ohm.
  `gen/circuit.py` there has a table of such pins (`FED`) and fails when one is short. (RabbitEars, 2026-12-24, found by an outside review.)

## Decoupling and rail impedance

- **Power integrity:** keep the supply's impedance below Z_target = ΔV allowed / ΔI step
  from DC up to the edge rate: the regulator at low frequency, bulk and MLCCs in the
  middle, the capacitance of an adjacent power/ground plane pair (thin dielectric) and
  the package above that. An MLCC is limited by its mounted inductance: vias at the pad
  ends or in the pad, short and wide, two per end for large parts, the smallest packages
  nearest the pins. Mixed values anti-resonate; check the combined impedance (the FPGA
  vendor's PDN tool) rather than adding values by habit.
- **Set a fault-case limit for current-limited paths: at most a 40 C rise at the limiter's maximum current,** by
  IPC-2152's long-trace fit, short necks included. (DroneChirp, 2026-11-26)
  - Necks of 0.4-1.2 mm that passed at the operating 2.9 A ran 62-221 C hot at a TPS2121's 5.8 A limit.
  - On 35 um copper, 2.0 mm carries 5.8 A at 35 C, and 1.0 mm carries 4.0 A at 37 C.
  - Flood the power switch's pins with pour, with no narrow track between pin and pour.
- **Narrow escapes inside a BGA's ball field dominate an analog rail's drop.** A 10.6 mm, 0.2 mm inner escape made 12.5
  of 15.7 mV (1.31 % against 1 %). Widening it to 0.3 mm left no margin. A second parallel feed on another inner layer
  shares the current. (DroneChirp, 2026-11-26)
- **Check a PTC's hold current derated to its real temperature against the peak draw, warm-up included.** (DroneChirp, 2026-11-26)
  - The pod's 2 A PTC (ASMD1206-200) holds only 1.74 A at 40 C and 1.42 A at 60 C. Its heater warm-up at the 7.2 W cap
    draws 1.78 A, so it can trip on a warm bench or a hot day, dropping the whole 5 V rail. Steady regulation
    (2 W or less warm) was always fine.
  - The fix kept the fuse and the 2 A connector limit: a firmware cap on heater power from a sensor beside the fuse,
    P_cap = V x (0.9 x I_hold(T) - I_other).
- **Check each load's pin voltage at the regulator's tolerance corners against its datasheet range,** not only the
  copper-drop rule. (DroneChirp, 2026-11-26)
  - On the pod, a 4.7 % copper drop put the ADCLK944 15 mV below its 2.375 V minimum at the low corner. The LMX2572,
    on a rail that also failed the 1 % rule, kept 180 mV of margin.
  - Count the parts in series too, at their maximum resistance and the board's real current. A 600 ohm bead (0.15 ohm) and a
    0.05 ohm shunt at 0.83 A left RF switches 2.97 V of their 3.0 V minimum at the connector's low corner; the 220 ohm
    bead on the same land (0.05 ohm) leaves 3.05 V. (DroneChirp-TXR, 2026-12-24)
  - Remote sense fixes the range problem, but it puts the shunt and copper into the LDO's loop. Here that was
    0.2-0.4 ohm into several uF: a pole near 120 kHz under a MHz-wide loop.
  - **Use split sense:** about 100 ohm from SNS to the load point, and 1 uF from SNS to OUT at the regulator. That's
    remote at DC and local above about 1.6 kHz. It also filters pickup on a long sense line.
  - Plan the sense line's route with the power path. A Kelvin line added after layout had to go 150-250 mm round the
    board.
- **Late power fixes must not disturb other nets' copper.** On the pod, planned power trunks and new decap sites added
  after routing walled in 10 nets the board had joined, a heater link among them. The causes: a site finder that
  treated non-GND signal and heater tracks as soft, and wide trunks laid through slow-net corridors. Add capacity
  after the import in free cells only, and import-test each candidate for dropped non-power nets before launching. (DroneChirp, 2026-11-26)
- **Put at least two vias at every layer change on a trunk.** A single via carrying 1.8-2.9 A is a hot spot and a
  drop. Two is the floor; the count comes from "Vias carry about 1 A each", so three at 2 A and four at 3 A. (DroneChirp, 2026-11-26)
- **Check each rail's continuity on the planned board.** Two vias placed later split a narrow pour bar, leaving a whole
  branch of a flip-flop supply open. KiCad's unrouted list shows it. (DroneChirp, 2026-11-26)
  - **Solve the planned board's DC drop too, before the router starts** (BenchPower, 2026-12-23). `sim/pi/dc.py` puts each
    path's current through the filled copper and reports drop, heating and current per via in half a minute. It found
    a 5 A lane cut in two after one small part moved, twice, each time in minutes and not after an hour of routing.
- **Solve every copper path on two grids, the finer at most 0.7 of the smallest gap on the board, and fail when they disagree.** A grid
  joins copper that is apart: with corner neighbours counted, across any gap up to 1.4 cells. `sim/pi/dc.py` at 0.2 mm closed a 0.26 mm gap between
  a pour and the pad of another via, shared the current between two vias, and wrote "1.75 A, ok" into the board's own table; the one real via carried
  3.2 A, 178 % of the limit, on a board ready to order. (ECP5-white-rabbit, 2026-12-24, found by a review by eye and repeated at 0.1 and 0.05 mm)
  - The FPGA's core rail, a plane threaded between ball vias, read 14 mV on the same coarse grid and 19 to 20 mV on the finer ones, of 20 allowed. The other
    fifteen paths moved by a sixth at most: a wrong row does not look wrong beside them.
  - The program now solves each path at 0.07 and 0.1 mm. What made that cheap: SciPy's `splu` with `permc_spec="MMD_AT_PLUS_A"` and
    `SymmetricMode`, 1 to 30 s a net at 0.1 mm, no multigrid package.
  - **Better still, join two cells only where all that lies between their centres is copper,** and count a cell only if its centre is copper: a second
    raster, five times as fine, says so. Then the grids agree by themselves. BenchPower's copy had cells of 0.4 mm; mended, 0.2 and 0.1 mm gave
    55.8 and 55.9 mV, 0.89 and 0.90 A in the fullest via, 4 s a net at 0.2 mm. Its old table was wrong by up to a third in density
    (0.89 A/mm for 1.17) and by a fifth in one drop (106 mV for 128), with no via over. The planted fault: two plates 0.26 mm apart that only a via in each
    and a plane join; the old join sends the current across the gap. Two grids stay as the check. (BenchPower, 2026-12-24: `sim/pi/network.py`,
    `sim/test_sim.py`)
  - Copies of this program in other boards need this before their tables are believed.
  - **Ask the balance of every solve:** the source's current equals the loads'. Above 300,000 cells the copy with `pyamg` returned unconverged, with 0.66 A in a
    ferrite and 0.41 A in the shunt in series with it, and no word of it. (DroneChirp-TXR, 2026-12-24)

## Linear drivers, loops and heaters

- **A linear driver into a stalled motor dissipates most at half the rail, below any
  fuse.**  The pass transistor takes (Vcc − V)·V/R, at most Vcc²/4R at V = Vcc/2: 3.7 W
  from ±15 V into the PID board's 14 Ω motor, at 0.49 A, while the 0.35 A PTC sized for
  the full-drive stall (0.63 A) holds and 0.14 A at 2 V already makes 1.8 W.  A smaller
  fuse cannot help when the motor needs 0.15 A just to move.  Size the heatsink for
  Vcc²/4R (a DPAK on a small pour is ~70 °C/W: 2 W is too much), or give the transistor a
  real heatsink, before trusting a fuse.  Sweep the stall over DRIVE in the simulation.
- **Check the heatsink on the board as built, in the build.**  Export each pour as KiCad
  filled it and the ground plane's fill (with the cuts the back runs make), solve two copper
  sheets with FR4 between on a 0.5 mm grid, and fail above a junction limit (PID board:
  125 °C, leaving 25 °C under 150 for the model's error).  Calibrate the model on one data
  sheet figure (TI: DDPAK on 1 in² of 1 oz, 26 °C/W).  The as-built pours came out a few
  degrees worse than the rectangle the comparison assumed.  Keep back runs out from under
  a heat-spreading pour: the plane there is half the heatsink; send supplies up the edge.
- **A linear current loop's pass transistor dissipates most at half current, I = V/(2R), not at full scale.** Check
  its junction temperature there, with the real copper round its tab, and check its drive at the datasheet's minimum
  gain. (The same peak as in "A linear driver into a stalled motor dissipates most at half the rail, below any
  fuse".) (DroneChirp, 2026-11-26)
  - On the DroneChirp heater loops (TLV9064 + BCP56 + a 1 ohm sense), the peak was 0.74-0.89 W. With only the tab and
    one track (about 103 K/W), Tj reached 145-165 °C.
  - The op-amp on 3.3 V couldn't supply the base current at hFE 25.
  - **The fix:** a collector pour under each transistor, the op-amp on the 5 V rail, and a MOSFET on the same footprint
    (no base current).
- **Check a linear current loop's full scale at the supply's low corner, through the whole chain, with every channel
  on.** The fuse, shunts, switch and trunk copper carry every channel's current, and the load plus its sense must fit
  under what is left, with the pass device's on-resistance hot. Report the current the loop delivers with its op-amp at
  the rail: near the headroom limit a "gate voltage needed" figure is ill-conditioned and misleads. (DroneChirp, 2026-11-26)
  - On the DroneChirp pod, SYZYGY's 5 V at -10 %, a PTC, two shunts and copper left 4.30 V at the strings' top against
    the 4.25-4.35 V that 0.50 A needed. No gate drive could reach full scale; a half-value sense and a FET with a third
    of the on-resistance on the same footprint did.
  - A set point made from a logic rail (a PWM through a gate and a divider) scales with that rail. Drawn for full scale
    at the rail's nominal, it caps the command at the rail's low corner (93 % on the pod). Draw it for full scale at the
    low corner, and cap the current in firmware.
- **Set a heated zone's operating rule (set point against the air) from the supply's low corner, not its nominal.**
  DroneChirp's first rule, air + 58 C, fitted the nominal supply but left loops at their limit at the low corner
  (cold end 56.6-57.0 C). It became air + 55 C, and a board whose rail sags under load gets an offset from its
  measured rail. (DroneChirp, 2026-11-26)

## Heated zones and board temperature

- **Ask the thermal model for the heater count after any change to the zone's area.** (DroneChirp-TXR, 2026-11-22)
  - Model it with the real limits: 0-2 W per group, the heat split between resistors and transistor by current.
  - Three groups held 50 x 68 mm. They could not hold 80 x 82 mm even at 6 W (2.8 C), so a fourth loop (the quad
    op-amp's spare amplifier) at a 6.5 W cap reached 0.65 C.
- **Work out the board's mean temperature as soon as the power budget exists** (same day). 9.6 W on a 120 x 68.5 mm
  card in still air is a 50 C mean rise (plate convection and radiation from both faces). Mini-Circuits rates its
  amplifiers by the ground-lead temperature, 85 C for the PA, and ADI rates its RF chips at 85 C ambient. The card
  needs 2 m/s of air across it. A single line, watts over area times about 25 W/m2/K, would have said so at
  planning, when a lower PA supply or a spreader was still cheap. (CostasLink-FMC rev B, 2026-12-08)
- **Model the cover's heat transfer per case, not as one number.** A passive cover gives a lower h in still air (the
  lab, about 3.2 W/m^2K) than in prop wash (about 4.3). Two heater layouts accepted with one h = 4.0 for every case
  went from 1.4 C to 2.4-2.8 C of worst swing once each case had its own h. The pod also went over its heater budget.
  Derive h from the actual cover drawing (air gap, foam, walls, outside h) before accepting a heater layout, and redo
  the check whenever the cover changes. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Identify parts by function, never by position.** A model took a monitor switch for a channel's band switch and so
  lost a whole channel's critical parts. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **List every heat source,** and split a chip's power from its LDO's when they sit on different sides of the zone wall. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **The hot day is bounded by the zone's own heat.** The loops can only add heat, so regulation fails once
  self-heat x R(zone to air) exceeds the set point minus the air temperature. Budget the zone's self-heat against the
  hottest air you'll fly in, and keep non-critical heat outside. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Don't switch heat sources inside a regulated zone.** The loops hold their sensors, not the parts. Toggling a
  0.27 W chip moved nearby critical parts by about 1 C, and the zone took minutes to settle. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Before moving a timing part out of a zone, find which clock path it sits in.** A part that sets the output phase
  stays in. One that only moves data within a sampling eye may leave, if tempco x swing stays under a stated fraction
  of the unit interval. Remember that an eye scan that runs only on command can't re-centre in flight. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Input protection and mains

- **A fuse** (or PTC, or eFuse) on every input that can deliver more current than the
  board's copper and connectors survive. **Rate everything in series with it for the
  fuse's hold current, not the board's draw:** ECP5 build 31 put a 1 A / 0.5 W Schottky
  ahead of a 2 A-hold PTC, so a 1-2 A fault would have cooked the diode without
  tripping the fuse (both round-2 reviews). A 3 A SS34 in SMA replaced it.
- **Two supplies, two blocking elements.** A Schottky on the bench input keeps USB off
  the bench header; it does not keep the bench supply off USB's VBUS, which then
  back-feeds the laptop (ECP5 build 31; CopilotSDK round 2). Block each path: a P-FET
  on the USB path with its body diode pointing VBUS -> rail, gate pulled to ground
  (on) and lifted by the other supply's presence (off), as the Raspberry Pi Pico and
  Arduino do. It costs no drop on the main path; a second Schottky costs 0.35 V.
- **Trace a two-supply ORing in BOTH directions, with each FET's gate written out.**  A P-FET
  ideal diode with its gate grounded conducts both ways once the output rail is up: powered from
  the second input, it fed the rail back onto the first input's connector, which lifted the
  second FET's gate and turned it off, leaving the board on a body diode at 4.1 V.  The fix is
  one small N-FET (the first input's presence pulls the first FET's gate down; otherwise the
  second rail holds it up).  "Neither feeds the other" is a claim to derive, not to write.
  - An LM66100 that is "held off" by its CE still conducts from IN to OUT through its body diode: a 5 V antenna bias on the second input reached an antenna jack
    marked 3 V, in a circuit described as "held off otherwise". (DroneChirp-TXR, 2026-12-24, from the data sheet)
- **Put the fuse ahead of everything a student can reach.**  A PTC in the motor lead left
  the DRIVE probe loop, the driver's feedback and DRIVE OUT ahead of it, so a scope's ground
  clip on the DRIVE loop was a short that only the transistors limited (2.3 A, 28 W in one).
  Put it straight after the output stage's emitter resistors and take the feedback from
  behind it: the loop then corrects the PTC's 0.2-1.7 Ω, the motor gets exactly what the
  loop asks for, and the only unfused copper is the short run from the emitter resistors to
  the fuse, with no loop and no name.  The clamps and the snubber can stay at the
  transistors, ahead of it.  Ask of every probe loop: what does a ground clip here do?
  (Review round 1; Jason: "move the fuse".)  `check_circuit` asserts the set of parts ahead
  of the fuse, and that none is a TP or a connector. (PID motor board, 2026-10-24/26)
- **A PTC opens only above its trip current, and its own resistance is in the circuit.**
  Between hold and trip the data sheet promises nothing; the PID board's full-drive stall
  (0.61 A) sits between the 0.35 A part's 0.35 and 0.70 A, so "it opens a stall in seconds"
  was false (minutes, or never), and a smaller part does not cure it: the 0.30 A part's
  own 3 ohm pulls the stall current back below its 0.60 A trip.  Simulate the fault with
  the fuse's resistance range in the deck, read the typical time-current curve, and if a
  short can put a rail across the open fuse, take the higher voltage grade. (PID motor board, 2026-10-24/26)
- **Split rails with series reverse-supply diodes want a clamp from each rail to ground.**
  With one rail connected and the other open, the loads drag the open rail past ground and
  reverse-bias its electrolytic; a Schottky from each rail to ground, reverse-biased in use,
  holds it within 0.4 V.  The same part as the series diodes costs no order code. (PID motor board, 2026-10-24/26)
  - **Simulate the missing rail before adding them.**  The op-amp board (ceramic bypass only)
    with one rail open, a follower, IN+ over +/-12 V: the open rail floated from -1.7 to
    +8.7 V (or -12.7 to 0), each rail LED saw at most 5.2 V reversed through its 10 k, the
    other supply gave at most 14 mA.  With nothing polarised there was nothing for a clamp to
    save.  The one stress was an input driven far below a missing -15 V: 6.9 V of B-E reverse
    bias on the input pair, past the 2N3904's 6 V, which a rail clamp does not prevent (the
    input is outside the rail, not the rail outside ground).  The fix there is a line in the
    handbook: turn both rails on together.
- **A series diode's resistance at a few milliamps couples load current into anything
  referenced to that rail.**  On the PID board the motor's current through the -15 V
  diode (several ohms at 4 mA) moves the fader track's midpoint, which asks for more drive:
  with TARGET from a ground-referenced jack the loop rests at a volt of DRIVE, stuck in the
  friction.  A source referenced to the same rails (the knob) cancels it exactly. (PID motor board, 2026-10-24/26)
- **Hot-plugging a supply on a cable rings.** The cable's inductance and an all-ceramic
  input make an LC that rings to about twice the supply at contact (Linear Technology
  AN88): 12 V becomes 24 V or more. Damp it with a bulk electrolytic or polymer capacitor
  (its ESR is the damping), and clamp with a TVS above the working voltage.
  - **5 V from USB does it too, and small regulators are the part that minds.** Three TPS7A20 (6.5 V absolute maximum) on a
    bare VBUS saw 7.0 V at plug-in in SPICE. 0.47 ohm in series and 1 uF at the socket brought it to 5.0 V, for 0.13 V at
    full load. (BenchRF, 2026-12-23, simulated)
- **A regulator with a large output capacitor needs a way out when its input is shorted.** With VBUS shorted in SPICE the
  outputs stood 2.2 V above the inputs and up to 12 A flowed back. One Schottky diode before all the regulators cut the
  difference to 0.01 V. Simulate the collapse, not only the unplugging, which was harmless. (BenchRF, 2026-12-23, simulated)
- **Protect the input:**
  - reverse polarity: a P-MOSFET with its gate pulled to ground through a resistor and
    clamped by a zener, or an ideal-diode controller (a series Schottky wastes
    0.4 V × I);
  - overcurrent: a fuse or PTC that opens below what the copper and the connector
    survive, or an eFuse, which also limits inrush;
  - a TVS. A 12 V, 5 A brick can make a dropped paper clip across two pads hot enough
    to burn a finger.
- **An input switch that slows the inrush works its MOSFET in the linear region: check the switch-on current against
  the safe-operating-area diagram's DC line, at the highest input voltage.** (BenchPower, 2026-12-23) A gate
  capacitor sets it: I = C_bus x I_gate / C_gate. With 2.4 mF on a 12 V bus the first value, 22 nF, gave 5.9 A into a
  part that stands 1.1 A for 10 ms at 12 V, and 0.51 A for ever, though it is sold as a 1.4 mohm, 100 A part. 1 uF
  gives 0.13 A. Compute it with the bus at its largest and the gate current at its greatest, in the build.
  - **Clamp the gate to the source when that capacitor is large.** At power-off it holds the gate up while the source
    falls, past the 20 V the gate stands: a 12 V zener diode from gate to source, cathode at the gate.
  - **A bench supply's current limit for the first power-up must exceed the inrush,** or the bus never fills and a good
    board looks shorted.
- **Mains stays off the board:** a certified (UL/ETL-listed) external adapter. A board
  that touches mains needs the creepage and clearance of a safety standard (IEC
  62368-1), which no board here has had.
- **Budget the bench input from the supply's terminals to the rail, at full load.** ECP5-2ADC-2DAC's J601 is a 0.1"
  2-pin header, then an SS34 and a PTC: 5.00 V at the supply was 4.52 V at J601 through a BNC cable and thin wire,
  and 4.22 V on +5V, at 0.385 A with the FPGA unconfigured. Configured, it draws nearly twice that. Give a bench
  input a connector that takes real leads (a screw terminal, a barrel jack), an ideal-diode FET rather than a
  Schottky where the drop matters, and a rail window that the board's own drop fits inside. Tell the person at the
  bench to use short, thick leads straight to the input. (ECP5-2ADC-2DAC board A, 2026-11-16)
- **An eFuse with an output clamp is "not recommended" for joining two supplies**, by its own data sheet; the
  version with an overvoltage lockout is the one made for it. The sentence is in an application note near the end of the
  sheet. Search a data sheet's
  text for "not recommended", "must not" and "do not" before trusting a headline feature. (CostasLink-FMC, 2026-11-25)
- **Joining two supplies: use the eFuse maker's own figure, then read the footnotes around it.** Four things the
  figure did not show: the overvoltage lockout's thresholds are 9 % apart, so a lockout set just above the supply
  never releases; an unpowered part lets its open-drain "input good" pin sit as high as 1 V, which the other part
  reads as a command, so pull that line up from the supply it reports on and not from a logic rail; a reversed
  input is limited relative to the output bus, not to ground; and the current-monitor pin tolerates only 50 pF. (CostasLink-FMC, 2026-11-25)
  - **Work out where the lockout lets go, at the resistors' and the chip's worst corner, against the highest supply the label allows.** This board's
    lockout let go only below 13.3 to 14.3 V, with "11 to 15 V" on its label: a supply rings past the trip as it is plugged in, and 15 V then
    holds it out for good. One resistor moved the release to 15.2 to 16.3 V and the trip to 16.7 to 17.9 V. A gate computes it from the netlist now (`tools/jack_range.py`, 2026-12-24).
- **A protective clamp sets the highest input, not just the output.** A switch that clamps at 13.7 V must be fed
  under 13.3 V or it dissipates; if the bus above it may reach 15 V, take the unclamped version. (CostasLink-FMC, 2026-11-25)
- **Set a current limiter for faults, and measure the current for everything else.** A limit set at the standard's
  1 A would trip in normal use on a module that draws 0.9 A. Set it above the worst normal draw, report the
  measured current, and say in the documents that the module can exceed the standard's figure. (CostasLink-FMC, 2026-11-25)
- **Gate a part's supply and you must also gate whatever drives its inputs** (CostasLink-FMC rev B, 2026-12-01).
  The window comparators' 3.3 V was switched off with the carrier's VADJ, rightly (their LVDS outputs go into the
  FPGA's bank); the amplifiers driving their inputs through 22 ohm and the DACs holding their thresholds through
  100 ohm stayed on, about 18 mA each into input clamps rated for 10 mA. The power-state rules judged logic pins
  only, so a check that ran in eight states passed it. For every rail that can be off while another is on, list each
  analog source on the on side that reaches a pin on the off side, and the current its series resistance allows.
  - **A converter that is disabled counts as off, and its bus pins with it.** The TPS55288 rates SCL and SDA at its own
    VCC + 0.3 V, and VCC is made inside, only while it is enabled: four of them, off by default, could have held two
    I2C buses down. A 2N7002 in each line, gate on that converter's VCC, source at the converter, lets go of the bus by
    itself. (BenchPower, found by a reviewing agent from the netlist, 2026-12-23)
- **An interlock on a depletion-mode stage must wait for the gate, not only for the negative rail.** The drain switch opened as soon as -4 V
  was there, but the op amp that drives the gate had only just got its supply: 2.6 mJ in the stage, worst when the rail was
  still at -2.2 V from the last time. 1 uF on the switch's gate node (10 ms late) made it zero. Simulate switch-on from
  every state the negative rail can be left in, from the netlist, with the thresholds at both ends. (a private radar receiver board, 2026-12-23)
- **And at switch-off the gate's supplies must outlive the drain.** One enable took away the drain switch and the gate amplifier's rails together: they were gone in
  0.5 ms, the drain took 2 ms to empty, and the gate rose to 0 V in between. The author had simulated it, saw 0.1 mJ and passed it; a reviewing model held it against the
  maker's bias-down order, and a slower enable (a blank FPGA, only the pull-down at work) turned out to give 12 mJ. The cure is three parts at each regulator's enable, a Schottky
  diode from the common enable, 1 uF and 22 k, which hold it on for 8 to 25 ms while the drain switch opens at once. **Make the maker's sequence the pass or fail of the
  simulation, not the heat in a square-law model.** (a private radar receiver board, Kimi K3.1 Pro's review, 2026-12-23)
- **To lower a running supply's limit, tell the converter first and the monitor's trip after the current has come down.**
  The trip acts in a millisecond, the converter's loop in several: set together, a healthy load trips when its limit is
  lowered. A bench table run against the simulated board found it. (BenchPower, 2026-12-23)
- **On an RP2350A the four ADC pins (GPIO26 to 29) are not fault tolerant; the others are.** A debug UART on 28 and 29 through
  100 ohm gave a cable at 5 V a way into an unpowered board (IOVDD + 0.5 V is their limit, data sheet 14.8.2.1 and 14.9.1).
  Give sockets the other pins, or put 4.7 k in series. BenchPower's `gen/build_model.py` now knows which pins have a diode.
  (BenchPower, GPT-6.3 Astra's review, 2026-12-23)
- **Buffer a cable to a separately powered board with a hot-swap I2C buffer** (TCA4307) enabled by the far board's own
  3.3 V. Nothing back-feeds an unpowered device, and a stuck bus recovers. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **When two supplies are OR'ed and the stronger one can vanish, cap the load at what the weaker one can carry while
  both are attached.** Raising the heaters to 9 W on drone power would have put 3.4 A on a 3 A USB-C source for the
  limiter's first cycle, if the drone input dropped on the bench. With USB attached the cap is 7 W (3.0 A at worst);
  on the drone alone it is 9 W. Test the transition from the both-attached state, the one that actually happens. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Drop a supply for LEDs with a silicon diode, not a Schottky, when the drop is there to protect them.** WS2812B-2020 LEDs are rated to 5.3 V
  and a USB-C source may give 5.5 V. The worst case is with every LED dark, at microamps, where a Schottky drops next to nothing; an M7 still
  drops about 0.3 V (an estimate from the diode law; the sheet gives 1.1 V at 1 A). It also lowers the first LED's input threshold (0.55 VDD), which 3.3 V
  logic needs. The circuit model refused the Schottky once a supply behind a diode had a smallest drop as well as a largest. (BenchRF, 2026-12-23)
- **A second source on a buck's output can stop the buck from starting.** A converter with a bootstrap capacitor and a diode
  as its low side charges that capacitor only while its switch pin is low. USB through a Schottky held the 6 V rail, and
  through the inductor the switch pin, at 4.4 V: with USB plugged in first, or after an input dip, the main supply may never
  start. Take the second source off the rail with a P-FET that the input's own voltage turns off, below the converter's start
  threshold, and give the rail a bleed. (a private radar receiver board, 2026-12-23)

- **A USB device with its own supply must know whether the host's port is on.** With the board powered from its input and the
  PC off, an FT2232H still pulls D+ up to 3.3 V, into a dead port. How to tell it differs from chip to chip, so read that
  chip's own self-powered circuit: the FT232R's takes a divider from VBUS to RESET#; the FT2232H's takes VBUS to PWRSAV#
  (pin 59, 5 V tolerant) with the self-powered option set in its EEPROM. A divider on the FT2232H's RESET# also works, but
  that pin stands only VCCIO + 0.5 V, and VBUS is there milliseconds before VCCIO: add a Schottky diode from the pin to
  VCCIO. (a private radar receiver board; the first fix had the divider without the diode, and the second half of the same
  review caught it, 2026-12-23)
- **Work out what a P-FET on the USB path does at plug-in.** With its gate simply pulled to ground it put 66 uF on the port at
  once: 5.8 A in simulation. USB 2.0 allows 10 uF. 100 nF from gate to source, against the pull-down that is there, makes it
  0.54 A over about 3 ms. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **A supply pin that draws milliamps should take the battery as it is; do not name it by a voltage the other board must
  make.** A radar head's interface had "12 V, 10.5 to 13 V" on one pin, for a 9 V regulator drawing 5 mA. The owner's supply
  is a 4S to 6S pack, 12.0 to 25.2 V: a linear regulator cannot make 12 V from 12 V, so the pin as written would have cost
  the other board a step-up converter beside a receiver. Made to take 10.5 to 26 V instead: 100 ohm in series, then the
  suppressor (26 V stand-off), then 50 V capacitors, then a regulator good to 35 V. The resistor goes before the suppressor so
  that it, not the suppressor, takes a ringing lead; it drops 0.5 V, filters the motor controllers' ripple with the
  capacitors, and is the fuse if the pack is reversed. Rate the capacitors at the full pack (1.9 x 26 V here), and
  remember what bias does to them: 4.7 uF at 50 V was chosen to leave the 2.2 uF the regulator asks at 25 V (an estimate).
  Ask "what does the user plug in?" before writing any supply's range. (DroneSAR-C, 2026-12-24; computed, nothing built)

## Fail-safe enables and cut-offs

- **Every line that turns power on needs a resistor that holds it off with its driver blank.** On DroneChirp the four
  heater set lines ran from MCU pins straight to gate inputs. With the MCU unprogrammed (as JLCPCB ships it), in
  reset or halted by a debugger, a floating input could turn a heater loop fully on, and the over-temperature limit
  was written by the same firmware. Two reviews and the schematic's own note had passed it. For each enable, ask
  what it does with the MCU blank and the FPGA unconfigured, and check the netlist, not the note. (DroneChirp, 2026-11-26)
  - **A blank MCU isn't high-impedance: it runs its ROM bootloader.** A blank STM32G0 does, and the bootloader's UART
    TX (PA9) idles high, so two of those lines would be driven on, where a pull-down does nothing. Read the
    bootloader's pin table (ST's AN2606) before giving any of its pins a power-enabling job.
  - **Arm power from a pin the firmware must raise:** feed the interlock's pull-up from an MCU pin with a pull-down,
    so blank, reset or bootloader all mean off.
- **List what a heater's over-temperature cut-off actually stops, failure by failure.** It acts through the zone's
  sensors and the heaters' gates, so it can miss the failures that matter (DroneChirp, 2026-12-01; plate model):
  - **A pass device stuck at half supply:** the zone's sensors never reached the trip level for two of four groups on
    each board, so the junction sat at its fault value for good. Give that case its own Tj line (under the part's
    maximum, the margin reported), and a firmware trip: measured current over the command for 2 s disarms.
  - **A shorted pass device:** gating the set point does nothing, and a fuse can't tell the short from full heat
    (1.3-1.4 x full scale). On a 40 C day it took the zone's 85 C-rated parts 10-25 C over. Only a switch on the
    heater feed, opened by the arm line the over-temperature alert pulls, ends it.
  - **Count that switch's on-resistance in the low-corner heater budget:** on the pod each 25 mohm cost about 0.4 C
    of the set point's cold-end window.
- **Trace every path from a switched rail back to its own enable.** An interlock's diode and 10k from the switched 3.3 V rail
  to the enable line made 1.5 V against the line's 10k pull-down, and the regulators need under 0.4 V to switch off: once
  on, the rail kept itself on when the FPGA let go. Size the pull-down against everything that can pull up (1k here), and
  work it out for "was on, controller gone", not only for a cold start. (a private radar receiver board, 2026-12-23)
- **Pull-ups that hang on a power-good load it: work out its level with every branch pulled low.** Two hub resets, each
  through 10 k from a power-good that itself had 10 k to 3.3 V, dragged it to 1.66 V when firmware held both hubs in reset,
  under the 2.0 V that the two other hubs' resets need. The same resistors at 47 k leave 2.2 V. (BenchPower, GPT-6.3 Astra's review, 2026-12-23)
- **A TVS diode's stand-off voltage is not what it lets through.** An SMF20A stands 20 V, conducts from 22 V and lets 32 V pass
  at its rated surge; behind it were a fuse good for 28 V and a converter good for 25. Write down the clamping voltage beside
  the absolute maximum of what it protects, and say which events it is for. (BenchPower, the same review, 2026-12-23)
  **That clamping voltage belongs to the rated peak current, and a resistor before the diode changes the sum.** An
  SMAJ26A clamps at 42.1 V at 9.5 A and breaks down at 31.9 V at most at 1 mA: 1.07 V for each ampere between. Behind
  100 ohm a lead that rings to twice a 6S pack (50.4 V) sends 0.18 A: 32.1 V at a regulator good for 36 V, which a
  reviewer had compared with the 42.1 V. The claim was true and unproved: it cited a distributor's listing. Put the
  diode's own data sheet on file, write the sum where the claim stands, and mark what the sheet does not give (no
  temperature coefficient: 6 % was taken for 85 C, 34.0 V). (DroneSAR, Kimi K3.1 Pro's review, 2026-12-24; computed,
  not tried)
