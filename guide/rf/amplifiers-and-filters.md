# Power amplifiers and lumped filters

The output match of an amplifier, its stability and its heat, and filters made of coils and capacitors: choosing their values, their switches and their copper.

## Amplifiers: output match, stability and heat

- **Design the output match and the filters behind it together, for the least heat at the power that is used,** not for saturated power. (a private
  radio project, 2026-12-30; simulated)
  **Two networks that load each other are chosen in one search, not in turns.** Taking turns, the output network for the filters as they are and then
  filters for that network, came to rest at a cost of 78. Proposing a change of the network and judging it by what the filters can do after they have
  been fitted again came to 56 in the same hour. To make that quick, cut the circuit at one node, reduce each side once to the gaps of its parts, and
  let the search look at neighbouring stocked values only: 2,700 networks in 23 minutes on one core. (a private radio project, 2026-12-31; computed)
- **The choke that feeds a drain is a part of the match: put its value into the search.** 169 nH, "large enough", left the transistor's own 3.5 pF
  alone. 90 nH in the same body took part of that capacitance away, and half a watt of heat with it at 300 to 600 MHz. (a private radio project,
  2026-12-31; computed on solved copper)
- **A maker's load-pull figures may be simulated: compare them with its measured boards, and derate.** One transistor's were 0.6 to 1.6 dB too high in
  power and up to 1.37 times in efficiency. (a private radio project, 2026-12-30; computed)
- **Bound an optimiser to the load contours that were measured, and count the points outside.** It will use data beyond the measured range if it is
  allowed to. (a private radio project, 2026-12-30; simulated)
- **Judge stability at the transistor, with its networks attached, and from 10 MHz.** A low-noise amplifier could have oscillated below 200 MHz with a
  bad antenna: a stability factor of 0.81, where it must be above 1. A resistor of 51 ohm at the end of its supply coil, which only low frequencies
  see, brought it to 1.22. (a private radio project, 2026-12-30; simulated)
- **A zener diode that guards a gate goes behind the RF resistor, not at the gate:** its capacitance would sit on the signal. (a private radio
  project, 2026-12-30; simulated)
- **Compute the heat path under a power transistor before choosing the stack-up.** From a pad of 3.4 x 4 mm to the plate under the board:
  - 56 plated holes of 0.3 mm through 1.6 mm: 4.4 C/W; through 0.8 mm: 3.0. Filling the holes with paste changes little, since the plating carries the
    heat.
  - A copper slug in a plated slot: 0.94. The slot has round ends and must be longer than the hot pad: 1.4 to 1.8 C/W became 0.92. Cut the slug's stem
    to the measured thickness of the boards that arrive, and ask the fab about plating a slot of that size (3.8 x 5.6 mm) first.
  (a private radio project, 2026-12-30; conduction solves, not built)
  Heat flows badly sideways in 35 um of copper. Twelve more holes in a second row just outside an amplifier's land brought 0.4 K, and two more inside
  the land brought the same. (a private radio project, 2026-12-31; computed)
- **Without a signal an amplifier can get hotter than with one.** 4.0 W stay in one while it is on and idle, and 2.9 W while it sends 0.5 W: what
  leaves as a signal does not heat. A bare board in still air of 25 °C uses up its pad's margin in 4 s. A bench command that switches such an
  amplifier on takes its time limit from the thermometer and not from a fixed number. (a private radio project, 2026-12-31; simulated)
  With the worst good part of that type it is 5.44 W idle and 5.05 while it sends. A plan for the first power-up had begun by feeding it without a
  signal on a bare board, as the harmless start. It is fed on a cool metal plate only, now. (a private radio project, 2026-12-31; computed)
  **Power that leaves does not heat, but only if it leaves.** A packet at full output carries 1.1 W away from the part. Bursts of a signal with high
  peaks carry 0.4 W on average, so 3.6 W stay and not 2.9: a quarter more heat than had been reckoned. (a private radio project, 2026-12-31;
  simulated)
  **So a permitted share of the time belongs to one strength of signal: name it in the row.** A table said which share a pad bears "while sending" and
  meant full power. By that table three slots warmed the pad to 60 °C; the simulated program, with its weaker bursts, came to 70. (a private radio
  project, 2026-12-31; computed and simulated)
- **A chip load's 20 W is a promise about its lower face, not about the board.** The data sheet's 20 W hold up to 100 C at the mounting face. On 18 vias
  through 1.6 mm that face passes the limit at a few watts; on a copper slug it holds 16 W. Solve the heat path before believing the number in the part's
  name. (a private radio project, 2026-12-30; conduction solve)
- **Ask of every amplifier what it does into the antenna's worst mismatch at any phase, and whether its sheet says.** Many do not. What can be computed:
  how much the losses in between hide (2 dB each way turn a VSWR of 2.8 into 1.9), whether the supply power alone stays inside the heat limit, and
  whether the reflected-power trip parts the worst antenna from an open jack with room for its own spread ([fuses and
  limits](../power/fuses-and-limits.md#limits-beside-limits)). (a private radio project, 2026-12-30; computed)
  **State the voltage and current in the filters for full reflection as well, not only for the ratio at which the trip should act.** One board's page
  gave 212 V and 2.9 A at a VSWR of 3, against parts rated 250 V and 4 A. With everything reflected the same power gives about 340 V and more than 4 A
  until the trip acts. If that lasts a microsecond it may do no harm; the page has to say so, and that it rests on the trip. (a private radio project,
  2026-12-31; scaled from the solved case, in review)
  Solved, and no longer scaled, the open jack gave 327 V in the filters, and 130 V at a switch that bears 120. Compute the full reflection at every
  angle, once with a source that does not give way and once with the amplifier's swing limited by its supply (then the worst capacitor sees 240 of its
  250 V). Take each channel over its whole width, with the filter that it really uses: on one that lies across the edge of two bands the middle gave
  130 V and the worst edge 137. (a private radio project, 2026-12-31; nodal solver)
  **Halve the step of that angle until nothing moves, separately for each picture of the source.** With a 50 ohm source 48 angles came within 0.1 V of
  what 720 angles give. With the transistor as a current source the peaks are some two degrees wide: 36 angles missed up to 0.4 dB, and the top level
  fell at six frequencies. A curve that should be smooth and looks like a staircase is the sign. (a private radio project, 2026-12-31; computed)
- **An output that levels off does not mean that the stress does: plot both against the drive.** Into 50 ohm 2 dB more drive gave 0.4 dB more output.
  Behind an open jack the same 2 dB put 16 V on top of 141, because the transistor's current goes on growing. State such a limit for the drive: near
  the amplifier's end 0.1 dB of output are half a decibel of drive. (a private radio project, 2026-12-31; the board's own model)
- **Say of each limit whether it binds the average or the peak.** Heat binds the average, a breakdown voltage the peak. One number for both would have
  held a signal with 8 dB of peaks down by 8 dB on the 30 channels that only heat limits, for nothing. Publish two columns. (a private radio project,
  2026-12-31; computed, after a question from the author of the program that sends)
  A peak's shortness is no excuse where the limit is a breakdown voltage; read whether the sheet gives a time. One GaN switch's sheet gives its peak
  power for 10 us at 1 %, and its voltage for no time at all (TS8541L, pages 5 and 30). (a private radio project, 2026-12-31; read)

## Lumped filter design and layout

- **A switch behind an antenna has three power limits: with both supplies, with one, with none; and the sheet gives them at 2 GHz.** An ADRF5019 stands 35, 27 and 23 dBm; at 9.4 GHz its curve takes 3 dB off, so keeping
  only +3.3 V alive in standby bought 1 dB, and an always-on -2.5 V from a charge pump 9. Ask what shines on the antenna while the radio sleeps. (a private radar receiver board, 2026-12-29)
- **A switch that must have no direct voltage on its contacts needs a coil to ground, not a resistor, when a supply step can come through the coupling
  capacitor.** When an amplifier's 11.3 V is switched on, 10 nF and 10 k hold 11 V on the switch for 0.1 ms; 330 nH let it fall to 2.6 V within part
  of a microsecond. The coil costs 0.02 to 0.06 dB from 300 to 1300 MHz, its land and branch counted. Look for every line that lies between a
  capacitor on a supply above the switch's own and a filter whose sheet promises no direct path. (PE42421; a private radio project, 2026-12-31;
  computed)
- **Ask what a switch bears while it turns: its sheet may give a figure only for standing still.** A bench test was to show how fast an amplifier
  settles, with the signal standing at full level and the amplifier's supply pulsed. The switch behind the amplifier turns with that supply, so it
  would have turned under power. Its sheet says 34.5 dBm at any time and nothing about turning (PE42421). Count the voltage of a wholly reflected
  wave, twice the forward one. With 10 dBm from the source the switch sees at most 27 dBm and the voltage of 33; with 18 dBm it would have been 37. (a
  private radio project, 2026-12-31; computed from the sheets' limits)
- **Make a multi-throw switch pair's geometry do the decoding.** (DroneChirp-TXR, 2026-11-22)
  - Two SP4Ts face each other across a filter bank, one turned 180 degrees from the other. Each row then meets the
    second switch on the throw whose code is the bitwise inverse of the first's (ADRF5040: RF1<->RF4, RF2<->RF3).
  - One dual inverter decodes it.
  - Draw the throws on the sheet in the board's row order, using a second symbol drawing of the same part, so the sheet's
    rows match the board's.
  - Two equal switches whose pins run in the same turning direction cannot be joined by their n lines on one layer. Either one line crosses (a 50 ohm
    line through two vias), or one control bit is inverted (there a transistor and two resistors). Look at it while the parts are chosen. (a private
    radio project, 2026-12-30)
  - Then walk through all codes on the netlist: both switches must name the same filter for each. (a private radio project, 2026-12-30; netlist check)
- **A filter switched between bands has to be refitted with the switch in it.** (DroneChirp-TXR, 2026-11-22)
  - The high-band ladder fitted alone lost 5.1 dB in band once two PE4259s and 2-3 mm of line sat in the cascade.
  - Refitting nine values brought it back to 3.2 dB.
  - The switches' measured S-parameters showed the idle port is a 6 ohm short to ground, not an open, which changed the
    predicted leak around the idle path.
- **A narrow stop band inside a wide pass band needs a tapped resonator:** a coupling capacitor into an L-C tank to
  ground. A plain series L-C needs 0.4 pF, whose +-0.05 pF moves the zero 5-6 %; the tapped form keeps the
  capacitors at 1-3 pF and the zero within +-1.7 %. (DroneChirp-TXR, 2026-11-22)
- **Real coils and capacitors stop filtering above their resonance: look at the fifth harmonic, not only the second.** Band filters of 5 mm air coils
  and 0805 capacitors came back to 4 dB of rejection there. One low-pass common to all bands, merged with the amplifier's output match, cures it. (a
  private radio project, 2026-12-30; simulated)
- **Parts within +-5 % act like a band shifted by +-5 %: leave that much at both edges.** Then run a hundred random boards: on the worst one a second
  harmonic was at -59 dBc against a goal of -62. (a private radio project, 2026-12-30; simulated)
- **Choose coils that two makers build to one outline, and use two side by side where the network needs a value that only one makes.** One outline had
  5, 8, 12.5 and 18.5 nH from both; 2.5 and 4 nH are two of 5 and two of 8 in parallel, which also share the current. Then check that they are drawn
  in parallel: see [compare the drawn circuit with the circuit that was
  simulated](../schematic/checks-and-resting-levels.md#pin-checks-and-netlist-walks). (a private radio project, 2026-12-30; outline drawings compared)
- **A ladder of resonators hanging off a row needs its sides tracked.** Track where each side of the row is free
  again, stack a resonator's tank under its branch, and alternate sides junction by junction. A one-sided row of nine
  stacked resonators ran 35 mm; alternating sides brought it to about 25 mm. (DroneChirp-TXR, 2026-11-22)
- **Never leave an RF filter's shunt arms to the autorouter.** DroneChirp-TXR's post-layout extraction (sim/PATH_MODEL.md)
  found the router had joined the L-band and broadband rows' arms to their nodes through 8-11 mm of 0.15 mm track,
  some by B.Cu and two vias. That added 3-6 nH to arms of 1.5-4 nH, put -40 dB holes in the pass band and moved the
  GNSS notch from 1585 to 1400 MHz. The fix: each arm stands perpendicular to the row, centred on its node, its
  signal pad 0.35 mm from the line, tied by planned copper with a ground via at every ground pad (gen/placement.
  compact_row, gen/routes.row_ties). A node with two arms gets one each side. (DroneChirp-TXR, 2026-11-22)
- **Extract the layout and refit before ordering.** Even with every arm tied, the pads (0.11 pF an 0402, 0.22 pF an 0603),
  inductor lands (0.1-0.3 nH) and per-part ground vias moved that GNSS notch 185 MHz. The lumped design had none of them.
  Fit the filter values through a model of the copper as laid, not the schematic. (DroneChirp-TXR, 2026-11-22)
  **Values chosen for assumed strays do not survive the real copper.** For a bank of four filters 0.6 nH a coil and 0.5 pF a node had been assumed;
  the rows as drawn had 12 to 14 nH and 6 to 7 pF from switch to switch. The filters fitted to the assumption would have lost 15, 21 and 90 dB at the
  top of three of the four bands. Solve the copper with ports in the parts' gaps, and choose the values last. (a private radio project, 2026-12-31;
  openEMS 0.37 and a nodal solution)
- **When a search ends at the coarse steps of the parts list, lengthen the list before changing the board.** Ten more stocked capacitor values (22 in
  place of 12) brought more than any change of topology: 14 of 57 points of cost for the hardest filter, and a second harmonic held back by 54 instead
  of 47 dB. (a private radio project, 2026-12-31; computed, stock read at the seller)
  - **When the search leaves a part out, keep its lands.** They were in the field solution, and tracks end on them: KiCad 10.0.7 reported two loose
    ends (`track_dangling`) as soon as the part was gone from the circuit. A place marked "not fitted" keeps the copper that was solved, and leaves
    room for the bench. (a private radio project, 2026-12-31)
- **End a search with the question "is this the best that this structure can do?"** Several hundred random starts for each filter that all come back
  to one answer say yes, and tell you to stop. Then relax one goal at a time and see what it costs: in one filter bank the goals for the harmonics
  cost 0 to 3 W of the amplifier's heat, and the smallest allowed coil nothing. (a private radio project, 2026-12-31; computed)
  - **A search that holds its neighbours still is run again when they have moved.** One filter's cost changed by 1 W because the coils of the next row
    had other values and couple through the air. Start again from the result until nothing changes; here it took two rounds. (a private radio project,
    2026-12-31; computed)
- **Put every use of a shared filter into its goal.** A bank was tuned for sending, and one of its filters is also the way in for every received
  channel: the coolest solution for sending lost 0.5 dB too much there. Only the check of the receive chain found it, four steps later. (a private
  radio project, 2026-12-31; computed)
- **Before believing a filter bank, leave all its parts out and solve what still gets across.** That floor of copper and air bounds every filter that
  will ever stand there: -57 dB up to 2.6 GHz, -50 dB up to 3.9 GHz and -22 dB above 4 GHz for four filters of 40 mm side by side, 10 mm from row to
  row. (openEMS; a private radio project, 2026-12-30; simulated)
- **A row's arms set the rows' spacing.** A PS arm (L then C collinear) or a PCT fork reaches about 4.6 mm from its
  row's centre with its via; facing rows at the same node pitch need 9.2 mm plus clearance. Budget it in the floorplan
  table (gen/bank.py), not afterwards. (DroneChirp-TXR, 2026-11-22)
- **An RF switch's control pins can face into its own bank.** The ADRF5040's VDD, VSS, V1 and V2 sit opposite its common
  port, so with RFC toward the source they point into the filter rows. Plan their escape: fan-out vias straight below,
  and the 100 nF and 100 pF on the bottom underneath. (DroneChirp-TXR, 2026-11-22)
- **A standard on a switch throw is seen only from that switch's common pin: draw which way each calibration standard
  faces.** A bench matrix's plan put a short, an open and a load on spare throws of each board-port switch, and said
  the analyzer could be re-calibrated through the route. That switch's common pin faced the board. The standards
  therefore faced the board, and the analyzer could never have seen them. Reading how an open electronic calibrator
  places its standards (on each port's own switch, facing outward), and then tracing one route pin by pin, showed it.
  The fix is a second switch at the board port whose common pin faces the analyzer; it costs 1.1 to 1.4 dB at 6 GHz
  on every route (PE42482 data sheet, typical). The check is that trace: from the instrument, the signal must reach
  the standard through commons and selected throws only, never from one throw to another. (planning a bench switch
  matrix, 2026-12-22; from planning, before any board)
- **Every throw of a switch that follows a power amplifier ends in a part that can take the amplifier's power, or the
  logic refuses that state.** A four-throw transmit switch had two antennas, a dummy load of two 0805 resistors, and a
  spare throw ended in one 49.9 ohm 0402 "so that it is terminated". An 0402 is a sixteenth of a watt; the amplifier
  puts 0.12 W into it at the setting the dummy load was allowed, and 0.30 W at the lowest setting allowed anywhere.
  The interface called the state "a spare throw, 50 ohm" and no rule named it, so the controller would have switched
  the amplifier on there if asked. Size the termination for the power (several small parts sooner than one large
  one above 2 GHz: the ladder, below), or leave the throw out of every table of states; on a laid-out board the cure is one term in the gate that enables the amplifier, the same
  refusal in the driver, and the rule in the model the controller is tested against. Show the test failing first:
  asked for sweeps on that throw, the logic sent eight before the change and none after. For each state of each
  switch ask what it connects and what that may dissipate, the unused states too.
  (DroneSAR-C, 2026-12-24; found by a walk of every path, simulated, nothing built)
  **Ask the same of every receive input: what does it bear in the state it is really in when the other unit sends,** states that nobody uses included. One
  path ended in a 0.1 W resistor in one state and in a limiter in the other, 10 dB apart. (a private radio project, 2026-12-30; found by walking the states on the netlist)
- **Above 2 GHz a resistor to ground is not a load: build a dummy load as a ladder of small ones, and solve it on its own
  copper.** Every resistor to ground carries about 1 nH in its body and its via, 38 ohm at 5.8 GHz, and its land is a
  capacitor. Two of 100 ohm in 0805 side by side, 1.3 mm from a transmit switch, returned **3 dB** at 5.8 GHz (9 ohm,
  not 50); opening the first ground under their lands gave 5.5 dB, four of 200 ohm in 0402 gave 8 dB. **Five 0402 in a
  ladder (200 to ground, 16.5 in the line, 100 to ground, 22 in the line, 49.9 to ground) over opened ground: 21 dB**, with
  no part taking more than a quarter of the power, four of the five values basic parts at JLCPCB, and no more room than
  the pair. The wave has lost most of its power before it meets the last resistor, so that one's faults hardly show. Choose
  values with a small circuit (1.05 nH a resistor, 0.07 pF a land, fitted to a solve of the simpler load), then solve the
  drawn board. No gate had asked: the circuit's check sees 50 ohm at DC. Ask every termination on an RF net for its
  return loss at its own frequency. (DroneSAR-C, 2026-12-28; solved in openEMS, nothing measured)
- **A filter's data sheet holds on the maker's test board: give its lands the same capacitance to ground, not more and not
  the least.** A 9 W ceramic low-pass (LFCN-6000+) has end lands of 1.80 by 1.04 mm. On the maker's board, named on the data sheet
  (0.508 mm of RO4350B over solid ground), such a land solves to 0.105 pF; on a six-layer board with ground 0.21 mm down it was 0.48 pF,
  and the amplifier in front of it saw 8 dB of return loss where the filter alone has 19. The first ground opened under
  each land and 0.10 mm round it, over a whole second ground, gives 0.098 pF and 17 dB; with 0.20 mm round it 0.077, which is not
  better but another filter. Set a row of ground vias between the two openings, or they are a way round the filter at the
  harmonic (-37 dB without, -47 with). The drawing for this is usually a line of small print: "Demo Board TB-270, Suggested PCB
  Layout PL-137". (DroneSAR-C, 2026-12-28; both boards solved with one script, nothing measured)
- **A power written as an attenuator setting is one typical board's: sum the chain at each stage's minimum and
  maximum before a limit is a number in the firmware.** "4 dB is 250 mW" came from typical gains. The amplifier's
  data sheet gives 29.5 to 36 dB at 5.8 GHz (32 typical), the buffer before it a minimum 3.1 dB under its typical
  and the oscillator 3 dB under its own: the same setting is 15 to 30 dBm from board to board. At the high end the dummy load takes four
  times its rating, the amplifier is at its compression point and its regulator at its limit; at the low end the
  radar is 9 dB short and nothing says why. The limit belongs to the board: measured at bring-up with an analyzer or
  the amplifier's own detector, stored in the board's memory, written to the controller by the driver. Until it is
  measured, a margin of the whole spread is kept on anything that can be damaged.
  (DroneSAR-C `docs/HEAD_INTERFACE.md` and step 7 of its bring-up, 2026-12-24; computed from data sheets, not measured)
- **A 6.35 mm ceramic notch in a filter row needs the arms on one side.** The rows hang their arms on one side (A and B
  toward the switch column, C and D away from it), so each wide part has the gap between rows to itself. Start a row a
  few mm lower (bank.ROW_Y0) when its wide part would otherwise meet the neighbour row's last arm. (DroneChirp-TXR rev B, 2026-11-23)
