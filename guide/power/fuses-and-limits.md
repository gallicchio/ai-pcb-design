# Fuses, limits and what acts first

Electronic fuses, converters' own current limits and the monitors beside them: which of them acts first, and with what spread.

## Limits beside limits

- **An electronic fuse with a slow start is a linear regulator while it starts: check switch-on into the heaviest resistive load against its
  plot of time to thermal shutdown.** A TPS25947 with 4.7 nF on dVdt ramps at 0.43 V/ms, 47 ms for 20 V. A resistance R takes V^2 / 6R from
  the fuse on average over the ramp: 20 V onto 6.7 ohm is 10 W, which the plot allows for 6.5 ms. It latches off and nothing is harmed, and
  capacitors alone are fine, which is what the ramp was chosen for; but "3 A at 20 V" was true only for a load that comes after the switch.
  Say in the manual which comes first, or raise the supply behind the fuse afterwards. (BenchPower, second review, 2026-12-24, by the method
  of SLVSFC9 8.2.2.3; not yet measured)
- **A current monitor that switches an outlet off must read for longer than a board's start lasts.** A board with 0.55 mF behind its own power switch
  (TPS2121, 7 V/ms) takes 3.9 A for 0.7 ms when it gets power. An INA226 that judged by single conversions of 332 us would have latched the port off,
  whatever its limit up to 3.3 A. In firmware alone:
  - **Lengthen the conversion, do not average.** The INA226 compares its limit after every single conversion (SBOS547C, figure 6-1), so averaging delays
    no alarm. A conversion weighs its whole time alike (figure 5-1, first zero at 1 / its time): at 2.1 ms that start reads 1.4 to 1.8 A.
  - **What it costs:** an overload lasts one conversion, the other channel's, and a share of the next: up to 4.4 ms for 0.8. Check that something quick stands
    behind it for shorts (here the electronic fuse), that this fuse's own timer outlasts the start too (1.1 ms at the least), and leave the monitors
    of whatever the outlets share quick.
  - A grace time after switch-on was the other way, and the worse one: it does nothing for a cable pushed into a live port. (BenchPower with ECP5-white-rabbit,
    2026-12-24, by a review of how the boards connect; simulated, not yet measured)
  - **Clear an INA226's latched alarm by reading its mask register, never by writing its configuration.** SBOS547C's text (6.3.1.2) says that either does it, its register table only the read. A real one
    (die 2260) kept its alarm, and its pin low, through every write to the configuration but the reset bit. On that chip an alarm did come after one conversion at any averaging, a reading equal to the limit
    raised none, and conversions took 1.8 % longer than nominal; the sheet allows 10. (BenchPower, 2026-12-25, measured on a ZCU102: `firmware/test/real_ina226/`)
- **A converter's programmable current limit has an error in millivolts, not in percent: at a small setting it is the whole setting.** The
  TPS55288 gives 50 +-2 mV and 30 +-2 mV across its sense resistor, and nothing below: with 10 mohm that is +-0.2 A at any setting. A manual
  that promised steps of 0.05 A, a monitor set to act at 1.2 times the limit, and a bring-up step that asked a good board to hold 0.3 A
  within 0.1 A had all taken it for percent. Below about 1 A the monitor may act before the converter does: say so, and judge the bring-up
  where the two cannot overlap. (BenchPower, second review, 2026-12-24, from the data sheet; to be measured)
- **A limit in firmware beside a limit in a chip: compare the firmware's number with the chip's least, not its typical.** A monitor was to
  switch everything off at 11 A on a rail whose converter (TPS56A37) limits at 10 A in the valley at the least, 10.9 A of output with the
  ripple: on such a part the converter hiccups first and nothing says why. And a ceiling of 5.4 V for a port whose comparator opens at 5.52 V
  at the least lay inside the comparator's hysteresis (it closes again only under 5.02 to 5.37 V): a port switched on there after the
  supply came down from a higher voltage can stay dead, with no error, until the supply dips. (BenchPower, second review, 2026-12-24;
  from the data sheets, not measured. The rule's ending was lost when it was first filed and was restored from that review on 2026-12-30.)
- **A series resistor "that burns instead of the track" is a heater: work out its watts at the full supply.** 100 ohm in a battery's pin to a second board had 6.8 W to take on a short at 26 V, in an 0603, beside
  a live connector. The other board had 100 ohm of its own for surges, so this one only cost voltage. A resettable fuse of the same size (50 mA held, 60 V, 0805) opens and comes back. (DroneSAR-D, 2026-12-25)
- **An over-voltage comparator lets go lower than it trips: hold the release against the highest NORMAL voltage, also after a trip while the switch was off.** The TPS25947x trips at 1.20 V and
  releases at 1.09 V, 9 % lower. DroneSAR-D's switch would not have closed again at its normal 6.12 V; a BenchPower port could stay at 0 V on 5.1 to 5.25 V once its supply had stood at 9 V. Whether
  the comparator remembers through EN low its data sheet does not say: that became a bring-up step, with both answers in the simulator. (DroneSAR-D and BenchPower, 2026-12-26, from the data sheet; not measured)
- **Compute every threshold at the worst case of chip and resistors, at both of its ends, in one script.** Two of about 30 failed though
  their nominal values were fine: an undervoltage lockout that could reach 6.003 V on an input promised to work from 6.0 V, and an overvoltage
  cut that could fall to 5.42 V on a USB rail that may be 5.5 V. (a private radio project, 2026-12-30; computed)
  Take the other board's tolerance into the same sum: an over-voltage trip at 53.75 V nominal, "7.5 % above 50", could act at 52.5 V with 1 %
  resistors, inside a supply of +-6 %. (a private radio project, 2026-12-30; computed)
- **Two supplies that hand over by an "I am good" signal: compute that signal at the lowest voltage at which its supply is on, with the receiving pin's leakage.** A divider told one
  electronic fuse (TPS25947x, AUXOFF) that the other supply had taken over. At the other's lowest turn-on voltage it gave 1.12 V where 1.223 are wanted, so both would have fed the board.
  The first cure, 100 k over 14.7 k, failed as well, at 1.205 V: the pin may leak 3 uA, not the 1 first assumed. 51 k over 10 k gives 1.53. The gate written for the cure refused the cure's
  first version. Test it on the bench with the preferred supply set LOWER than the other; a higher one wins by itself and hides a missing resistor.
  (CostasLink-FMC rev C, GPT-6.3 Astra's review, 2026-12-31; computed)
- **A limit that protects a part is computed for the worst part that is still good, at the highest supply and warm, and the figure says which part it
  is for.** On two boards of one project the right limit had been compared with the heat of a typical part. Every script passed, planted faults and
  all, because each held a correct limit against the wrong current. Two documents and eleven simulated scenarios agreed, because all used the same
  typical figure. Three readings of the files found nothing, because no page said "typical". How it had been missed:
  - **The current.** The sheet of the amplifier that both boards use (PHA-202+) gives 350 mA as typical and lets 416 pass. On one board a program kept
    its pad below 85 °C by a fixed 31.6 K between pad and thermometer. For the worst good part it is 55.4 K, and the pad came to 93 to 96 °C. On the
    other board the same part's ground lead came to 88 to 93 °C, where its maker allows 85.
  - **The supply, and the conditions behind "most".** 416 mA hold at 11 V and 25 °C. At the highest 11.74 V of that board, and warm, they are 463, so
    a budget with the sheet's bare figure had called itself the worst case and was not. On the other board the heat of the large transistor was
    computed at the nominal 50.0 V of a rail that may stand at 52: 2 W more.
  - **The test.** In a unit test the thermometer [had no lag](../firmware/host-tests.md#host-tests-of-firmware-and-gateware), and the rule looked
    quick enough.
  - **The limits one by one.** Three pass limits of one measurement held singly [and not
    together](../simulation/circuit-and-system.md#model-the-bench-and-every-setting).
  - **A number without a reader.** A bench step stored how much a board's transistor takes, and [no program read
    it](../agent-ops/several-agents.md#several-agents-at-once).
  (a private radio project, 2026-12-31; computed and simulated, nothing built)
  **What found it was no script.** The author of a test plan asked why two pages had different figures for one heat test. A plan for the first
  power-up had to say [which range a good board may show](../bringup/bring-up-plans.md#bring-up-plans-and-documents), and such a range must fit under
  every limit. And the same question went to every other board on the same day; that gave the second one. (a private radio project, 2026-12-31; read)
  **Give each limit one of three bases, and let the build refuse a fourth.** *Most*: the largest current of the data sheet, carried to the board's own
  highest supply and temperature. *Measured*: the maker names no largest figure, so each board's own is read on the bench and its level follows; a
  board that nobody has measured counts as the worst good one. *Factor*: no largest loss is known, and the limit has to hold with twice the computed
  heat. One build step stops at the word "typical" beside a limit that protects, and at a part with a limit that is missing from the list. Tables show
  typical and worst good side by side. (a private radio project, 2026-12-31; computed)
  **Let the board measure which part it has: that gives back most of what the worst case costs.** One of the two reads its amplifier's volts and
  amperes anyway. With 11.1 K for each watt in place of the fixed 31.6 K the pad stays at 80 to 83 °C with either part, and the typical part loses a
  tenth of its sending time. (a private radio project, 2026-12-31; simulated)
- **Write a threshold's error budget as a list: every term, its largest value, its page.** With "reference 1 %, shunt 1 %" a power limit seemed
  good to 1.5 %. Written out it had eleven terms (offsets and drift among them) and was 2.1 % as the root of the squares, and its upper end lay
  above what the cable may carry, so the threshold had to go down. (a private radio project, 2026-12-30; computed)
- **An electronic fuse's power limit is too coarse to guard a cable's budget.** Typical parts are good to 6 to 8 %; the margin was 3 %. A shunt of
  20 mohm, an amplifier with 0.15 % of gain error (INA293) and a comparator reach the 2.1 % above. Keep the fuse behind it for shorts. (a private
  radio project, 2026-12-30; computed)
- **A trip level has to part two cases: hold it against both, by the detector's whole spread.** A trip on reflected power must lie above what a
  poor antenna sends back (20 dBm) and below what an open jack does (27 dBm), with a detector that spreads by 2.8 dB. The first value, 26 dBm,
  met only one of them; 23 dBm meets both. (a private radio project, 2026-12-30; computed)
  Where the spread is wider than the gap (a logarithmic detector's limits made +-10 dB), choose the threshold resistor on each board at its first
  test, and say so on the drawing. (a private radio project, 2026-12-30; computed)
  **Hold it against the solved match of every antenna that may be fitted, held and worn, before either is frozen.** A trip set at 23 dBm for an antenna of
  VSWR 2.4 is passed by a healthy hand-held one at 27 dBm: 25.1 dBm come back at the band's lower edge (VSWR 9.4), and worn on the body it trips an
  ordinary board on 386 of 1,319 channels. The gap between the two cases was 6.5 dB and the spread +-3.9 dB, so the worst board's trip lay 1.5 dB below
  what a good antenna returns. A higher threshold is no cure, since at the other end of the spread an open jack no longer trips. What helps is a level
  table for each antenna, and one measurement of each board's own trip. Put trip and return into one table, channel by channel, by a script that reads
  both files. (a private radio project, 2026-12-30; computed)
  **A temperature trip needs the same window, and heat closes it.** The trip must stay above what the thermometer reads in the hardest allowed use,
  and below what it reads when the hottest place reaches its limit. With 25.4 W of heat in one amplifier the window was 18 K wide, with 27.6 W 5 K,
  and at 28.5 W it was gone: the tolerance of the trip decided how much heat the amplifier may have, before the amplifier's own limit did. Compute
  both ends again after every change of heat. (a private radio project, 2026-12-31; computed from the board's heat solution and the parts' tolerances)
- **An electronic fuse's RTN pin is not ground.** On the TPS26600 every setting resistor and the pad under the chip go to RTN. Join RTN to the
  board's ground, and the protection against a reversed supply is lost. (a private radio project, 2026-12-30; from the data sheet)
- **Ask what a supply's "current limit" does: hold the current, or cut off.** The load behaves differently. With the first, one amplifier board would
  stutter at about 200 Hz as its rail sags; with the second it loses a packet. The answer stood in the other board's notes. (a private radio project,
  2026-12-30; read)
  **Whatever it does, the limit does not hold back the supply's own output capacitor.** 100 to 2200 uF charged to the full voltage stand behind the
  plug and give tens of amperes for the first 100 us. So every bring-up procedure says "connect first, then switch on". (a private radio project,
  2026-12-31; simulated)
- **When two limits stand in one path, compare their ranges with tolerances, in the conditions of the test: the wrong one may act first.** A board's
  own current limit of 1.47 to 1.53 A was to be tried through one connector, whose electronic fuse is set to 65 W ±6 %, that is 1.22 to 1.38 A at 50 V
  (TPS1663). The idle board takes 0.20 A of the limit itself, so the connector carries 1.27 to 1.33 A at the trip, inside the fuse's range. If the
  fuse is first, it holds the current for some 160 ms, switches off and stays off, and a good board fails the step. Test at a setting where the ranges
  cannot meet, or share the load between two connectors. (a private radio project, 2026-12-31; from the data sheet and a sum, found in review)
  **A limit in watts is tested in watts.** The step was cured by loading two connectors, so that each fuse carries at most 0.7 A; a second reader's
  sum agrees. The step that was added for the fuse itself asked that it opens "between 1.22 and 1.38 A". That holds at 50 V. An earlier step allows
  48.4 to 51.6 V, which makes 1.18 to 1.43 A, and a good board could fail again. Judge volts times amperes, 61 to 69 W. After taking a mistake out of
  one step, look for the same mistake in the step that you add. (a private radio project, 2026-12-31; computed, found by that reader)
  The step asks for 61 to 69 W now. Ask of every step of a first power-up whether a good board can fail it, with the tolerances: of eleven steps on
  that page three could. (a private radio project, 2026-12-31; computed)
- **A monitor's full scale must lie beyond the limit that it watches.** A divider put full scale at 55.0 V on a converter's output, and the trip point
  was 55.0 V: the fault could not be seen. A planted fault that was not reported showed it. (a private radio project, 2026-12-30; simulated)
  The two had shared one divider; give the converter one of its own. (a private radio project, 2026-12-30)
- **Of several thermometers near a plate, none of them on it, the coolest is the closest upper bound,** as long as each is warmed by its own board.
  Better is one sensor at a screw, far from the heat. (a private radio project, 2026-12-30)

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
  - **Look at the output of the last gate too, not only at the inputs of the first.** Every control line of an amplifier's supply switch had a
    computed resting level, but the line from the last gate to the transistor had none. Logic with "Ioff" (SN74LVC2G08) lets go of its output when its
    chip has no supply, or a bad joint; the transistor's gate then floats. 10 k to ground beside the transistor is the cure. (a private radio project,
    2026-12-31; found in review)
- **Ask of every protection what it reads when its own supply is gone: a dead one often says "all is well".** Two boards had it, each found by a
  reader who had no part in the design. (a private radio project, 2026-12-31; read in the netlists)
  - Logarithmic detectors for reflected power ran from one rail and the comparator behind them from another. Without their supply the detectors give 0
    V, which reads as "no reflected power".
  - Comparators with open-drain outputs (TLV9024) had pull-ups to another rail. Without supply, or with one bad joint at the supply pin, they let go
    and every line reads "good", the line that reports a missing negative rail among them. An open thermistor reads as cold, and a dead current
    monitor as no current.
  - **Cures, best first:** let "good" be the state that needs a working chip to pull up; bring the detector's supply into the permit; let the program
    refuse readings that cannot be (no forward power while sending, a thermistor at the end of its scale); and trip every threshold once on every
    board before it is trusted.
  - The cure of the first case cost no part: the pull-up of the permit now hangs on the detectors' own supply. With that supply gone, the enable went
    from 1 to 0 in the 10 of 1024 states in which it had been wrong. A supply that only sags is not caught by it; for that the program looks whether
    the detector moves when power is sent. (a private radio project, 2026-12-31; truth table from both netlists)
  - **Make a living chip pull the "good" up, and prove it chip by chip.** The open-drain comparators now pull a transistor that lifts the line. The
    netlist check takes the supply from each chip in turn; with all chips alive the new logic equals the old in all 12,288 states. (a private radio
    project, 2026-12-31; truth table from both netlists, by a second reader)
  - **List what each single line hides when it is stuck at "good", and give each threshold a way to be tripped once at the first switching-on.** A
    resistor held to a divider's capacitor does it, without raising any supply. (a private radio project, 2026-12-31; computed on the netlist, not
    tried)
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
- **Count the switches between a fault and the harm: many sensors that act through one transistor are one protection when that transistor shorts.** An
  amplifier board had sensors for heat, reflected power and supplies, all acting through one supply switch, while the converter that feeds it could
  not be switched off. With that switch shorted the amplifier idles at 4 W, some 150 K above the air, and the thermometer sees it and can do nothing.
  The cure is a second barrier, and one that is already there costs least: the enable pin of that converter. **To find such lines, build the truth
  table from the netlist and play every state with each line held at 0 and at 1** (256 states on one board, 2048 on another), and list which
  protections each stuck line defeats. Test the worst of them at bring-up. (a private radio project, 2026-12-31; computed, in review)
  - **Do not hang the converter's enable on the whole permit when a monitor of that converter's own output is part of the permit:** the board would
    hold itself off for ever, since the output never rises to be found good. This rule said "the same permit" until the cure was drawn. Take the one
    alarm the second barrier is for; here it was heat, on a line of its own. (a private radio project, 2026-12-31; found while the cure was drawn)
- **If people rely on a switch for their safety, give it two paths that share no chip, or let it cut the supply.** A switch was to keep a board's
  transmitters off while somebody works at the antennas, "whatever any program does". That held for programs and not for one broken gate: the switch
  acted through single logic gates, and with any one of three lines stuck high a transmitter could be switched on although the switch was open. The
  second path costs little there, since the switch can also hold down the enables of the amplifiers' supply. Until it exists the instructions
  should say: pull the supply cable first. (a private radio project, 2026-12-31; a reviewer's simulation from the netlist)
  The second path has since been drawn into that board's files. A second reader wrote a model of the logic from the netlist and held 98 lines at 0 and
  at 1, and each chip's outputs at one level: the first path alone fails with 8 lines, the second with 4, and none defeats both. (a private radio
  project, 2026-12-31; computed, nothing built)
  **But a second path that nobody watches is one path after a few years.** Compare the two while they work. If the switch is open and a supply is
  still good for more than a second, report a fault and refuse to send. The program there only wrote a note, and the two poles share one cable. (a
  private radio project, 2026-12-31; read by the same reader)
  **The two ways are compared now.** The board's pin file has a rule that they must agree within a second of a change, and the control program takes a
  contradiction for a fault; it was simulated with either way dead. The first power-up and a yearly look try each way alone, because a dead second way
  shows at no other time. (a private radio project, 2026-12-31; simulated)
  **When a switch begins to do more, look for whoever believes that it does what it did.** This one cuts the supply too by now, so a chip behind it
  forgets its setting. A program that only gave its permission back when the switch closed would have sent with an attenuator in its start-up state.
  It sets those chips up again now. (a private radio project, 2026-12-31; simulated with openings of 0 to 3 s)
- **Compute a protection in the very fault that it is there for, not in normal use.** A thermometer's alarm was given a second way to stop an
  amplifier whose supply switch had shorted. In normal use the amplifier's pad stands 32 K above the thermometer. In that fault more heat flows and it
  is 44 K, so at the alarm's 80 °C the pad has 124 °C and the transistor's junction 187, 8 K over its limit: the alarm prevents a fire and does not
  save the part. A reading of the amplifier's current while it should be off sees the fault at once. (a private radio project, 2026-12-31; computed,
  found by a second reader)
  **And in the very start.** A thermometer beside a power transistor is no protection against full power on a plate that is already warm: it needs
  seconds, the transistor's channel a tenth of one. A start on a plate of 71 °C takes the channel to 237 °C, where 225 are allowed, and a trip low
  enough to prevent it would stop honest use. Only a rule of the program stands in between. Say which rule closes the gap, and what remains if the
  program breaks it. (a private radio project, 2026-12-31; heat computed over time)
- **After a stop, ask what still flows.** A step-up converter without a disconnect passes its input to its output when it is switched off: "off" was
  4.6 V at an 11 V amplifier, and up to 1.9 W, 58 K above still air at an assumed 1.6 W. No data sheet gives such an amplifier's current at
  4.6 V. Write bounds, put the measurement into the bring-up, and say in the instructions for the user that the supply has to be taken away.
  (TPS61175; a private radio project, 2026-12-31; computed)
- **A protection may switch off more than what it protects from: ask of each of its steps what else ends with it.** When a plate got too warm, a
  program switched a module off to save heat. With the module went every other radio's permission to send to it, though receiving warms nothing. (a
  private radio project, 2026-12-31; simulated)
  **Before such a step is added, work out the sum with the shares that really occur together.** The same module was to go off at 56 °C, because a full
  timetable and the module together passed the limit. With the module on, the timetable is never full: 12 % of the time and not 19.8. Both together
  bring the plate to 56.6 °C, and there the limit still has room for them. One run with the real firmware in the loop showed it. (a private radio
  project, 2026-12-31; simulated)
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
  **Give the voltage for the pulse that will come.** An SMLJ58A holds 93.6 V at 32 A in a slow pulse (10/1000 us) and 121.7 V at 160 A in a fast one
  (8/20 us). The page had the first figure alone, and what stands behind the diode bears 100 V, which it passes at some 90 to 100 A of the fast pulse,
  by a straight line between the sheet's figures. (a private radio project, 2026-12-31; read, the crossing estimated; found by a second reader)
  Both figures stand on the page now, with what an outdoor cable needs besides. That is said and not cured: no part was added. (a private radio
  project, 2026-12-31; read)
- **A surge diode ahead of an input that is protected against reverse polarity must conduct both ways.** A one-way diode there is a short across
  the reversed battery, before the protection sees anything: take the bidirectional type (SMBJ28CA, not SMBJ28A). (a private radio project, 2026-12-30)
- **A slow-start capacitor from drain to gate slows the switch-off as well.** With the gate's resistor alone, switching off took milliseconds; one
  transistor and one diode made it 60 us. (a private radio project, 2026-12-30; simulated)
- **A slow-start capacitor between a high-side switch's output and its gate turns the switch ON when the input jumps.** The output stands at 0 V, so
  the capacitor holds the gate back while the source rises: many volts from gate to source, until the pull-up has charged it. With 22 nF and 100 k on
  a 50 V input, plugged live into a bench supply with 100 to 2200 uF at its output, the switch was on for 80 to 200 us, the output reached 13 to 23 V
  and the switch carried a peak of 21 to 28 A, all before the control circuit had its supply. Behind it stood a GaN transistor that must never see
  drain voltage before its negative gate voltage. The board's own simulation had missed it because its source was limited to 6 A.
  - **Simulate the supply arriving in a microsecond from a charged capacitor through 0.1 to 0.3 ohm,** not only from a current-limited source.
  - **A resistor in series with the capacitor only makes it smaller; a diode ends it.** This rule named 33 k as the cure until the corners were
    computed: at the switch's lowest threshold 26 of 39 A were left, because the resistor's own current still pulls at the gate. What ended it: a
    diode that lets the capacitor push the gate only towards "off"; 20 k beside the diode, which charge the capacitor again; and 1 nF from the input
    to the base of the transistor that holds the gate at the source, so that the base is lifted as fast as the source (with 30 pF there, 6.8 A for 7
    us were left). At most 2 mA flow then, at the least threshold of the data sheet, in two models written apart. A capacitor from gate to source
    helped less: with 100 nF still 4.5 to 7 A. (a private radio project, 2026-12-31; square-law models of the author and of a third reader)
  - **A capacitor behind a diode must be charged again before the next slow start.** With 102 k beside the diode the restart came while it was still
    empty, and 13 A flowed; with 20 k it is ready in 0.44 ms. (a private radio project, 2026-12-31; simulated)
  - **Then try a supply that goes away and comes back with the load on.** After gaps of 1 to 40 ms the capacitor still holds its old charge and
    nothing slows the refill: 2.4 to 9.4 A, where a limit of 1.8 A trips and latches. Nothing breaks, but the board then blames its amplifier for a
    fault of the supply. Tell the program that these two alarms together mean the supply. (a private radio project, 2026-12-31; simulated, found by a
    third reader)
  - Write "connect first, then switch on" into the procedure as well. (a private radio project, 2026-12-31; simulated, in review)
- **A latch whose set and clear are both active has both outputs high, and that can be used:** a fault shows although the latch is held cleared. It is in
  the function table of a 1G74; its footnote says that the state does not last once either input goes inactive, so decide which of
  the two goes first. (a private radio project, 2026-12-30; from the data sheet)
