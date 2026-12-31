# Testing firmware and gateware on a PC

## Host tests of firmware and gateware

- **Before the board exists, run the Verilog that the bitstream is made from, all of it, with the PC's real program at its serial pins.** Each block's own test
  passes with the block's own idea of its neighbours. For a White Rabbit node the hard blocks (transceiver, PLLs, I/O cells, the flash's clock) got stand-ins of a few
  lines each, written by a script that reads every parameter and port the generated Verilog names, so that a renamed port fails the build. Verilator with `--timing`
  ran 97 ms of board time in three minutes, the soft processor's firmware included. (ECP5-white-rabbit, 2026-12-24; simulated, no board)
  - **Plant what the bench will be asked to find.** A phase of 1234 ps on one clock, a delay line whose length moves by 20 bits at each reset: the phase meter and
    the loop test had to report those numbers, through the same program and the same arithmetic the bench will use. The design's own share of the loop delay came
    out as a number (380 bits) that the bench reading can be compared with.
  - **What it found:** the loop test's delay depended on when the pattern player had started, so that two runs, or two power cycles, could not be compared: the
    very thing the test is for (a register now keeps the player's place at the moment a capture starts). And in the test's own link, a byte of rubbish from the
    serial pin's fall before reset shifted every reply: a real adapter may do the same, so drop what arrived before the question.
  - **What it cannot find:** anything about the real transceiver, the pins' timing or the count of global clocks. Say so beside the result.
  - A shorter reset and a shorter gate for the frequency counters, from one switch in the environment, made it fit. Build that variant into its own folder so
    that it can never be taken for the bitstream's source.
- **Start a block at every phase of every counter that runs on between its runs.** A down-converter counted the 20 clock cycles of a sample all the time and set that count to zero
  at a start. At 3 of the 20 places a start could fall, a strobe of the old count slipped past the reset: twice every sample of that recording came half a sample late, once the samples
  were numbered wrongly, and no status bit said so. The tests had tried three places, all good ones; a whole-system simulation met a bad one only because an unrelated command had moved
  its start. The test now starts at each of the 20, with both faults planted. (DroneChirp, 2026-12-30; simulated, and met on the bench: the old design failed 1 of 20 starts, at one of
  the three places named; the new one none of 30)
  - **Many starts in a row do not try every phase if the clocks are locked.** With the processor and the samples on one PLL, 40 starts in one session all fell on the same parity, where
    nothing was wrong. Loading the design again before each start reached 17 of the 20 places in 30 starts. Record the phase of each trial, so that you see which were tried.
- **Break every joint and hold every line of the board's own netlist, one at a time, in the simulator that the bring-up program runs against.** For a radio module, 109 faults
  (each pin of the control parts open, each control net stuck low or high) took two and a half minutes on six cores. (RabbitEars, 2026-12-24; simulated, no board)
  - Four faults left the transmitter on after the program had noticed something wrong: it raised the alarm and stopped, but did not take back what it had armed. Now one function shuts everything, and every alarm calls it.
  - Arming had to change its order: the first moment with the output stage turned off and the attenuator at its end, then read back the interlock, then the rest.
  - The sweep also lists what **no program can see** (there, the receiver's switch line). Those lines go into the bench page as "two probes, once per board", and into the next revision as a pin read back.
  - Take the model's parts and values from the netlist file, not by hand, so that the sweep follows the board. Run "no fault" as the control: it must raise no alarm.
- **Test a bus slave against a master that keeps the standard to the letter; a home-made master and a home-made slave can be wrong together.** An AXI4-Lite slave gave its write
  response in the same cycle as the data handshake, and the simulator's master dropped its request one cycle early, so 11 system tests passed. A strict master that is always ready for the response
  hung at the first write: 400 of 800 writes were answered too early. The slave had worked on a real Zynq-7000, whose interconnect forgave it. Try three kinds of master: ready always, ready late, ready at random
  (RabbitEars `gateware/tb/tb_axil.v`, 2026-12-24).
- **A long check runs on a copy of what it checks that stays as it is, and an error that is not the design's stops it.** A sweep that cuts each
  of 1576 wires and asks whether a test notices ran for seven minutes while the emulator's source was being edited. Its workers built the
  library again when a source was newer; the builds failed; the sweep took every exception for "the board stopped" and reported all 1576 cuts
  noticed. Now the parent builds once and hands its workers a copy, and a failed build or a missing file is raised, not counted; a test plants
  a build that fails. (BenchPower, 2026-12-24)
- **A simulated board whose time is the PC's fails tests of a moment on a busy PC: let a test put its fault at the moment a command
  arrives.** With a load of 30 to 50 on a 32-thread machine, three full runs of 365 tests each failed one or two tests, never the
  same: a supply that rises in 1 ms, a bit that breaks within 31 us, a dip in a supply just before a command.
  - One looked like a safety fault: a route made right after a dip. It was the firmware's own look of once a second falling between
    the test's fault and its command: the firmware had seen the dip, said so and recovered, and then connected a port it had read
    properly. Shown by putting a second between the two on purpose. Do that before calling a failure a flake, and before calling it
    a bug.
  - The cure there: a side command `at_command X`, which the simulator runs as the next command's line ends, with none of the
    firmware's tasks between (60 runs under the same load, no failure). For a test that only has to meet a moment, try again; what
    it asserts of the board stays strict.
  - Better, and not done: a clock of the simulator's own, which moves only with the firmware's delays.

  (BenchRF, 2026-12-24, `firmware/test/sim_main.c`)
  **To find a test that fails only on a busy machine, starve it on purpose:** twelve copies of each suspect at once, all pinned to one core. One suite
  failed twelve times of twelve. Its scenario ran in simulated time, but one message in it was sent by the computer's own clock. A test in simulated
  time takes every clock from the simulation. (a private radio project, 2026-12-31)
- **Let time pass in the simulator while the PC computes and while a command travels.** RabbitEars' joining of two radio links
  passed 14 cases in a simulator that stood still between commands. With 0.5 ms a command and the PC's own sums counted, it
  failed every time: at 20 ppm the code ran away by 5 words a millisecond. Whatever must happen at a moment belongs in the
  program on the board; the PC sends a rule, not a number that is true now. Run long enough for the clocks to part, too:
  slots lined up once are out of line after 0.2 s. (2026-12-24, simulated; `gateware/sw/rabbit.py`, `SimLink`)
- **Compare a time measurement with the truth and not only its scatter.** A test that allowed any fixed offset passed a link
  that sat on the wrong one of the carrier's 86 ps steps at 1 km. (RabbitEars, 2026-12-24)
  A receiver's own estimates want the same comparison, beside its error rate: a wrong sign in a slope correction made one report its signal-to-noise
  ratio 1.9 dB too low, and the packets still came through. The model now prints the estimate beside the value it put in. (a private radio project,
  2026-12-30; simulated)
- **Test a radio's host with a plain cable first, by a second pattern:** the same code on the intermediate frequency that the
  radio would hand over. Joining, tracking and arithmetic run unchanged before the radio exists. (RabbitEars `BRINGUP.md`, section 0)
- **Run the host's driver against the RTL** (CostasLink `gateware/driver/test_sim.py`). Icarus
  reads commands from one named pipe and answers on another (`$fscanf`, `$fwrite`, `$fflush`),
  so the Python that will run the experiments drives the simulated core with a loopback model.
  End every command on a falling edge: a model knob changed between commands otherwise races the
  model's own rising-edge process, and a flipped bit or a trigger lands a clock off.
- **Let someone who has not seen the controller write the chips' models, and make every silence of a data sheet a
  parameter.** For a radar head's controller a second agent wrote the synthesizer and the attenuator from their data
  sheets, the wiring from the netlist and 25 monitors of the interface's rules, without the controller's source. Where
  a data sheet did not say (on which clock edge read-back data moves, which bit comes first, whether clocks count while
  the latch is high, the trigger's latency) the model took a parameter, and the host's whole test runs twice, once
  with each reading. The driver had to learn to find the edge and the bit order by itself: the part's fixed ID, 0x18,
  reads the same from both ends, so a register that does not is read as well. The first run against these models
  found an edge of the chopper on the wrong switch throw and a frequency jump with the ramp enabled, both of which the
  author's own bench had passed. (DroneSAR, 2026-12-24)
  A radio chip's model and its driver, written by two agents from one data sheet, disagreed on real points too: a calibration
  that overwrites the packet buffer, a time-out, the chip's state after a packet. (a private radio project, 2026-12-30)
  A stand-in written from the driver would repeat a misread register and agree with it. And two readings of the one data sheet still prove the
  driver's logic, not the chip: say so beside the result, and keep the list of questions that only the chip can answer for its first day on the bench.
  (a private radio project, 2026-12-30)
- **Put the reset first in a clocked block that a behavioural model listens to.** With the reset written last, as
  "the last assignment wins", a register set earlier in the same clock is assigned twice, and Icarus shows the first
  as an edge of no width: a model's `@(posedge trigger)` took a trigger that the reset had cancelled, and answered it.
  Hardware has no such edge; the test failed for the simulator's reason and hid nothing, but it cost a trace to see.
  `if (rst) ... else ...` gives each register one assignment a clock. (DroneSAR, 2026-12-24)
- **A path into another module's signals simulates and synthesizes to nothing.** A top level lit two LEDs from
  `u_ctrl.running` and `u_ctrl.fault`. Icarus resolved the paths; yosys declared two new wires of those names "used
  but has no driver", as warnings among the rest, and the bitstream would have had two dead LEDs. Give the module a
  port, and read a first synthesis for "implicitly declared" and "no driver" before the first simulation is believed.
  (DroneSAR, 2026-12-24)
  A second board had the same fault in a released bitstream: every pulse in its log would have carried the time 0. Do not
  leave this to a reader: let the build script stop on "implicitly declared", "has no driver" and "conflicting drivers".
  (a private radar receiver board, found while its gateware was ported to a board on the bench, 2026-12-25)
- **Give a memory card the rest of its block before you ask it anything.** In SPI mode a card that your own restart caught in
  the middle of a write takes the next bytes for data, the reset command among them; caught in a read, it goes on sending.
  The usual 74 clocks do not end that, so the first start after such a restart finds "no card". Begin with chip select low,
  600 bytes of FF, and a wait of up to 0.6 s until the card is not busy. One start of five failed without it, none of 20
  with it. Try the driver again every minute as well, and keep what it could not write: one failed write had ended the log for
  good. (a private radar receiver board, 128 GB card on an ECP5-2ADC-2DAC, 2026-12-25)
  - **In native mode (four data lines), start such a card again from CMD12, more than once.** After its host was reloaded in the middle of a multi-block write, a 128 GB card took CMD6
    with a clean answer and never sent the 64 bytes of data, in 18 of 75 trials. Left alone, it stayed so for minutes; one CMD12 freed it, with no power cycle. A bring-up that began with CMD12
    and was simply run again when it failed got the card back in 75 of 75, never needing more than a second run. (DroneChirp's recorder on the bench, 2026-12-30; one card)
  - **A recorder that nobody watches never stops trying.** Its first firmware tried the card once at power-up and gave up: that card would have meant a flight without a recording. Try
    again without end, say on every channel that nothing is being recorded, and test it with a card that stays silent for a while. (DroneChirp, 2026-12-30; that part simulated)
- **Run the finished gateware and firmware on another board before yours exists.** Most FPGA boards in a family share
  the FPGA, the memory, the USB and the Ethernet chip. Replace only the converters' pins, by a script that edits the real
  sources and stops when a line it expects has changed, put a signal generator and a judge inside the FPGA, and leave the rest
  as released. Within an hour it showed two faults that twenty simulated scenarios had passed. (the same board, 2026-12-25)
- **A task with arguments that several `always` blocks call on the same edge must be `task automatic`.** A plain task
  has one copy of its arguments. Three monitors calling `hit(1)`, `hit(2)` and `hit(3)` at one clock edge all ran with
  the same argument: counts of 3, 0, 0 where 1, 1, 1 were due, with no warning, and with no delay inside the task. A
  rule monitor so written credits one rule with another's breach, or misses one. `task automatic` gives each call its
  own. Twelve lines show it (Icarus Verilog 14.0 devel of 2026-03, `-g2005`). (DroneSAR's head models, 2026-12-24:
  found by the agent that wrote them, repeated by the one that used them)
- **Test the pin layer against the datasheets on a PC** (GPiBridge `test_wire.c`). Stub
  the SDK's GPIO calls and model the chips on the other side from their function
  tables. Then check, after every pin change, that no wire has two drivers and nothing
  is driven into an unpowered chip. Plant a bug or two to prove the test can fail.
  - **Wire the simulated board from the schematic's netlist, and the firmware's tables from the pin table.** BenchPower's
    came from one source at first, and three planted wiring faults went unseen: firmware and simulator were wrong
    together. With two sources a swapped line fails a test. It also catches the circuit changing under the simulator:
    transistors put into a bus stopped the generator until it knew them. (2026-12-23)
- **Check the protocol with somebody else's decoder.** Record the simulated bus as a VCD
  and have sigrok-cli's decoder read it back (GPiBridge `firmware/test/sigrok_check.py`).
  An engine and a simulator written by the same author share their misunderstandings; an
  independent decoder does not.
  Two copies of one program cannot test how you read a standard. Of six planted misreadings two units with the same wrong program agreed in 20 of 20
  exchanges with each; a partner that somebody else wrote noticed all six at once. A standard's worked examples find such things too, as far as they reach.
  (a private radio project, 2026-12-30; simulated)
- **Test two implementations of one standard against each other also where no printed example goes, first of all where an encoding changes its length.**
  Two programs for one key exchange agreed in 2,000 of 2,000 runs, and gave different keys for every key number from 24 up: there a number takes two
  bytes in the standard's encoding, and one program always wrote one. The printed examples use only 0 and 1. A sweep over 256 numbers, seven lengths and
  six contexts took seconds. (a private radio project, 2026-12-30)
  - **When the two differ, compute the value a third time from the standard's text before you say who is right.** Ten lines of Python settled it, and
    trying "what if the first byte were missing" gave the other program's value exactly, which named the cause without reading its source.
- **Give a library each of your own messages with every single bit wrong once, before you build on it.** One described as formally verified refused all that
  it should, but in about 280 of 1,888 cases by a panic, which ends the program, where an error was due. On a processor without an operating system that
  is a restart. (a private radio project, 2026-12-30)
  - **Before you call it a finding and tell the authors, read their issue list and their newest source.** Of three things that such a test found in one
    open-source library, two were already its authors': one reported and cured in source two months earlier (the published package was older), one an
    open issue for three years with a maintainer's note on it. What was left was small, and a change to the neighbouring field of the same function
    was open: one comment there, with the line, the standard's paragraph and a check of 25 lines that uses only their package, and no new report.
    Maintainers are flooded with machine-written reports; a duplicate costs them more than the finding is worth. The owner sends it, after running
    the check himself. (a private radio project, 2026-12-30)
- **When a netlist puts a new output on a pin that was unused, grep the init code for that pin**
  (DroneChirp-ECP5 rp14, 2026-12-01). The heater arm line moved onto PA1, and the table of
  outputs gained it, but hw_init() went on to set "the unconnected PA0/PA1" back to analog after
  the output loop: on the chip the arm line would never have driven, and no heater would ever
  have run. Every host test passed, because the hardware layer is the one file they replace.
  For each pin a revision touches, read every write to its mode register, and give the
  target-only file its own check: preprocess it for each build variant and flag any later mode
  write to one of its outputs (DroneChirp's `firmware/test/test_pin_modes.py`; it finds the
  planted bug).
- **Set the speed of every pin that carries a clock or an edge: an STM32's reset value is the slowest.** SPI at 8 MHz ran on pins left at
  OSPEEDR 0: 2 MHz at most, edges of 75 to 100 ns in a half period of 62.5 (DS12232 table 53). Every host test passed.
  List each pin's rate and the rise time its receivers ask for, and let the pin check read the speed register too. (DroneChirp-TXR and
  DroneChirp-ECP5, 2026-12-24, found by reading)
- **When a netlist moves a load to the other side of a fuse or a switch, search the firmware for every use of that rail's reading.** Two
  regulators were fed ahead of the heaters' fuse so that a trip would leave the synthesizer running; the firmware still took the
  voltage behind the fuse as their input and switched it off. (DroneChirp-TXR, 2026-12-24, host test)
- **Read what a vendor library writes to a flash's status registers before trusting its block protection**
  (DroneChirp-ECP5, 2026-12-01). LiteX's liblitespi, built with `SPIFLASH_MODULE_QUAD_CAPABLE`,
  "enables quad mode" at every BIOS boot by sending 06h then 01h 43h 07h. A W25Q128JV takes those
  as SR1 = 43h, which clears the block-protect bits, and SR2 = 07h, which sets SRL and locks the
  status register until power-off. So no later code could protect the golden image. The -IQ
  part ships with QE already set; the fix was to drop the define. Give the flash model in the
  host tests the real status-register rules (BP, SRL, volatile and non-volatile writes), so a
  boot sequence that breaks protection fails a test.
- **Test a chain of shift registers with a pattern and its inverse, not with the present setting.** A self-test that shifted the present setting
  through and compared it passed a bit that was stuck at the level it happened to have; it showed only when a change of the idle state
  moved that bit. Both polarities can go through without a latch pulse, so nothing at the outputs moves. (BenchRF, 2026-12-23; found on the simulated board)
- **A program that types to a firmware's shell waits for the echo of each letter and for the prompt after each command.** Many small cores have a serial port that holds one byte and read it from the main loop. White Rabbit's
  shell hears nothing for 110 ms after a link comes up, while it reads the fibre module's memory, and "mac get" sent at full speed arrived as "me". No error is raised: the command is simply not done. Reading "until nothing has
  come for a while" takes that silence for an answer. Found by running the real program against the whole design in Verilator, with the core's own firmware. (ECP5-white-rabbit, 2026-12-25)
- **Run a unit's PC driver against the firmware's simulator from its first second.** BenchRF's driver failed only there: for the first second
  the temperature sensor has no reading, so the status command that a person types right after plugging in raised an error. A stand-in written with
  the driver never showed it. (BenchRF, 2026-12-23) Say in the driver's notes how the simulator ends: this one ends when its standard input closes, so
  started in the background of a shell it was gone at once, a stand-in's pseudo-terminal took its number, and the driver's test "failed" against
  that. Start it from the test with a pipe that stays open. (2026-12-24)

- **Give a detector a second event on the heels of the first.** A pulse detector's clear had two nonblocking assignments in
  one always block, `clr <= start;` and further down `clr <= 0;` under another condition. The last one wins, so a stronger
  pulse that restarted the measurement did not clear the sums, and the answer lay between the two frequencies. Fourteen
  test runs of single pulses never started it twice. A sweep of 216 pairs, 25 to 120 ns apart, gave 23 to 33 wrong
  answers over eight seeds, and 0 to 4 once mended. It now runs in every build and fails with the old code. Write one
  assignment for each register, with the whole condition in it. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **Two converters, each with its own clock into the FPGA, need their words lined up, not only their bits.** Each gearbox
  and each clock-crossing FIFO leaves reset by itself, so I and Q can start one or two words apart and every single-channel
  test still passes. Plan a whole-word delay, a training pattern common to both, and an output that stays silent until they
  agree. (a private radar receiver board, the same review, 2026-12-23; found by reading, not yet tried on a board)

- **Run the compiled program, not only its logic, against the netlist before ordering.** A simulator that replaces the hardware layer cannot see
  a swapped pin, a missing pull-up, a pulse too short or a wrong start. BenchPower's RP2354A binary ran on an emulated chip (BenchRF's) wired from
  KiCad's netlist, and showed six faults that 95 tests on the simulator had passed: old converter readings taken as new, expanders and a supply
  blamed while a shared stop line was still rising, a pin taken from the bus before its STOP was out (BenchPower, 2026-12-23, simulated).
  Hertz to Heart's passed 5177 checks of its logic and then showed five faults in a day (2026-12-24). Run the new tests on the old program as well:
  a test that passes there does not test the fix. EGGdy Currents' passed 4177 host checks and then showed three faults in its first hours, with the coils, the
  bridge pulse by pulse and the magnets modelled too: a sensor read while it wrote, a current 7 mA low, a "done" that never came (2026-12-24, `firmware/emu/`).
  - **Run it again after a new layout, too.** An emulator that takes each wire's capacitance from the board file changes with the copper. Hertz to Heart's redraw made SCL 8 mm longer than SDA, and with
    the same program and the same circuit every I2C stop read as a start with no hold time. The fault was the emulator's: it moved both wires at one instant, where the RP2350 holds SDA for
    `IC_SDA_HOLD` (300 ns from the Pico SDK) after every fall of SCL, stops and repeated starts included. When two events share an instant, ask what the chip puts between them. (2026-12-25; EGGdy Currents had met it a day before)
    Let the model of the target check that time in every test, against its data sheet, also while it is not the one spoken to (Happy B-Field Day). A TMAG5273 at 1 MHz wants 120 ns and gets 127 from the SDK.
    Then put the fault back at each place that ends a transfer: one after an unanswered address went unseen, because the tests that lose a chip excuse every finding with "I2C" in its name. (EGGdy Currents, 2026-12-25, emulated)
  - **The host tests need no second version.** DroneChirp-TXR's files run unchanged on its STM32 program: the chip models meet the emulated
    pins at the netlist's nets, the processor's cycles make the time, and a function that a test calls is called inside the
    emulated processor. The few checks that only the PC's clock can meet stand in a list with their reasons. (2026-12-24, `firmware/emu/emu.c`)
- **Write each output once in a round of the main loop.** An LED that was set by its rule and then set again by "identify" was lit for a part of every
  round. A host test looks between two rounds and sees nothing. (DroneChirp-TXR, 2026-12-24, emulated)
- **Take the emulated board's truth from the copper, the netlist and the data sheets, never from the firmware's headers.** A sign that is wrong in a header
  is then wrong against something. EGGdy Currents works out its coils' fields and ohms from the tracks in the board file; that showed the ohms of one phase
  14 % too low in the design's own sums. (2026-12-24, `firmware/emu/truth.py`)
- **Do not sample a switched current at a round interval.** Fifty microseconds is nine periods of a 180 kHz PWM: every sample met the same point of the ripple, and a
  round field measured 1.35 to 1. Take the mean from the charge that has flowed. (EGGdy Currents, 2026-12-24)
- **Choose constants on a hundred random starts or more, and test the winner on starts it was not chosen on.** With 27 trials a change from 95 to 98 % cannot be seen, and
  the best of twelve variants is partly luck. Two of twelve held up on 480 fresh starts. (EGGdy Currents, 2026-12-24)
  Judge a change of a protocol in the same way: one seed gave 0.82 or 1.0 for the same setting, and 30 seeds showed what the change did. (a private radio project,
  2026-12-30, simulated)
- **A sensor that measures freely will one day be read while it writes its results.** Start each measurement with the reading of the last (the TMAG5273's trigger bit in the
  register's address), and let the emulated part report a reading that falls on the end of a conversion. (EGGdy Currents, 2026-12-24, emulated)
- **Cut every wire of the netlist, one at a time, and ask whether anything notices.** 1576 cuts took six minutes on 8 processes. Each one
  that nothing notices is a missing test, a missing rule or a part that does nothing. Data-sheet rules looked up in the netlist found 1269 of them in a second (BenchPower `firmware/emu/cuts.py`,
  `rules.py`, 2026-12-23). Exchange every two neighbouring pins as well: of 1654 faults planted so in DroneChirp-TXR's netlist its checks missed
  204. A table of 489 pins, typed from the makers' pin tables and not from the netlist, holds them (`tools/net_check_config.py` PINS, 2026-12-24).
  Before excusing a miss, read the pin's row in the data sheet: the chip's own pull decides what an open input reads (LMG1025, IN-). A limit above the ADC's full scale cannot fail.
  - **First compare good boards started a few milliseconds late: they must count as equal.** One cut had passed as "noticed" by chance (an outlet read just
    before or after it tripped); nothing used that wire. (BenchPower, 2026-12-24)
- **Try an asynchronous event at many moments, and count how many of them catch a planted fault.** Forty presses of a stop button, 0.2 ms apart, caught
  a planted race by luck: a change elsewhere moved the timing and it slipped through. 160 presses at a step that is no multiple of the
  loop's period caught 24 of 24 (BenchPower `test_button_at_any_moment`, 2026-12-23).
- **Give the simulated board every load the real one will meet before trusting a fault detector.** "Driven, but the tank's volts are
  low: the supply is dead" also describes a token lying on the coil. The simulated board tripped it in the first run; the cure was
  a lower threshold that counts only at high drive. (Hertz to Heart, 2026-12-23, `firmware/test/test_tank.c`)
- **A simulated plant made of pure sines hides whatever lives in the edges.** A resonant coil's start-up sweep passed 93 tests on a phasor
  model. With the same bridge stepped in time, its dead time and the supply's step included, a third of them failed: at the sweep's gentle
  drive the detector saw the edges and not the resonance, and the firmware would have settled on a wrong note and stayed there. Step the
  power stage in time (70 cycles take 0.1 ms on the host; remember the answers) before trusting anything that measures it. (Hertz to Heart,
  2026-12-24, suspected by GPT-6.3 Astra, then reproduced; `firmware/test/sim_board.c`)
- **Whatever the firmware learns at start, learn twice and compare.** A small heart moved during the two seconds of learning was taken for the
  empty coil, and stayed so. Two looks that differ mean that something moved: start over, a limited number of times, and again a
  minute later. Test it by moving the thing at every tenth of a second. (Hertz to Heart, 2026-12-24, a fresh reader; `test_tank.c`)
- **Two people holding hands move both pads; one person who touches something earthed moves one.** Judge a skin circuit by the lesser of the
  two readings, each against its own idle, and take a median over whole mains cycles: hum that clips at the rails drags an average
  exactly as a hand does. (Hertz to Heart, 2026-12-24, simulated; `firmware/src/touch.c`)
- **Read a touch pad beside a transmitting coil at several points of the coil's wave, and average.** The coil's end carries some 15 V at 450 kHz, and
  readings taken at chance moments turned 150 mV of it on a pad into hands that nobody had there. Eight readings, each an eighth of a period later than
  the one before (timed by the PWM's own counter), cancel it: 600 mV did nothing. (Hertz to Heart, 2026-12-24, on the emulated board; the coupling itself
  is not measured; `volts_round()` in `firmware/src/main.c`)
- **Never learn a lower reading as the bare pad at once.** Somebody who also touches earth makes a pad that hangs from ground by 1 M discharge faster, which
  reads as less than nobody there. Taken for the new baseline, it left the pad "touched" for five minutes after they let go. Ask that a lower reading
  lasts 20 s, and call one below what the board's own capacitor gives a touch. (Hertz to Heart, 2026-12-24, on the emulated board; `firmware/test/test_people.c`)
- **A block that keeps something beside the system's time follows the time's number, not a count of its pulses, and stops with a flag when the number
  jumps.** A time-code encoder moved its calendar on each start of the node's second. That second can start twice (the local count ends, and the
  master's pulse comes a few cycles later), and when a slave takes its master's time the number jumps by years: the code would have gone on, wrong, with
  nothing to say so. Now the calendar moves only when the second's number is the one after its own; any other number stops the code and sets a bit that the
  PC's program reports. Plant both in the block's test: a second a few cycles long, and a jump. The test also showed that the jump reaches the block one second
  late, because the number is taken in the middle of the second before. (ECP5-white-rabbit, 2026-12-24; simulated, never on hardware)
- **Test a LiteX part through a real register bank, by the registers' names, not by writing its signals.** In Migen's simulator a part's first test wrote the
  registers' storage and saw nothing happen: the fields had not followed. A bank made in the test (`csr_bus.CSRBank(dut.get_csrs())`) and written by address,
  as the PC writes it, tests what the software will see as well: a register wider than the bus is several addresses, its upper part first.
  (ECP5-white-rabbit, 2026-12-24, `gateware/g6/simbus.py`)
- **Generate the design at its real size in the same sitting as the scaled-down test.** A block was simulated with a second of 2000 clock cycles. A width
  written as "27 less the counter's width" was right there and zero at 125,000,000, so the real build stopped; and a time stamp built from the short
  counter put its fields where the software did not read them. Give a field that software reads one fixed width, whatever the scale.
  (ECP5-white-rabbit, 2026-12-24)

- **Work out when each counter overflows, make it turn over where everything timed by it comes out even, and start a test just before that moment.** RabbitEars'
  word count had 40 bits, 73 minutes at 250 MHz. The code table ran beside it with 8000 words, and 2^40 is 3776 words more than whole codes: from the first overflow
  on, the program put its copy of the code that far off, and no link could be joined until the FPGA was loaded again. Nothing showed it: every simulation lasted 0.2 s
  and the longest bench run 43 minutes; the first run over a night found it. Now the count turns over at the last whole code below 2^40, the program counts on past
  it, and four of the simulator's links begin 30 to 150 ms before it (the old counter fails the three that were tried with it, one with the bench's own message). A double that holds hours in seconds
  has no picoseconds left either: subtract whole periods as integers first. (RabbitEars, measured, simulated and mended 2026-12-25)
- **Compile the host tests with `-fsanitize=address,undefined`.** It found a left shift of a negative number in a clock filter that had passed 110,000
  checks. C leaves the result of such a shift undefined, so the chip's compiler may give another one. (GCC 15.2; a private radio project, 2026-12-30)
- **Test a scheduler with as many units as it is made for: two hide what ten show.** `for (i...) next = (next + i) % n`, with `next` changed inside the loop,
  skipped entries, so that some radios were never told of their slots. A run with two radios passed, one with ten did not. Copy the starting point of a rotation
  before the loop that turns it. (a private radio project, 2026-12-30, simulated)
- **Never wait for a time that the clock cannot show.** A wait for a tick that was no multiple of the timer's step went round for ever. Round up, in the one
  function that waits. (a private radio project, 2026-12-30, simulated)
- **Let the simulated hardware be waited for by events, not by polling.** A driver that read a chip's BUSY line every 2 us of simulated time made a run of 180 s
  take 5.9 s; with a function "wait until ready" in the hardware layer it took 1.0 s. (a private radio project, 2026-12-30)
- **Keep one scenario that must fail for each thing the scenarios are to catch.** Two of a radio simulator's have a processor that is too slow (2.5 ms a call) and
  a synthesizer that is too slow (1 ms to lock). The check runs both and stops if one of them passes. (a private radio project, 2026-12-30)
- **Draw what the pins do in one real cycle of the simulated board, and look at it.** The picture showed a power amplifier's bias on for 4.3 ms before a packet
  of 1 ms. The rule for the order of the pins was kept, so no test had complained. Now it is on for 0.65 ms at most without a signal, and every scenario fails above 1.2 ms.
  (a private radio project, 2026-12-30, simulated)
- **End a simulated run later than the longest delay in it.** A run that stopped 20 s after the last message counted messages as lost that were still being
  repeated, up to 50 s later. It looked like a fault of the protocol. (a private radio project, 2026-12-30)
- **Cut an event-driven simulation at every event that can reach the receiver, not only at the receiver's own.** A model cut each packet into
  stretches at its own unit's switch and looked at the middle of each. A neighbour's switch closed the receiver 322 us before the slot's end, and the
  model saw nothing; a reviewer had traced the edge by hand. Cut at every such event, the old timing gave 1072 complaints in one scenario. (a private
  radio project, 2026-12-30, simulated)
- **List the states that the real part can be in, and give its stand-in every one of them.** One that always answered "all is well" hid what nobody
  had thought of: the real part has seven states, and one of them, "has a key and cannot use it", was taken for ready. (a private radio project,
  2026-12-30; found by reading, then simulated)
  For a part with a memory of its own, model what clears it before you model what it does. A clock chip's stand-in of 16 bytes and one register,
  written by the program's author from the same belief, passed 7,500 power cuts. The model that replaced it, 140 lines from the manual, has the chip's
  reload, its midnight, its coin cell and its flags; with it the old program lost its stored secret 200 times of 200. (a private radio project,
  2026-12-30; simulated)
- **Put the real thing in the place of a stand-in before believing the timing.** The stand-in's message was 4 bytes shorter than the real one. With
  the real one a frame was full to 38.5 of its 40 ms, the next one was planned too late, and a radio behind a relay joined its network after 17 to 23
  s, not after 9. The first run showed it. (a private radio project, 2026-12-30; simulated)
- **Run the files that touch the hardware on the PC as well, with the few SDK functions they use replaced.** A file of 190 lines that keeps settings
  in flash had been "compiled only" for a whole phase. Six empty headers and forty lines of modelled flash showed in the first second that nothing it
  stored could ever be read back; it held three faults. (a private radio project, 2026-12-30; Pico SDK 2.1.1)
- **Draw the rare value on purpose.** A receive filter chosen wrongly for one channel in 250 passed 240 random slots. A run that allows only the
  channels beside the filters' edges meets them 37 times in 600 slots. A planted fault showed the gap. (a private radio project, 2026-12-30;
  simulated)
  Where two users share a port, aim the bench at the change of hands. Changes at random times met a running transfer in none of 700 slots, and the
  planted fault survived; every second change now falls into the middle of one. (a private radio project, 2026-12-30; simulated)
- **When a bench's random numbers change, look at the bench's own limits again.** A clock that stopped for 4 us was reported as an amplifier left on.
  The guard under test rightly ignores stops shorter than 10 us, and the bench had never before drawn one so short during a burst. (a private radio
  project, 2026-12-30; simulated)
- **A test that reads another author's table asks what is true of any such table, not what stands in this one.** Five tests broke on the day that the
  table of levels was improved. Now they ask that more input never gives less output, and that nothing stands above the budget. (a private radio
  project, 2026-12-30)
- **Count what became of every order, and let the bench add the counts up.** Bursts sent and bursts not sent must together give the bursts that were
  planned. Without the second counter a burst that another board had refused looked sent. Test a counter called "all others" for "all", too: bursts
  dropped before they had a slot were in neither, and a bring-up test that queued impossible packets read 0 in both. The bench now interrupts the
  planner at random clocks and wants the sum to equal the number of orders. (a private radio project, 2026-12-30; simulated)
  A share of messages delivered has to say what it leaves out. "Arrived, of those accepted for sending" stayed at 100 % while a planted fault made a
  full queue refuse a third of all commands. Print the refused ones beside it, and let a test demand that there are none. (a private radio project,
  2026-12-30; simulated)
- **Cap the log of a bench.** With one wrong setting every clock was a violation, and three minutes wrote 1 GB to a shared disk. Let it stop itself
  after a set number of violations. (a private radio project, 2026-12-30)
- **A part's memory works line by line: test it with the same line twice.** Two faults in a row, on different lines, let the step that arms an input
  port again be left out with every check still green. The planted fault that stayed unseen showed it. "Chance" was the first guess, and three seeds
  with the same result refuted it. (a private radio project, 2026-12-30; simulated)
- **Test the participant that does nothing.** Every simulated unit of a network had something to send, because that makes a test interesting. The one that
  only listened got 13 % of the traffic, for the system learned of it only when it spoke. Put one silent member into every scenario. (a private radio project, 2026-12-30;
  simulated)
  The same member showed a second fault. The time was written to flash just before a radio sent something, so one that only listened did not know even
  the year after a power cut with an empty coin cell. Store what a device knows when it learns it, not when it first uses it. (a private radio
  project, 2026-12-30; simulated)
- **Start one test from the state in which a device leaves the factory.** Every simulated radio came from a workshop that had set its clock, so all
  240 runs of "starts by itself" passed. A radio with a clock that nobody had set could never have started: the only code that sets the clock ran
  after a start. It was found by asking of each sentence of the finished page which line of the program does it; the test that was then written found
  a second fault within a minute. (a private radio project, 2026-12-30; simulated)
- **Test a reader with its author's own writer, not with bytes made by yourself.** One board's program packed a memory and another's read it. Compared over
  all channels, two steps at the edges of bands showed where the two disagreed; the example in the file has one channel and could not. (a private radio project, 2026-12-30)
- **A model of a register bank that accepts everything tests nothing: give it the logic's own rules.** The first test of an FPGA's set-up wrote a table and
  read it back. A model with the logic's rules refused the second set-up at once: a core that runs with a wrong clock takes a new configuration for "too
  late", for ever. Halt a unit before you set it up again. (Verilator; a private radio project, 2026-12-30; found by a test)

- **Before running a simulation's tests side by side, find the file they all write.** Each test process compiled the same design into one
  `build/tb_cosim.vvp`. With four at a time one test hung until its 160 s limit; alone it took 2 s. Compile to a name with the process number and
  `os.replace` it into place. Eight boards' co-simulations then ran together. The likely cause was a half-written file, judged from the cure: the hang was
  not taken apart. (iverilog, pytest; AMOD-and-RFMOD, 2026-12-30)
  **"Free just now" is not "mine".** Tests looked for free network ports, let them go and opened them later; a second copy of the same tests took them
  in between. Hold a thing for as long as you need it, by a guard port or a lock. (a private radio project, 2026-12-30; found when two checks ran side
  by side)

## Proofs and exact comparisons for gateware

- **Do not exempt reset from a safety property.** An assertion with "unless reset" hid that the reset itself moved the antenna switch in the same
  clock in which it lowered the amplifier's enable. Make reset an ordinary input of the proof, and after a proof has passed read its exemptions again:
  that is how it was found. (SBY 0.70; a private radio project, 2026-12-30)
- **Compare pins to the clock and words inside the core to the bit, not "about then" and not at the output alone.** The exact comparison of 1000 slots
  gave three small errors in the model and the core that a tolerance of one microsecond would have hidden. A transform that rounded down in place of
  to the nearest gave the same rounded output samples in 60 bursts, so that planted fault survived until the transform's own words were compared.
  (Icarus Verilog 14, Verilator 5.053; a private radio project, 2026-12-30; simulated)
  No comparison sees what model and logic both have wrong because they were written from one idea. A counter was wrong in both, and 1000 slots were
  "equal to the clock" in every word; it showed only when a third part needed the same fact for another purpose. For each fact that the two share,
  look for a second user of it, or for a rule from outside that is checked by itself: "at each recall exactly one pin moves". (Verilator 5.053; a
  private radio project, 2026-12-30; simulated)
- **Hold your quick model against the real logic with your own program's writes.** Recording the writes with their times and playing them into the simulated
  FPGA took a hundred lines, and found two places where the model counted at another time. Compare the answer to every read, not only the end.
  (a private radio project, 2026-12-30; simulated)
