# At the bench

## Bring-up in visits

- **A hand on a probe gets a beep, not a prompt** (GPiBridge `run.py rails`, for a rev A whose
  test points are still pads). The step polls the scope, knows which rail the tip is on by its
  voltage (and tells a switched rail from its source by switching it for a moment), records it
  and makes the scope beep; the person looks at the board, not at a screen, and touches the
  points in any order.
- **Say where the bring-up stands in a file the tool rewrites** (GPiBridge `bringup/STATUS.md`;
  Jason, 2026-11-15: "it'll be easy for me to get confused when I pop in and change some
  physical configuration, so you'll need to always remind me of where we're at"). Every step
  rewrites one page: a table of boards against stages, and the next physical thing, in the
  silkscreen's words. Begin every bench message with it. Give each board a name at first
  plug-in (A1, L1), tied to its serial number, written on it with a marker, and an "identify"
  command that flashes its LEDs.
- **Park the board between steps** (GPiBridge). Each step ends with the board in a state in
  which any cable may be changed: off the bus, outputs off, told to stay so at the next
  power-up. Then a visit to the bench never needs a "wait, let me turn that off first", and
  one LED says so (GPiBridge: green off means off the bus).
- **When a step fails, compare bytes, and distrust the message** (GPiBridge A1). "Did not come back
  after a reboot" was the third reboot, not the first; an hour of bisecting the wrong one ended when the
  step's and a hand replay's sent bytes were logged and diffed (`GPIBRIDGE_WIRE_LOG`). A wait must say
  which event it waited for and what it saw. Two bench facts from the same morning: closing a USB serial
  port blocks while the device is hung (the kernel's control transfer waits), so time a hang from
  the event and not from after `close()`; and `picotool` called the instant BOOTSEL appears in sysfs is
  not answered: retry for a few seconds.
- **What a data sheet leaves open is written down at the bench, not passed or failed; and the simulators should differ on it.** A new step asked for 5.2 V from a fuse whose sheet does not say whether its
  over-voltage comparator remembers while it is off. The quick simulator forgot, and the step passed; the emulated board remembered, and the step failed and stopped the whole bring-up, as it would have on a
  good board. Now it notes which it is, then proves the cure from the manual, which must work either way. Two simulators written apart, with both answers in them, found it in five minutes. (BenchPower, 2026-12-26)
- **Plan every hand measurement for a meter too, and for the board's parked state** (GPiBridge A1,
  2026-11-18). The plan's scope ground clip would not stay on the USB-C shell; a hand meter read the
  rails in a minute. But its fallback said "read them with the green LED lit" while every step parks
  the board with it off, so the switched 5 V read 0 V and looked like a fault. Say what each point
  reads parked, and have the tool switch the state before the readings that need it. Give the tool
  a way to take typed readings (`run.py meter A1 TP1=5.159 TP4off=0`) against the same limits, so a
  hand measurement lands in the record and the status page like any other step.
- **Say first, and plainly, when an output is about to come back on** (GPiBridge A1, 2026-11-18).
  After one ramp was stopped and another started, Jason power-cycled the supply mid-ramp: "I did
  power cycle it, but I thought you were done with the ramp." The restart was in the message, but not
  where a person at the bench reads first. Someone may have their hands on the leads.
- **Cut a bring-up into visits.** (AMOD and RF-MOD bring-up plan, 2026-11-15)
  - A visit is one set of cables, what to set on the board, and what the agent then measures alone. Jason cables it,
    types "`A.v2` cabled" and leaves; the agent runs it, judges it, logs it and posts the next card.
  - **Name every cable once, for the whole bring-up** (G1, G2 for the generator's channels, S1-S4 for the scope's, P1,
    P2, SA), on tape at both ends. A card then says "G2 moves from p2 IN to p4 IN; the rest stay".
  - **Sort the tests by who must be there:** cable-only visits (unattended), "hands" sittings (a DIP way or a jumper
    changes between measurements), analyzer sittings (a cable move every half minute), and what needs a part from
    outside the board. Do the unattended ones first.
  - **One file says where we are** (`bringup/STATUS.md`: the board on the bench, what is cabled, what passed, the next
    card), rewritten by the tool after every step. Jason, or a new session, reads only that.
  - **A picture with every card**, drawn from the board's own geometry: the tiles as printed, a coloured dot with the
    cable's name on each jack of the visit, the USB-C and the plug where they are, so the board can be turned the
    right way round at a glance.
- **A switch the student flips is a visit; order the visits so each changes one slider, and end where you began.** Five
  switch changes walk through the four compensation settings worth seeing and return to the usual one. Say which
  slider goes first where the order matters (FEEDBACK 2 off before 1 on). (op-amp board bring-up plan, 2026-11-15)
  - **Give every switch setting a signature at the jacks, or know which have none.** FEEDBACK always shows (the DC
    gain is 1, 11 or rail to rail). TAIL shows only as a follower, in how the negative supply current follows the
    input (2.3 mA over 16 V with the 10 k, 0.8 mA with the sink). COMPENSATION 1 and 2 look alike at a gain of 11. The
    tool checks what shows and carries the rest in its record; a wrong record then stops a step instead of filing a
    measurement under the wrong setting.
- **A bring-up plan's visits depend on other boards' bring-ups: let them wait, not block.** The host board's own USB
  port turned out dead the day the plan was finished. The tool marks a visit as waiting while its configuration leaves
  one of its instruments unassigned, says what waits for what, and always offers the next visit that can run. (ECP5-2ADC-2DAC board A, 2026-11-16)
- **Stopping the ssh on your side does not stop the program on the board.** An agent stopped its background task and started the next test; the old script went on typing into the same console, and the two made nonsense of
  each other. After stopping, list the board's processes, stop your own by number, look again, then start. (ECP5-white-rabbit on a Brain-1, 2026-12-25)

## The person at the bench

- **The supply's display can prompt the person.** In the power stage the E3646A shows "ON A4", Jason slides that
  tile's switch, the tool sees the step in current and shows the next name. Each tile's current, from a supply alone. (AMOD and RF-MOD bring-up plan, 2026-11-15)
- **Find out what is plugged in; do not assume it.** The tool steps each DAC a few millivolts and reads both ADCs: the
  answer says which cable is where, whether the termination shunt is in (the step doubles without it) and which gain
  jumper is out (ten or a hundred times). Crossed cables are accepted and remembered. A wrong cable becomes a row in a
  table, not a failed test an hour later. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
- **The person at the bench does not see the script's prompts; the agent does.** A measurement that keeps his hands
  busy must need no typing and no reading: the multimeter walk along the rails header takes each steady reading as the
  next rail, in order. The instructions go in the chat before, the result after. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
- **A rule that ends a probe walk early must not fire on the first odd reading.** "A negative reading is -4V2, the
  last pin, so the walk is over" ended a walk after 9 s on a wrongly placed probe. End only after most of the walk
  has been read, or after the probe has been lifted for a while. (ECP5-2ADC-2DAC board A, 2026-11-16)
- **A photo cannot show whether a header has a shunt on it.** In a slanted photo, a bare 2-pin header's posts look
  like a shunt. Board A's JP501 was reported as shunted and had none. From photos, call a jumper "can't tell: check
  by eye", and never ask for one to be removed on a photo alone. Polarity marks and chip pin-1 dots lie flat and can
  be read; posts, shunts and anything else that stands up cannot. (ECP5-2ADC-2DAC board A, 2026-11-16)

## Instruments and measurement technique

- **A motor's ohmmeter reading is high.**  18 Ω on a meter, 14 Ω from the stall current at
  5 V: the brushes' film at a few mA.  Use the stall current at a few volts for R. (PID motor board, 2026-10-24/26)
- **Before calling a dip the chain's response, check that it follows a knob in the path** (CostasLink rev A, 2026-10-29).
  - **What happened:** a 10 MHz-step map showed a "notch" at 5.89 GHz with a "recovery" above it. It was the chain cancelling against a transmitter leak that bypassed the step attenuator. Above 5.86 GHz, RX MON and the demodulator's I/Q did not move between 0 and 31.75 dB of attenuation, and the null moved with the setting.
  - **The rule:** sweep every frequency at several settings of an attenuator, a switch or an enable that sits in the path. Believe only the part that follows it.
  - **Measure the leak floor first:** transmitter on, the receiver's input terminated, no cable between them.
  - **Then trace the rest:** model the input network as laid out (`guide/rf/`) before suspecting the chips.
- **Step each channel with the others at rest, then again with them moving.** A self-test stepped both DACs to the same code together, so
  two ADC channels that pulled each other's gain read straight, 1.6 codes from a line. With the other channel at mid-scale the same
  board was 13 and 14 codes out over the same steps, and up to 88 at the ends. The fault came and went with the cabling and was
  called damage from a slipped probe for five weeks. When a fault "goes away", list what differs between the good and the bad runs before
  giving a cause: here the bad ones all had one channel uncabled or idle. (ECP5-2ADC-2DAC, 2026-12-25)
- **Try a new bench source as an aggressor before trusting it as a channel.** A
  USB-powered CircuitGear's DDS 10 MHz on one GPSDO input made every other channel's
  beat chatter (common mode: the pair differences stayed clean). It brings its ground
  and its spurs with it (GPSDO r45).
- **Bench instruments are scriptable.** `lab-instrument-control` (Siglent scopes and
  generators, an HP 33120A over GPIB, an ADALM2000) lets the agent take its own
  measurements once a board is cabled. Design tests that use them.
- **A scope channel's input impedance is part of every probe measurement** (the bench SDS2104X Plus,
  2026-11-18): channel 1 had been left at 50 Ω, under which a x10 probe reads almost nothing. Set
  1 MΩ explicitly every time; never assume it. And "put back what you changed" does not cover a
  setting the person asked to change, or one that is wrong for the probe still on the channel: a
  restore routine put the 50 Ω back after Jason had asked for it off. Read a restore back and
  compare it with what was saved: this scope ignores a hidden channel's scale and offset, so a
  restore that only sent them put none of them back (lab-instrument-control's `channel()` now
  switches the channel on for them).
- **Stop a bench loop with a flag, never with an exception raised mid-query, and test the stop**
  (GPiBridge A1 ramping an E3646A, 2026-11-18). A SIGTERM handler that raised inside a query left
  that query's answer in the port; the clean-up then read every answer one query late, took "output
  off" for still on, and quit without restoring the supply or parking the board. Set a flag in the
  handler and look at it between commands; run each clean-up action even if the one before failed;
  stop a short trial run partway before starting the long one.
- **On a byte-stream instrument link, a read given up must be resynchronised with a marker**
  (lab-instrument-control's `scpi_link`, found through GPiBridge). Through a Prologix-style adapter
  nothing says which answer belongs to which query: one answer left in the port (a timeout, a signal)
  makes every later answer the one before, and a device clear, which empties the instrument and the
  library's buffer but not the port, does not help. Ask the adapter something of its own (`++ver`) and
  drop everything before its answer. Test with a fake adapter that does one thing at a time, and run
  the old code against the new test to watch it fail.
- **When a link seems slow, capture the bus before tuning the adapter** (GPiBridge A1, E3646A). One
  capture of `*IDN?`, timed handshake by handshake, showed A1 taking each byte in about 1 µs and the
  supply taking 90 ms to start answering: every rate measured (10-29 queries a second) was the
  instrument's. Measure the adapter's own floor too (`++ver`: 0.24 ms).
- **SCPI: after `;` a header without a leading `:` stays in the last command's subsystem.**
  `APPLy:SINusoid 1E3,0.1,0;APPLy?` is `APPLy:APPLy?` to a 33120A: no answer. Join with `;:`. A
  simulator that splits on `;` and starts each part from the root hides it; make the simulator as
  strict as the instrument, or test chained messages on the bench before relying on them.
- **When an instrument locks up, swap the instrument before suspecting your board** (GPiBridge
  A1 and an HP 33120A, 2026-11-18). For two hours each lock-up was pinned on something A1 did
  (a half-message, re-reads, its transceivers' power switching), with a firmware change for
  each, and Jason power-cycled the generator eight times. A 1-in-10 failure on one path and
  0-in-20 on another read as a cause; a "brownout" was asserted without measuring the rail
  (it falls in under 3 ms). The scope then showed A1's lines clean, and a second 33120A on
  the same board, wires and probes passed 120 of 120 cycles and every test: the first unit
  locks up on its own. Ask early whether a second unit is at hand; measure before naming a
  mechanism; and keep a fix that is better anyway, but say what it did not fix. Then compare
  the units' firmware strings field by field: a third 33120A that passed everything had the
  bad one's main firmware (7.0) but not its I/O processor's (5.0 against 2.0).
- **Before calling an instrument hung, ask the bus who is there** (GPiBridge A1, 2026-11-18). "No
  answer" was once the generator switched off (the board's "no listener" count said so) and once it
  still starting after a power-up. Read the counters and the lines first, and after a power cycle
  leave it minutes, with the adapter off the bus, before the first query.
- **At bring-up, separate the paths before interpreting a shape.** (CostasLink rev A, 2026-10-29)
  - **Rev A:** a notch and a recovery were the chain cancelling against a leak.
  - **The rule:** a knob in the path (an attenuator, a switch) sorts them. Measure the leak floor with the ports terminated first.
- **Levels at the bench: quote volts into 50 ohm, and divide by a thru.** The tool sets the generator's load to 50 ohm
  so its display agrees with the plan, sweeps the generator straight into the scope once, and divides every later
  sweep by that. (AMOD and RF-MOD bring-up plan, 2026-11-15)
  - **Half a metre of coax is 50 pF.** With the scope's own input it moves every corner measured into 1 Mohm: a 1 k,
    1 nF low-pass printed "159 kHz" reads 138 kHz. Put the cable in the model, and its capacitance in the bench's
    configuration.
- **A bring-up tool touches only the instruments it was given.** The bench PC's other instruments were in use for
  other work while this was written. The tool's configuration starts with nothing assigned, opens an instrument only
  when a test first needs it, and asks even `*IDN?` only of those it names. (AMOD and RF-MOD bring-up plan, 2026-11-15)
- **Loads and source resistances a program can switch, with nobody there:** (op-amp board bring-up plan, 2026-11-15)
  - **The scope's 50 ohm input is a load**, where a series resistor bounds what the board can put into it (here
    330 ohm inside the loop: 2 V at most; the input is rated 5 V rms). The output's current limit was measured this
    way in the rehearsal. Read the voltage before switching it in, raise the drive in steps, and stop at the level
    where a limiting board has flattened and a faulty one still follows. Back to 1 Mohm in a `finally`.
  - **A generator output switched off leaves an input on the scope's input resistance alone**, if "off" is an open
    circuit: at 50 ohm the amplifier's output is its true offset (no generator zero error, which is 2 to 3 mV), at
    1 Mohm it moves by the bias current times a megohm (2 V for a BJT pair). Whether a given generator opens its
    output is the first thing the step finds out; the plan has a second way (the drop across the series resistor, by
    meter) if it does not.
- **A bench supply's current readback is not a measurement at 4 mA until it is zeroed.** The E3646A's is good to
  0.15 % + 5 mA (10 mA on output 2). Take the reading at 0 V with the output on and subtract it. Then the supply
  current is a signature: of the board (the ramp stops at 1 V when the leads are on something else), of a switch
  setting, of a load. (op-amp board bring-up plan, 2026-11-15)
- **The bring-up tool reads the geometry of the revision on the bench, not of the newest design.** The tool that says which jack to use took each tile's
  places from the build's output folder. Starting rev B rewrote that folder, so the cards for a rev A board on the bench would have shown a layout that nobody had built yet.
  Archive the tool's inputs (places, nets, labels) with the ordered files, read them from there, and compare them once with the archived board file.
  (AMOD-and-RFMOD, 2026-12-30: found while starting rev B, before a visit used it)
- **A shared bench needs a record of who holds what.** lab-instrument-control has `bench_claims.py` since this
  bring-up: a project claims an instrument channel when the person has said it is cabled to its board (with what it
  goes to and the most that will be put on it), and calls `require()` before any command that switches an output on.
  The tool refuses to open an instrument it does not hold. A claim is what the person said, so the ramp's signature
  check still runs. (op-amp board bring-up plan, 2026-11-15)
- **A board with switching regulators draws less current as its input rises.** Once the bucks regulate, they draw
  about constant power (board A: 0.388 A at 4.0 V, 0.369 A at 5.0 V). A staircase check must test the power (V x I)
  for "rising with the voltage", not the current. (ECP5-2ADC-2DAC board A, 2026-11-16)
  So set the bench supply's limit for the lowest input at which the converters start. Ones that start at 4.4 V draw 0.2 A at 5 V and 0.04 A at 48:
  with the limit at 0.15 A the board never starts and looks broken. (a private radio project, 2026-12-30; computed)
  **The limit has to pass the start-up energy as well.** Three 22 uF capacitors charged to 11.3 V take 3.5 mJ in the converter's soft start of 4 ms:
  0.09 to 0.14 A at 8 V, on top of 0.03 A at rest. A step that said "8 V, limited to 0.1 A" would have made a good board stutter and look dead; 0.25 A
  is still harmless. Divide the energy of the output capacitors by the soft-start time before writing the limit into a procedure. (a private radio
  project, 2026-12-31; computed, in review)
- **The first USB plug-in tells a silent device from a broken one.** A device whose pull-up is up but whose lines are
  swapped still makes the host log an attach and then enumeration errors. Nothing at all in the kernel log, on any
  port, means no pull-up: no PHY supply, no clock, held in reset, or a cable with no data wires. Read the kernel log
  (`journalctl -k -f`) while the cable goes in. (ECP5-2ADC-2DAC board A, 2026-11-16)
- **Before a run of hours, write down how many errors chance alone will give, or the first one will look like a fault.** A receiver's judge had counted no error over 0.95 MHz in 1.8 million pulses, so the night's check asked for
  none, and the second minute showed one. The same Verilog, simulated for the weakest and shortest pulses only and weighted by how often they come, gave 1.25 in a million: some 54 in a night's 43 million. Now the check is
  that number with its spread, and a limit on the largest error. (a private radar receiver board, 2026-12-29)
- **Two counters read one after the other over a console are not read at the same moment.** The firmware wrote its card in between, and a check of 3 ms called 7 ms of pause a fault. Read the first one again after the second:
  the second then lies between two known times. (the same board, 2026-12-29)
- **A check deletes its old result file before it starts.** One that read the verdict from a file said "right" for a source that no longer compiled. (the same board, 2026-12-29)

- **One reading in a hundred is wrong: measure the distances between the wrong ones before suspecting the chip.** Four FPGA boards each gave
  1 to 2 % wrong correlator sums, which looked like timing or damaged memory. The wrong ones came every 43,904 words; one register, left by the program before, meant one step
  in 43,823. The new program kept a copy of that register, started the copy at 0, and so never wrote the 0 it was told to. A program that writes only
  changes reads the hardware's state first (RabbitEars, 2026-12-30).

## Hand assembly and rework

- **Symmetric connectors need a check, not just a mark.** A 2 × 12 grid solders in
  turned round as easily as right. Give a meter check after two pins are tacked (one
  contact must read 0 ohms to GND).
  - **For a header without a shroud, write the ohm check that only the right way passes, and try it on the netlist.** Map the pins for one column off either way, turned
    round, rows exchanged and the two mixed, and see that each is caught. DroneSAR-C's first wording (ground lead 0 ohm, supply leads not 0) let two of six through;
    each supply lead to its own test point, plus ground, caught all six. (DroneSAR-C, 2026-12-24)
- **Prove a hand-soldered connector's joint from the connector's side.** A sense tap or a self-test on the board's side of the joint sees an open
  pin as an empty connector. On BenchRF an unsoldered SMA pin reads 1.25 V, "open", like a good empty jack, and the self-test passed with all 22 pins off on
  40 of 40 simulated boards. Put a known thing in the connector (a short or a 50 ohm load) and see the reading change, also while the plug is pushed from side to side; where
  there is no tap, an ohmmeter from the contact inside the connector to the first part behind it. Plant the open joint in the simulated board, and a joint that lets go
  at once and stays off: the first version of `bringup/jack_test.py` took that one's level as its reference and called it held. (BenchRF, 2026-12-24; found in review, simulated)
- **An orientation check must work without markings nobody has seen** (GPiBridge stage 2). "Measure
  contact 24 at the plug's face, where the numbers are moulded" assumed numbers on a part not yet
  in hand. Use positions and shapes the person can see (the D's narrow side, the end nearer the
  USB-C), and pick the probed position so that it lands on different nets in the two orientations,
  even if untacked pins touch their holes (a press fit can). The narrow side's end contact sits in a
  ground hole either way round (24's, or 12's when turned), so it cannot tell. The second contact in
  sits in 23's hole (ground) or 11's (ATN): tack 23, and the beep tells.
- **Check what an assembly order traps before saying a jig is optional, or required** (GPiBridge
  housing, 2026-11-18). Stage 2 said the plug must be soldered in the printed base, for its height.
  The height is the plug's own (standoff to flange 3.50 mm = the plate), so that reason was wrong.
  But the plate lies between the flange and the board, and the flange is bigger than the opening:
  once soldered, a base can never be fitted. Halfway through checking, I nearly told Jason the base
  was not needed at all. Write the reason down with its dimensions, and check every part between two
  that get joined.
- **Write rework as "remove the whole part, wire to ONE named pad", never "lift one end".** Jason (2026-11-16): "Try
  not to tell me to lift something off of one pad. When I use a hot air gun and tweezers, the whole thing comes off." (ECP5-2ADC-2DAC board A)
  - **What happened:** the step "lift FB6241's +1V8 end and wire it to +3V3" went wrong.
    - The whole bead came off and was lost.
    - The wire then went onto both empty pads, since a bead "has the same DC voltage on both sides".
    - That tied +3V3 to the FT2232H's 1.8 V core net, whose absolute maximum is 2.0 V, and the board was powered.
  - **The bead's two pads are on two different nets.** The fix changes which net one of them is on, and a written step
    must say so.
  - **Every rework step names:**
    - the part to remove whole;
    - the one pad the wire goes to, by its net and by its neighbour ("the LEFT pad, toward C6241: VPHY");
    - the pad that must stay bare, with Kapton over it;
    - a meter check before power: about 0 ohm to where the wire should reach, and not about 0 ohm to the bare pad.
  - **The figure:** mark the bare pad with a red X, not just a circle. Small joints are iron work.
