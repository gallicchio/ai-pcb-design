# Power integrity, DC drop and thermal models

Models of the supplies' copper and of the heat, and what to hold them against before believing them.

## Power integrity and DC drop models

- **A PDN model that finds each pad's ground via by distance hides island ground pads** (DroneChirp-TXR RC3,
  2026-12-11). A 100 pF decoupler's GND pad sat inside a heater drain pour with no way to ground, so it was an
  island that decoupled nothing. The PDN tool took the nearest ground via by distance, not by connectivity, so it
  modelled the pad as 0.18 nH from ground on every board.
  - Gate ground connectivity on its own: KiCad's nets in pieces, GND included, must be 0.
  - Never let a PDN curve stand in for that gate.
- **Before trusting a DC model's drops, check that its copper islands match KiCad's for every rail net.** Four joint
  bugs made loads look unjoined (DroneChirp, 2026-11-26):
  - overlapping track ends;
  - tees at an end shared by two stubs;
  - a pad touched by a passing track, tested against its inscribed circle rather than its polygon;
  - a track's end cap lying over a second pad.
- **Judge current density over the length in which copper spreads its heat, not at one point.** Over a ground plane 0.2 mm below, 35 um of copper
  evens out over about 3 mm: the root of 385 W/mK x 35 um x 0.2 mm / 0.3 W/mK. A limit on the heat in any 3 x 3 mm (3.4 mW/mm2 there) passes the
  harmless neck at a chip's pin and finds the long one; the peak at a pin shows only how fine the grid is. In a thinner foil the same heat allows only
  the root of the thickness ratio in amperes per millimetre of width: 0.66 for 15 um against 35, not 0.43. (a private radio project, 2026-12-30;
  computed)
- **In a grid solver, join a via to all squares under its wall.** Joined to one square, each via adds some 0.4 milliohm on 15 um foil that is not
  there (estimated from the spreading resistance of one square), and the answer changes with the grid. Then solve on two grids, as the [rule on copper
  paths](../power/power.md#decoupling-and-rail-impedance) asks. (a private radio project, 2026-12-30; computed at 0.10 and 0.07 mm)

## Thermal models

- **Take a thermal model's copper from the routed board, not from fixed tables.** The ECP5's model gave the cold slot's
  bridges fixed copper fractions (lines and In1 only). The zone's GND pours had spilled onto the bridges on F and B
  (about 60 % on the centre bridge), and as routed the timing drift rose from 3.49 to 4.41 ps against a 4.6 ps gate.
  On the pod the fills covered 50-85 % of F, In2 and B on every bridge. As laid, its drift was 10.43 ps, 2.3 times
  the gate; its first release candidate had been accepted at 4.00 ps on the tables. (DroneChirp-TXR, 2026-11-22)
  - Put no-fill rule areas on F and B over every thermal bridge, keeping the tracks.
  - Keep crossing signals on the layers next to the plane that stays whole across the bridge.
  - Extract each bridge's per-layer copper fraction from the board before judging thermal.
- **Take every part that crosses a thermal model's insulated boundary from the placement, not from memory.** A heated zone's plate model had
  the four jacks at the board's end and not the two antenna jacks that stand inside the zone with their plugs in the wind. An audit with its
  own model, built from the placement file, found them: each an estimated 0.028 W/K at 10 m/s. With them the zone needed 9.9 W of the 9 W it
  has, and the timing drift went from 3.5 ps to 4.4-5.8 ps against a 4.6 ps limit. A foam sleeve on each plug cures it, with no copper.
  (DroneChirp-ECP5, audit of 2026-12-28; computed, the loss an estimate)
  - A check that would have caught it: list every footprint inside the zone's outline that reaches the cover's wall or the open air, and fail
    if the model has no loss for one.
  - The same audit found that the cover's side walls and the sun on a dark roof were in no case of the model. Write the list of what the model
    leaves out where its results are quoted.
- **Hold the watts that a thermal model places against the watts that the supply budget takes in, and stop when they differ.** Of 15.9 W drawn, 0.9 had no place on the plate: loads
  that the current budget knew as "pending" and the heat table did not, and the losses of the second supply's path. The gate passed a direction of the fan (along the card, 3 m/s)
  that puts an amplifier's lead at 86 to 91 C of 85. `sim/thermal.py` checks the balance now, and the gate runs once for each supply that can feed the board.
  (CostasLink-FMC rev C, GPT-6.3 Astra's review, 2026-12-31; simulated)
- **Compute a heat plate at its drawn shape before a design leans on it.** A plate against a radar head's bare back, guessed at 0.30 W/K, gave its amplifier 128 C. Drawn (2 mm aluminium, a 1 mm pad, what the
  connector and the jacks leave free, one wing in the air) it is 0.13 W/K and 148 C, against a limit of 170, and a part at the top of its data sheet's current passes the limit again. Solve plate, pad and board as sheets on
  one grid (2 s). It also said what helps: air through the gap 10 degrees, fins 8, a bigger wing 1 or 2. (DroneSAR, 2026-12-24, `sim/plate.py`; computed, not measured)
  Where the path rests on grease, ask of each hot part what presses it on the metal, and how far away that screw is. (a private radio project, 2026-12-30; from the drawing)
- **Hold a thermal model to the maker's figure for the maker's own board before believing it for yours.** Model TI's evaluation board with the same code and compare
  its junction-to-air resistance with the data sheet's (29 against 30 K/W); two errors of the first version, heat fed into signal pads and
  a loss remembered instead of read, showed at once (BenchPower `sim/thermal.py`, 2026-12-23).
- **Take an amplifier's heat from its efficiency curve at the power it will send, and run the model for the stack as it flies.**
  A linear 1 W amplifier (QPA9501) was modelled at one estimated current. Its efficiency curve gives 0.35 A with nothing sent,
  0.50 A at 100 mW and 0.66 A at 250 mW: 1.75, 2.3 and 2.8 W of heat, so the plan's "back it off for the sake of heat" was
  wrong. The model had also blown air on both faces of a board that flies with another board 11 mm under it: 156 C became
  186 C with air on the top face only, against a limit of 170, and a part at the top of its current range did the same by
  itself. With the amplifier asleep the board still made 5 W and settled at 83 C in still air. Cases a model prints, each
  with the limit it must meet: every power setting, the maker's worst current, each face with and without air, the hot part
  off and all else on. (DroneSAR-C `sim/thermal.py`, review of 2026-12-24; a model, nothing built)
  **An efficiency read near full power must not be carried down.** One amplifier's current went with its output to the power 0.7 near the top and with the
  square root lower down; at 6 dB less, the supply power had been put 5 to 8 % too low. Let the script refuse a law that beats an ideal class B stage
  there. And take each part's heat from the same circuit solution that gave its loss, or two pages contradict each other. (a private radio project, 2026-12-30; from the
  maker's measured curve)
  A converter's curve has its own end: drawn down to 0 % at no load, it means 15 W of loss for any small load. Below a tenth of the load use the
  sheet's no-load current. (a private radio project, 2026-12-30; computed)
  **Ask how the maker defines his efficiency, and where he measured it.** Power-added efficiency is (output - drive) / supply power, so the heat is
  (output - drive) x (1/efficiency - 1): not output x (1/efficiency - 1), and not that plus the drive. And a maker's figure held at his board's
  connector, behind 0.1 to 0.2 dB of its own copper and coils, while the design used it at the drain with its own losses counted apart. Together 1 to
  3 W of 28, or 6 to 18 K in the transistor. Write one function and let every script call it. (a private radio project, 2026-12-31; application notes,
  found by asking why a search never came below 28 W)
- **A temperature sensor beside a hot part does not have its temperature: solve the heat of the laid-out board before fixing a trip.** A thermometer
  beside a 25 W transistor read 12 to 15 K less than the part's pad and 139 K less than its channel: a trip at 95 C would have let the channel reach 236 C
  of 225. On another board the sensor warmed by three quarters of what the amplifier's pad does. Make the check from the trip's upper tolerance and that
  solution, and plant the old resistor in it. (a private radio project, 2026-12-30; conduction solve, 0.5 mm cells)
- **To keep a spot that no sensor touches below its limit, use its difference from the nearest sensor, in kelvin for each watt, not its height above
  the air.** An amplifier's pad stood 94 to 132 K above still air, depending on how much heat the air was assumed to take. Its distance from a
  thermometer 7 mm away was 27.7 to 28.5 K in the same three cases, because a few millimetres of copper make it and not the air. A limit built on the
  distance needs neither the air's temperature nor the case. On a metal plate the distance was smaller (19 K), which errs to the safe side. (a private
  radio project, 2026-12-31; computed with four sheets of copper cells)
  The kelvin for each watt belong to the copper and the solder under the part: when holes were moved in that land, 28.1 K became 31.6 with the same
  heat. Compute it again after every change there, and tell the program that uses it. (a private radio project, 2026-12-31; computed)
  **The watts belong to the part that is soldered in.** Until the last day of 2026 this rule gave the distance in kelvin alone, and a program kept
  31.6 K as a constant. That is right for a typical amplifier, and for [the worst good one](../power/fuses-and-limits.md#limits-beside-limits) it is
  55.4 K. Publish 11.1 K/W (10.9 to 11.2 as the air changes), and let the program multiply it by the volts and amperes that the board measures. (a
  private radio project, 2026-12-31; computed)
- **If a thermal model gives only the settled state, give its cells a heat capacity and compute the time as well; then test the control with times ten
  times off.** The same copper cells with 3.45 J/(cm³ K) for copper and 2.0 for laminate said that a board needs two minutes and a spot on it half a
  second. The control that keeps the spot cool passed from 2.5 times faster to 3 times slower. That range, and not the computed value, is what the
  bench must confirm. (a private radio project, 2026-12-31; computed)
  **"Whole heat resistance times the mass's heat capacity" is not the time constant.** For a transistor on a copper slug it was five times too long,
  because most of the resistance lies behind the mass. Solved over time, half of the rise came in 0.06 s and not in 0.3, and a burst of 500 ms ended
  at 226 °C and not at 220. The matrix of the settled state, with a store in each cell, takes a minute. (a private radio project, 2026-12-31; computed
  in implicit steps)
- **A margin smaller than the error of the computation is no margin: put the sensitivities beside it, and buy margin where one unit buys most.** 0.4 K
  under the limit of a transistor's channel had read like "met". Beside it stand 1.0 K for each kelvin of the plate, 2 K for the plate's thermometer,
  1.6 K for each percent of heat, 2.6 to 2.8 K for each 0.1 K/W and 1.8 K for a quarter of a decibel. (a private radio project, 2026-12-31; computed)
  The same table says which lever to pull:
  - the plate's limit one kelvin lower buys one kelvin, and silences the unit in the weather it is built for;
  - a burst 40 ms shorter buys half a kelvin, and forbids the longest packet;
  - one decibel less on the hottest channels buys 11 K. Up to 0.9 dB less on 30 of 125 channels gave 9 K and cost nothing on the others. Only a table
    of levels by channel makes such a cure possible.
  Ask the reviewer of a thin margin for these sensitivities, and choose after they are there. A coordinating session had recommended the plate's limit
  before. (a private radio project, 2026-12-31)
  **The same for an assumed figure: put its weight beside the result.** A box was to bear its planned share of sending in air of up to 40 °C, and "up
  to 40 °C" came out. With one watt per m² and degree less in the assumed heat transfer it is 38. So the answer is "just, and not proven". (a private
  radio project, 2026-12-31; computed)
- **Look at every part on the heat path, not only the hottest: two on one plate can need opposite rules.** A rule on sending time was made for a 16 W
  transistor. The small amplifier ahead of it, whose limit stood in no table, came to its own, lower limit first. Of the transistor's rise 130 of 156
  K arise inside the chip within a moment, so only less power helps it. The small one works in class A, takes the same current at any level and has a
  long way to the plate, so only less time or a cooler plate helps. Compute each row of such a rule for both. (a private radio project, 2026-12-31;
  computed over time)
  **Put the thermometer's error inside that table, not into a margin.** Its 2 K had been counted as a cost to the margin. The transistor had one to
  pay with, 11 K, and the small amplifier has 0.2. (a private radio project, 2026-12-31; computed, the error from the data sheet)
- **When a limit falls with temperature and the temperature rises with use, publish the point where the two meet, not a limit.** A table allows less
  sending time the warmer a plate is, and sending warms the plate. "31 % at 60 °C" looked like one number and hid that somebody had picked a row. The
  share is where the table's staircase crosses the box's own line, temperature against time, and there is one for each temperature of the air. (a
  private radio project, 2026-12-31; computed)
  **That share is a mean, and only a program that goes to and fro between the two neighbouring rows gets it.** One that stays in the lower row sends
  15 % of the time where the mean says 23. Give both figures. (a private radio project, 2026-12-31; computed)
- **One heat solution with the source at the thermometer answers for every hot part.** The rise at a thermometer from watts at a place equals the rise at
  that place from the same watts at the thermometer. (a private radio project, 2026-12-30; computed)
- **Solve a box's wall as a sheet, not the box as one lump.** As a lump one box stood at 60 C; the skin on a grid gave 65 to 70 C behind the
  amplifier. Nor does the sun add to one wall what it adds to the mean, for it shines on the lid: in the shade the mean fell by 9 C and the wall
  behind the amplifiers by 7, and the first number had been given to others as the second. (a private radio project, 2026-12-30; computed)
  **Interpolate every cell and then take the hottest, not the other way round.** The hottest spot wanders over the wall with the load. A straight line
  between the hottest values of "nothing sent" and "half of the time" made the plate up to 0.5 °C too warm, 22 % of sending and not 23. It showed
  because two programs compute the same case and a check compares them. (a private radio project, 2026-12-31; computed)
- **Compute a sun shade; "without sun" is not "with a shade".** A box of 5 W per degree held its wall at 60 C with 33 % sending in the sun and 62 %
  without sun, and a page promised the second for a shade. Computed as a sheet, warm in the sun, with air rising behind it, the shade also takes away
  a quarter of what the wall gives off: 50 %. The gap matters up to 15 mm and not beyond, and a bare inner face helps the sunny wall and hurts the
  others. Search the sun's worst direction as well (78 there): 15 degrees up and 30 to the side was worse for that box than straight on its lid, 30 %
  and not 33. (a private radio project, 2026-12-30; computed)
- **Fins need the gap that their height asks for.** At 445 mm tall and 20 C warmer than the air the best gap is about 12 mm; with 8 mm the finned wall
  came out worse than the plain sheet. (Bar-Cohen and Rohsenow's equation, radiation left out; a private radio project, 2026-12-30; computed)
- **Before choosing a cure for heat, ask at which step the degrees are lost.** A fan inside a box and straps to its other walls gain 0.2 °C, because
  the loss lies between the wall and the air outside. Fins there gain 4.7. (a private radio project, 2026-12-31; computed)
