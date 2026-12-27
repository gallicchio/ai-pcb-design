# Firmware and gateware

## Firmware before ordering

- **A program that somebody else wrote, for another board or another chip, is run at this board's pins before the order: "unchanged, and its
  pins agree" is not a test.** Two debug probes were to run Raspberry Pi's debugprobe, pinned to a commit, with a check that its pin numbers
  equal the board's. Three reviews passed that. Run on the emulated chip it could not read one bit (the rule on an RP2350's pads, under
  "RP2350 and Pico SDK"), and it showed a level in the circuit that no test had looked at. The emulator has one processor and the program wants
  two: a copy with one line of its FreeRTOS settings changed ran all of it but the split between the cores, and the result says so.
  (BenchPower, 2026-12-24)
- **A check that the data sheet leaves in doubt must not stop the rest of a self-test.** A self-test broke off when a
  synthesizer's die number did not read back through its MUX pin, the one sequence in which the data sheet's figure leaves a clock
  in doubt. On the first board the whole test would have measured nothing, with nothing wrong. Now it says that the number did not
  read and goes on, as long as an independent proof holds (a detector hears the source). Found by a reviewer that read the firmware
  against the data sheets; tested on the simulated board and on the emulated chip. (BenchRF, 2026-12-24)
- **Firmware is part of the design.** A board with an MCU or FPGA needs its first
  firmware written and building before the board is ordered. That shakes out pin and
  clock choices: the GPSDO's I²C driver could not *read* until bring-up (GPSDO r30
  #28).
- **A reset must clear every valid bit of a pipeline, and a test must try it at every clock.** A radar's reply engine cleared its state on
  reset but not two flags already on their way: they set the key a clock later, with the engine idle, and the transmitter stayed on for good.
  44 of 254 reset times did it. The test loops the time of a one-clock reset, and of the real reset's length, over a whole event and its answer, and wants everything
  silent two clocks later; it takes 2 s. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **A reset does not recall what was commanded just before it.** A sweep controller that was reset within 20 us of
  triggering its synthesizer sent its first serial word just as the synthesizer raised its flag, which forbids serial
  words: the reset had forgotten the trigger and the synthesizer had not. 100 of 2400 reset times did it, found by the
  test of the rule above. After a reset, wait out the longest answer of everything the logic may have asked for before
  doing what that answer forbids; here, no word until the flag has been low for 82 us. (DroneSAR's head controller,
  2026-12-24; simulated, no board)
- **Write the experiment's gateware before ordering too, and read its reset state against the
  board** (CostasLink Response 15). Writing the safe state (`safe()`: TX muted, loop held,
  receive) is what found that the board's own idle was not safe (`guide/fast-digital/`, "rests where an
  absent host leaves it"). Keep a REVA_CHANGES list while writing it, each entry found / what /
  change / state.
- **Logic clocked by the board it controls needs a second clock that watches the first.** A radar head sends its own
  50 MHz to the FPGA, so that triggers keep step with its synthesizer. When the head loses its supply that clock stops,
  and logic without a clock keeps its outputs: the amplifier's enable stays high into a board without power, and is
  still high when the power comes back to a synthesizer that has forgotten its registers. Reading the reset state
  against the interface found it; no reset test can, because a reset needs the clock. A watcher on the FPGA board's
  own oscillator now holds every line low while the other clock is still, and the controller in reset until it has run
  again for half a millisecond. Compare the two clocks through a divided square wave, not edge by edge: 50 and 25 MHz a
  few parts in a million apart show a sampler the same level for seconds. Ask of every clock a design is given: what
  do my outputs do when it stops? (DroneSAR, 2026-12-24; simulated with the supply cut in mid-sweep, no board)
- **Try a board's controller in a real FPGA before that board exists: a second bench design makes the missing clock itself and takes it away when the PC says so.** Any FPGA board with a clock
  output and a clock input does, joined by one cable. A PLL makes the clock, an output register gates it in whole pulses, and the PC stops it by holding the serial line low for more than 10 ms. One
  script asks the same questions of the simulation and of the board. DroneSAR's passed in under two minutes on ECP5-2ADC-2DAC: a lost clock noticed 20 times out of 20. It cannot show two clocks that
  drift, since both come from one oscillator. (DroneSAR, 2026-12-25; measured)
  - **Time a break on a serial line by the baud rate, not by the PC's clock.** 2 ms asked of pyserial's `break_condition` lasted 8.6 ms by the PC's clock. A zero byte holds the line low for nine bits: 7.5 ms at 1200 baud,
    15 ms at 600. So a break just short of the limit can be tried as well as one just over it.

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
- **Let time pass in the simulator while the PC computes and while a command travels.** RabbitEars' joining of two radio links
  passed 14 cases in a simulator that stood still between commands. With 0.5 ms a command and the PC's own sums counted, it
  failed every time: at 20 ppm the code ran away by 5 words a millisecond. Whatever must happen at a moment belongs in the
  program on the board; the PC sends a rule, not a number that is true now. Run long enough for the clocks to part, too:
  slots lined up once are out of line after 0.2 s. (2026-12-24, simulated; `gateware/sw/rabbit.py`, `SimLink`)
- **Compare a time measurement with the truth and not only its scatter.** A test that allowed any fixed offset passed a link
  that sat on the wrong one of the carrier's 86 ps steps at 1 km. (RabbitEars, 2026-12-24)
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

- **Close a tracking loop on the board, never over a network.** One lost packet silences ssh for 200 ms, the shortest time after which Linux sends it again. RabbitEars' PC steered its receivers that way:
  two free crystal oscillators ran apart by 11 ns rms in 200 ms, a third of the code's chip, and a night lost 18 links, each after a pause of 226 to 261 ms. To find such a
  cause, log how long each loop was left alone and hold the losses against it; then make the pause on purpose and count. The loop now runs in the small program on the
  board, every 4 ms, and the simulator has a case in which the PC says nothing for 0.3 s. (RabbitEars, measured and mended 2026-12-26)
- **A measurement of a transceiver's state can move that state.** Switching a GTH or GTP receiver to its own loopback and back lets the clock recovery stop at another place within a
  bit: the flight time over a cable moved by up to 4 ps from start to start. Ask once after each reset and remember the answer. (RabbitEars, measured 2026-12-26)
- **"It runs" is no proof that the last command was taken.** A tool loaded a new date into a running code generator, read the status bit "running", and said
  done; the bit was the old load's. Ask for the state that only success gives (running and nothing waiting), and let "off" clear the state. The test's stand-in had
  ignored the earlier load, so it could not show it. (ECP5-white-rabbit `wrfull.py irig out`, 2026-12-24)
- **"Nothing there" needs the counter that would have moved.** A decoder that never locked was reported as "no pulses at all" with a 1 pps on the jack. Read the input's own
  edge count before and after, and say the number and what it looks like. (the same)
- **Sweep an asynchronous command over every cycle around the event that it may meet.** A load that crossed clocks in the very cycle in which an earlier one was carried out
  put the new time on the old one's second: one cycle in 125 million, found by reading, then shown by a loop of 24 runs that fails on the old code. Take new values in only
  where no event is in hand. (ECP5-white-rabbit `gateware/g6/test_irig.py`, simulated, 2026-12-24)
- **A strobe "at the moment of" something has a delay: simulate it, and write the number beside the test point.** The White Rabbit core's calibration strobes come 96 and
  88 ns after the frame's start delimiter, through its synchronisers; the notes had said "when the frame leaves". (ECP5-white-rabbit, 2026-12-24)

- **A test partner must speak the protocol's start-up, not only its idle.** A first bitstream gave its White Rabbit port a partner on the same board that sent gigabit
  idles, and the plan said "the link comes up". The port's firmware negotiates first (IEEE 802.3 clause 37) and never says "up" to a partner that only idles: a
  perfect board would have failed its first transceiver test. Answering takes ten lines. Run the partner against the real port's logic in simulation before the plan
  relies on it. (ECP5-white-rabbit `gateware/g5/test_idle.py`, found in review, simulated, 2026-12-24)
- **"Valid" is no proof that the pulse comes: count the pulses, and compare nothing while the count stands still.** A timing core said "time valid" and gave no 1 pps,
  because its generator closes the output while the fibre link is down unless a register bit is set (CERN's `PPS_UNMASK`; only one of their boards sets it). The
  gateware behind it ran on by itself, and a check "no second slipped" compared 0 with 0 and passed. Now a register counts what arrives, and the tools say NOT CHECKED.
  (the same, 2026-12-24)
- **A pin that must go to its safe level needs a way there that uses no clock that can stop.** The disable pin of a radio module rose in good order after a watchdog, an
  unplugged module or the PC's switch, every step on the lane's own clock; with that clock stopped in a slot the module would have sent for ever. A second
  path on another oscillator's clock now raises it when the first clock stands still for 1 us or has not obeyed for 16 us. Test it by stopping the clock. (the same, 2026-12-24)
- **Loading the FPGA is not a power cycle: its registers go back and the chips around it keep theirs.** A tool looked at an I2C expander to see whether a board was
  "just switched on"; after a new bitstream through JTAG the expander was still set, so the delay lines stayed at zero with nothing said. Leave a mark in a register that a
  loaded bitstream clears (LiteX has `ctrl_scratch`), and look at both. (the same, 2026-12-24)
- **A new watch over a running system can be the fault: give its sensor time for a first whole reading.** Firmware that switched a radio off when its receive clock read wrong looked at a counter with a
  reading every 84 ms, so for up to 126 ms after the start it judged a partial count. It also kept a bad reading from before the radio was last switched off. Wait longer than the sensor's worst first
  reading, clear the count of bad readings whenever the thing watched is off, and run every start, stop and restart again after adding the watch: one scenario of twenty showed it, the last to finish.
  (a private radar receiver board, 2026-12-26, found in simulation)
- **Take a time-out on a hard block from the bench or the data sheet, never from its simulation model, and give the block's stand-in the real time.** A transceiver's receiver never came up on a Brain-1:
  the reset sequence gave up after 4 ms and began again, for ever. An Artix-class GTP at 1.25 Gb/s needs 2.5 ms for the first step alone (RXPMARESETDONE) and 4.4 ms in all; Xilinx's own model does that step in
  microseconds, so every simulation passed. The limit is 40 ms now, and the test's stand-in takes the measured time. (ECP5-white-rabbit `gateware/peer/test_peer.py`, measured, 2026-12-25)
- **Before you widen what an actuator can do, find every gain in front of it, and simulate the start from both ends of its range.** To quicken a clock loop its word was given +-183 ppm in place of +-14. It never
  locked: before lock the firmware multiplies its gain by 20, the first swing went past the point where its detector reads a slow clock as a fast one, and it stayed at the end stop. The same trap can wait at the far
  end of a range that moves by itself; ours now starts over from the middle after a second at the stop. Raise the gain after lock. (the same, `gateware/g5/loop_model.py` gives the measured -288 ppm, 2026-12-25)
- **A setting that the shell confirms is not in use until its effect is seen.** "Setting calibration parameter t24p to 7100" was printed, and the stamps went on with the built-in 2389 ps: CERN's firmware reads the
  stored value only at its start. The round trip was 3.3 ns short, and that number, 8000 - (7100 - 2389), gave it away. Read back the value that the working code uses, or measure a known shift. (the same, 2026-12-25)

## Protocols and host tools

- **A bus adapter's write must wait as long as a busy instrument does** (GPiBridge firmware 0.4.2 on
  an HP 33120A, 2026-11-18). One handshake limit of 1 s served writes too; the 33120A held NRFD
  longer after a message's first byte, the adapter dropped the rest, and the half-message left the
  instrument looking dead. The Prologix manual gives its read timeout to reads only. A listener that
  is busy is normal IEEE-488; give writes their own long limit (NI's default is 10 s), and test it
  with a simulated listener that stays busy.
- **A host tool must set every option of a shared adapter it relies on** (GPiBridge's
  `gpibridge.py`, 2026-11-19). The bring-up's library had switched on "append 0x04 after
  EOI" for its session; the tool, run next, read an answer to its newline, and the 0x04
  left behind became the first byte of a capture file, which sigrok then refused. Settings
  a program does not save still outlive it in the device. Set them all on opening, and
  test with another program's settings left in place. Likewise say why a query got
  nothing: a parked adapter (off the bus) answered nothing for 70 s and reported only
  `ok: false`.
- **A protocol copied from another product copies its dead ends** (GPiBridge, the Prologix
  `++read`, 2026-11-19). Its timeout runs between bytes, so an instrument that keeps
  talking without EOI (an HP 5316B addressed to talk) held the adapter for good, every
  host command queued behind the read. Give the host a way back that keeps the copied
  behaviour for every program that worked before: here, input sent after a read began ends
  it, but not input already waiting when it began (commands sent in one write). Put a
  "never stops" instrument in the simulator, and test both cases.

- **A driver empties the unit's error queue before it sends, not only after.** BenchRF lets a connection go by itself when the DC at a port
  moves, and queues an error. The driver read the queue after each command, so the next command, whichever it was, was raised as the one that
  failed, and it had been carried out. Now what is in the queue beforehand is raised as the unit's own doing and the command is not sent
  (the exception says so, `.before`). **Not for what switches off:** for two hours that rule also held back `reset()` in a `finally` block, just when the
  unit had something to report. Off, clear and reset are sent first and raise afterwards. (BenchRF, 2026-12-24)
- **Press Ctrl-C at a thousand moments of a driver's query, and look at the hardware after the `finally` block.** BenchRF's driver, interrupted while a
  reply was on its way, read that reply as the answer to its next question: `reset()` failed on it, was never sent, and the route stayed up. A late reply
  after a timeout does the same. Remember that an exchange is open; when the next one begins, send a marker query (`*IDN?`) and drop everything up to its
  reply; send what switches off before reading anything. Three moments picked by hand passed; a timer swept in steps of 3 us over the simulator then
  found the case where the bytes just read are lost, so that no count of replies is right. After that 3650 presses left nothing on. (BenchRF, 2026-12-24)
- **A driver kept in another repository goes stale the day the command reference changes, and its tests do not show it.** BenchRF's driver, a
  day old and written before two reviews' fixes, said an empty jack reads 0.95 to 1.55 V (the firmware: 1.11 to 1.39), gave a path's loss as
  12 to 22 dB (11 to 14 dB at 1 GHz, 20 to 24 at 6 GHz), and did not say that RF must be off while switching below 100 MHz. All its tests
  passed against the new simulator: tests hold calls, not the figures in a docstring. The author of a layer built on top found it by reading
  both. Have the board's generator write the figures another program needs as a file, checked against the reference in the build
  (`gen/jacks.py`, `bringup/jacks.json`), and put "read the driver against the reference" in the hand-off for every change to the
  reference. (BenchRF, 2026-12-24)
- **Where the firmware keeps its own files in the store the user writes to, the user's commands refuse those names, and a test tries them.**
  BenchRF keeps its DC zeros and what its self-test learned as files beside the user's calibration files. A user's "create" and "finish" with
  the zeros' set and name replaced them without an error: the zeros would have been gone at the next start. Found on the simulator while
  checking whether a second program's file names could clash. The file commands now refuse the two sets in any case of letters, still list
  them, and "delete" stays, as the documented way to forget what was learned. (BenchRF, 2026-12-24)

- **Name an I2C multiplexer by its bus as well as its address, and refuse when two fit.** A ZCU102 has two at 0x75: channel 0 of one is the FMC slot, of the
  other its supply monitors. (UG1182; CostasLink-FMC, 2026-12-24)

## Board identity, sense pins and supply watches

- **Tell an open pin from a divider with the pad's pulls:** read it with the pull-up, then the pull-down. A divider
  barely moves; an open pin swings rail to rail. On the RP2350, keep the input buffer off (E9). (GPiBridge rev B, 2026-11-21)
- **A board that can see a switched supply checks it before driving the chips it feeds.** Test it with the pin
  rules on, not off as a planted fault. (GPiBridge rev B, 2026-11-21)
- **Let firmware act on sense pins only for IDs it knows,** so an old image never refuses a newer board. Freeze the
  settings layout and test an update in both directions on a real board. (GPiBridge rev B, 2026-11-21)
- **A safety check that runs only between transfers is not one.** GPiBridge 0.6.0's watch on the transceivers' 5 V
  ran from the main loop; a 3 s read went on driving 14 lines into unpowered chips after the supply fell (found by
  the firmware review, in simulation). Check inside every wait, test with the pin rules on and a bounded grace for
  the detection delay, and make an unpowered pin layer refuse to drive whatever the code above it asks. (GPiBridge rev B, 2026-11-21)
- **A rail-good gate must use readings taken after the rail came back.** DroneChirp-TXR's firmware held the PLL's
  enable until an I2C rail monitor read +3V3_PLL in range. After a 5 V dropout it trusted the monitor's last reading
  from *before* the dropout, so CE returned during the regulator's 100 ms soft start: 885 abs-max violations in the
  simulation. Timestamp every reading and accept only those taken a soft start or more after the supply returned. (DroneChirp-TXR, 2026-11-22)
- **A rail's alarm limit is the supply's lowest legal voltage less all that stands before the point of measurement.** The limit was the connector's own 3.135 V;
  a bead and a shunt behind it take 0.1 V at full load, so a carrier within its rights raised an alarm. (DroneChirp-TXR, 2026-12-24)
