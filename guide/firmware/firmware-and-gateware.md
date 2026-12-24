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

## Host tests of firmware and gateware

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
- **Run a unit's PC driver against the firmware's simulator from its first second.** BenchRF's driver failed only there: for the first second
  the temperature sensor has no reading, so the status command that a person types right after plugging in raised an error. A stand-in written with
  the driver never showed it. (BenchRF, 2026-12-23)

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
- **Take the emulated board's truth from the copper, the netlist and the data sheets, never from the firmware's headers.** A sign that is wrong in a header
  is then wrong against something. EGGdy Currents works out its coils' fields and ohms from the tracks in the board file; that showed the ohms of one phase
  14 % too low in the design's own sums. (2026-12-24, `firmware/emu/truth.py`)
- **Do not sample a switched current at a round interval.** Fifty microseconds is nine periods of a 180 kHz PWM: every sample met the same point of the ripple, and a
  round field measured 1.35 to 1. Take the mean from the charge that has flowed. (EGGdy Currents, 2026-12-24)
- **Choose constants on a hundred random starts or more, and test the winner on starts it was not chosen on.** With 27 trials a change from 95 to 98 % cannot be seen, and
  the best of twelve variants is partly luck. Two of twelve held up on 480 fresh starts. (EGGdy Currents, 2026-12-24)
- **A sensor that measures freely will one day be read while it writes its results.** Start each measurement with the reading of the last (the TMAG5273's trigger bit in the
  register's address), and let the emulated part report a reading that falls on the end of a conversion. (EGGdy Currents, 2026-12-24, emulated)
- **Cut every wire of the netlist, one at a time, and ask whether anything notices.** 1536 cuts and left-out parts took six minutes on 8 processes. Each one
  that nothing notices is a missing test, a missing rule or a part that does nothing; the four that were left have their reason written beside
  them. Data-sheet rules looked up in the netlist (what must stand at each pin) found 1269 of them in a second (BenchPower `firmware/emu/cuts.py`,
  `rules.py`, 2026-12-23).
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

## RP2350 and Pico SDK

- **An RP2350's pads have their inputs off after a reset; an RP2040's have them on. A program written for the RP2040 reads 0 at every pin it
  never set up.** Raspberry Pi's debugprobe (commit 262f962, 2026-12) reads SWDIO back on a pin of its own, behind a buffer (`PROBE_IO_SWDI`),
  with the PIO, and gives that pin no function: on the RP2040 of their Debug Probe that is enough. On an RP2354A the pin read 0 and no target
  ever answered (`PADS_BANK0`, `IE` resets to 0). The cure is `gpio_init()` of that pin, in a file of the board's added to their build
  (`CMAKE_PROJECT_<name>_INCLUDE` with a deferred `target_sources`, so that their files stay untouched). Not `pio_gpio_init()`: the program
  also sets the PIO's direction bit of that pin, and as a PIO pin it would drive against the buffer. Found on the emulated chip at the board's
  pins, not measured; a test builds the program without the file and asks that the session fails. (BenchPower, 2026-12-24)
- **RP2350 and the Pico SDK (2.1.1), two traps found on the bench:**
  - `watchdog_caused_reboot()` is true after a deliberate `watchdog_reboot()` as well. A "three crashes
    in a row go to BOOTSEL" failsafe built on it sent the board to BOOTSEL after `++rst` and two
    re-enumerations. Count crashes with `watchdog_enable_caused_reboot()`, which is a timeout of the
    watchdog the firmware enabled (the SDK's mark in SCRATCH4).
  - `flash_safe_execute()` refuses, returning `PICO_ERROR_NOT_PERMITTED` and writing nothing (an assert
    only in Debug builds), unless the other core is a lockout victim. A core 1 started only on demand
    (a capture) meant no setting was saved in any power-up that had not run one. Start core 1 at boot,
    or build with `PICO_FLASH_ASSUME_CORE1_SAFE=1` if it never runs, and put the refusals in the status
    command, not only on a log nobody reads.
- **Raspberry Pi's debugprobe builds for an RP2350 of your own without a patch** (BenchPower, 2026-12-23; built, not yet
  run). The files they offer are for an RP2040, or for a Pico 2 with other pins. Give the Pico SDK (2.3.0 or later) a
  board header that sets `PICO_PLATFORM rp2350`, defines `RASPBERRYPI_DEBUG_PROBE`, and puts the Debug Probe's five
  LED pins on GPIOs that go nowhere; wire SWCLK 12, SWDI 13, SWDIO 14, TX 4, RX 5. With `-DPICO_NO_PICOTOOL=1` it needs
  no picotool; pack the .uf2 yourself. The FreeRTOS submodule needs its own Community-Supported-Ports submodule.
- **The SDK's USB reset interface lets the PC name a GPIO as the "activity LED", and the boot ROM drives it.** On a board where every pin
  controls something, set `PICO_STDIO_USB_RESET_BOOTSEL_FIXED_ACTIVITY_LED=1` and name no pin. (BenchRF, found by an outside reviewer, 2026-12-23)
- **The boot ROM runs none of your safety code.** Whatever the program watches (the PC gone, heat, an unplugged board)
  is not watched from the jump on, and there are three ways in: your command, the SDK's reset interface (`picotool
  reboot -f -u`), and a "three hangs" failsafe. Bring them together with the linker, `--wrap=rom_reset_usb_boot_extra`,
  and decide there what stays on. (BenchPower, found by two reviewers, 2026-12-23)
- **A failed write to something live needs an answer of its own.** "The command failed, nothing changed" is false when
  half of six lines did. Change the program's own picture only after the chip has been read back; if it cannot be, switch
  that output off. And test with the bus failing at the 1st, 2nd, ... nth transfer, well again before anyone looks: a
  chip that is dead for good hides this fault. (BenchPower, 2026-12-23)
- **The Pico SDK's UART console blocks the loop, and its USB names are cut at 20 characters.** A 230-character status held a 1 ms loop for 20 ms at
  115200 baud. Print to USB, and feed the UART from a buffer as its FIFO has room. For longer names define `USBD_DESC_STR_MAX`. (Pico SDK 2.1.1;
  Hertz to Heart, 2026-12-24, on the emulated board)
- **Emulating an RP2350 through a watchdog reset into BOOTSEL:** the ROM starts over for ever unless `PSM_WDSEL` keeps
  its value through that reset and `BOOTRAM.WRITE_ONCE0` is cleared by it. (Read from the ROM's code, 2026-12-23)
- **Several RP2350s on one BOOT line need a diode each, and RUN a pull-up of its own.** BOOT is the flash's chip select:
  joined, one chip reading its flash pulls the others' select. And a blank controller's pull-downs hold a RUN line
  at half level against the chip's weak pull-up. (BenchPower, found by a reviewing agent, 2026-12-23)
- **The Pico SDK does not wait for the STOP after an I2C address that nobody answers.** `i2c_write_timeout_us()` returns, and code that then takes the
  pins, or turns to the next chip, cuts the STOP off. A read returns before its STOP, too, when all is well (Hertz to Heart, 2026-12-24). Wait for the controller to be idle first (Pico SDK 2.1.1; BenchPower on the emulated board, 2026-12-23).
- **To free an I2C bus after a restart, clock only while SDA is held low, then send START and STOP.** The usual nine clocks, given
  blindly, finish a write that the restart cut in the middle: the chip takes the ones on the open line as data. Of 64 restarts spread over one write to
  BenchPower's expander, one lost every output that was on (emulated board, 2026-12-23).
- **After a multiplexer has switched, throw away what the ADC's queue already holds.** Waiting for the input to settle is not enough: a converter that
  runs freely still hands out the conversions it finished before the wait (BenchPower, 2026-12-23, simulated).
- **Give an SPI converter's wires the controller's weakest drive that still meets its timing.** At the RP2350's
  4 mA setting four wires to an ADS131M08 rang to 3.94 V and -1.2 V with the strongest pads (3.6 V and 10 mA allowed); at 2 mA all stay inside, with 24 ns to
  spare (BenchPower `sim/spice/digital.py`, 2026-12-23, computed with estimated pad resistances).
- **Test every way in that the documents name, on the board as it runs** (GPiBridge,
  2026-11-19). The docs said `picotool reboot -f -u` reaches the board; it had never been
  run. It needed the board's own USB IDs (`--vid 0x1209 --pid 0x0001`, picotool looks only
  for Raspberry Pi's), and its "reboot from flash" half never worked at all: the Pico SDK
  does it as a 100 ms `watchdog_reboot()`, and firmware that feeds the watchdog from its
  USB poll reloads those 100 ms for ever. A watchdog fed from a busy loop defeats every
  delayed reboot.
- **Open-drain on an RP2350** (GPiBridge Lite): assert by enabling the pin's output,
  release by making it an input, and set the pad's output override to LOW
  (`gpio_set_outover(pin, GPIO_OVERRIDE_LOW)`) so no software path can ever drive the
  line high. `gpio_init()` rewrites the pin's whole control register and clears the
  override: set it after. A host test that checks, after every pin change, that no
  output is on without the override makes the order a tested fact.

## FPGA tools and constraints

- **FPGA tool facts that cost hours** (CostasLink Response 15):
  - A Vivado block design's module reference needs a Verilog top, not SystemVerilog.
  - Never edit the sources while Vivado builds: the module reference's out-of-context run goes
    stale and the core comes out a black box, with no error.
  - Vivado 2024.1 segfaults (exit 139) in synthesis on a function called with a variable part-select
    of a parameter (`morse(CALLSIGN[8*ci +: 8])`): build the table in a generate loop with constant
    indices.
  - Yosys merges identical flip-flops even when marked `keep`; a copy of a register per block (a
    register bus near each block, a reset tree) survives only as its own `keep_hierarchy` module.
    Vivado honours either.
  - nextpnr's Fmax moves 10 % from seed to seed on a full ECP5: once the paths are pipelined, let the
    Makefile try seeds until one meets the clock rather than chase the last nanosecond.
  - Every constant compare (`x > 1`, `x <= 1`) may become a carry chain in Yosys; write it as a
    reduction (`|x[31:1]`). A block RAM's output on the ECP5 is 5.6 ns clock-to-out: register it.
- **The bench PC's `PATH` hides the system's tools behind a vendor's** (GPiBridge, 2026-11-15). Vitis 2022.1 puts its own CMake 3.3.2 (which no longer starts: `libidn.so.11`) and an
  `arm-none-eabi-gcc` 11 ahead of `/usr/bin`. A build script must name what it uses: put
  `/usr/bin` first in the environment it gives CMake, pass the toolchain's place
  (`-DPICO_TOOLCHAIN_PATH=/usr` for the Pico SDK), and build into `build-<hostname>/`, since a
  CMake cache remembers the folder it was made in. Tools installed for a bring-up go under
  `~/.local` with names that shadow nothing: `openocd-xpack` (an OpenOCD that knows the RP2350)
  beside the system's `openocd`, which another project's scripts call.
- **Vivado drops the tristates inside an IP Integrator module reference** (CostasLink rev A,
  2026-10-29).
  - **What happened:** the block design's cells were synthesized out of context, and every
    PYNQ build said "[Synth 8-5799] Converted tricell instance to logic" for the I2C SCL and
    SDA pins. That is a critical warning, and nobody read the log.
  - **The result:** the FPGA drove the open-drain lines instead of releasing them. I2C never
    worked on the board, and the build still reported success.
  - **The fix:** `set_property synth_checkpoint_mode None` on the `.bd` (global synthesis),
    or real IOBUF instances.
  - **Check it in the build:** fail the build unless each tristate port's leaf cells are an
    IOBUF or OBUFT (`get_pins -leaf` of the port's net; the plain net only reaches the
    hierarchical cell). Read every critical warning of every build, not only the timing.
  - **Give every bus master a timeout**, and a register showing its raw pin levels. A master
    that waits forever on SCL turns a wiring fault into a hang. With the levels readable, the
    fault took minutes to place.
- **FPGA tool facts** (`guide/firmware/` has the earlier ones) (ECP5-2ADC-2DAC bring-up plan, 2026-11-15):
  - `ecppll` fits only its first output exactly: asked for 50, 125 and 25 MHz it gave 52.08 or 150 MHz for the others.
    Write the dividers by hand from one VCO that divides to all of them, and read the frequencies nextpnr derives.
  - Yosys rejects `output reg a = 0, b = 0` in a module's port list (the second name is taken for an interface port):
    one declaration per initialised port.
  - A later `IOBUF` line for a port replaces the earlier one in nextpnr's LPF reader, so one design's pulls and drive
    strengths can be a short file appended to the generated one. Count the `PULLMODE` words in the `.config` to see
    that they arrived.
  - A block that meets 125 MHz built alone met 98 to 117 MHz inside the full design: ask for a third more than the
    clock when a block is built by itself, and never let an arithmetic compare feed a clock enable in the same cycle.
- **Read a generated constraint file against each pin's job.** A rule that pulls every bidirectional pin up is wrong
  for a USB device's D+ and D- (a host's 15 k pull-downs then sit against it) and for a hot-plug input. (ECP5-2ADC-2DAC bring-up plan, 2026-11-15)
- **Generate FPGA constraints for differential inputs from the pin plan.** Declare the P ball as LVDS, and give the N
  ball no port. One LPF declared an input's N side as a 3.3 V output that would have driven against a buffer's output. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Name the ECP5 multiplier yourself to get its input registers.** yosys leaves `MULT18X18D`'s own registers unused and puts
  them in the fabric, 1-2 ns of wire away. An explicit instance with `REG_INPUTA_CLK("CLK0")` and `REG_INPUTB_CLK("CLK0")` took a correlator from
  one placement in four at 117.5 MHz to four in four, at the same latency; keep a behavioural model under `ifndef SYNTHESIS` and
  compare the two engines' answers. (yosys and nextpnr of oss-cad-suite, a private radar receiver board, 2026-12-23)
- **A Verilog concatenation is unsigned, and makes the whole expression so.** `{i[7], i, 2'b0} - offset` extended a negative
  offset with zeros and moved the answer by up to 190 MHz. Write `$signed({...})`. A simulation with a nonzero, negative offset found it; one with
  zero offsets would not have. (a private radar receiver board, simulated, 2026-12-23)
- **Simulate a converter's DDR bus from its timing figure, not from "even bits on one edge".** The ADC gave a sample's even
  bits at the falling edge and its odd bits at the next rising edge; the FPGA's 1:4 input cell starts its word with a rising
  edge. The receiver compiled, met timing, and paired the bits of neighbouring samples. A page of test bench with a counter
  as the signal and plain models of the input cells showed 0 of 460 words right, and 460 after the fix. (a private radar receiver board, 2026-12-23)
- **Demand that every placement seed meets the clock, not one.** A build that accepted "1 of 4 placements" passed a small,
  correct change that had taken the design from 120 to about 103 MHz. Twelve seeds of the old and the new source showed that it was no bad luck.
  The slow path was in untouched logic: one shared gate served a detector at the ADC's pins and a counter at the DAC's, and its net crossed the
  chip twice. Two redundant clears in the counter had made the sharing possible; without them all 24 seeds met 117.5 MHz, at 125 to 144. (a private radar receiver board, 2026-12-23)
- **Prove the FPGA's pin plan with every primitive the board will ever ask of it, before the layout is routed.** A dummy design with one
  of each (both transceivers, their reference inputs, every clock input with its PLL or edge clock, every DDR input and output, every pull) placed at the
  planned balls takes minutes to place. It refused a plan that every table had allowed: one edge clock had to reach pins on both sides of an ECP5, which works only through
  an `ECLKBRIDGECS`. Plant two faults (a clock on a pin with no clock path, a pair on two balls that are no pair) and see both refused.
  (ECP5-white-rabbit, nextpnr, 97 of 97 pins, 2026-12-24)
- **A transceiver's P and N may be exchanged on the board where that saves a crossing, if the exchange is written once and read by all.** Three pairs crossed at an
  ECP5's transceiver balls; exchanged there, all lie on one layer with no via. The list lives in the pin plan, the gateware inverts exactly those lanes from it, and the schematic says it
  beside the pins. Inverting is a bit in the transceiver for receive and one `XOR` for transmit. (ECP5-white-rabbit, 2026-12-24, simulated)

## Bring-up gateware

- **Gateware written for a bring-up should need the least of its host.** `pmodbench` runs from the host board's
  oscillator, its serial channel and its Pmod pins: no PLL, no converter, no memory. It can be used as soon as the
  host passes power, JTAG and a first bitstream, whatever its later stages find. (AMOD and RF-MOD bring-up plan, 2026-11-15)
- **An ECP5 design can build clean, meet timing, load, and still be dead: count the global clocks.** (ECP5-2ADC-2DAC board A, 2026-11-16)
  - **What happened:** the bring-up design promoted nine clock nets to globals (nine DCCA). It loaded over JTAG and
    drove its pins, yet everything clocked by the TCXO was dead: no UART reply, no PLL lock. Every build with eight
    globals or fewer worked, whichever block was removed (nextpnr-0.11.1-83).
  - **The fix:** `(* noglobal *)` on clock inputs that only feed frequency counters, leaving five globals
    (ECP5-2ADC-2DAC REVB 16).
  - **How it was found, in order:**
    1. an echo bitstream (`assign uart_tx = uart_rx`) proves the USB-UART path both ways;
    2. a minimal UART and register-bus design proves the clock and the bus;
    3. then bisection: drop blocks from the full design until it answers.
  - **The rule:** keep the bring-up design's global count low, and keep an echo and a minimal design beside the full
    one. Simulation and co-simulation passed this design every time. Only "load it and read the ID on the board"
    shows this class of fault.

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

## Latched parts behind I2C expanders

- **An expander can't update a 10-bit word in one write,** so sequence it round the part's latch. (DroneChirp-ECP5, 2026-11-26)
  - **To enable:** write the output register with the latch held, then switch the pins from input to output, then
    release the latch in a write of its own. If the latch is released together with the first drive, it races the
    part's setup time (200 ps for an MC100EP196B).
  - **To change the word:** write both ports while the latch holds, then release it. Otherwise a mixed word passes
    for about 90 us: stepping 511 to 512 passed 767.
- **Leave the expander's pins as inputs at power-up (0xFF),** so nothing drives the part until firmware enables it. (DroneChirp-ECP5, 2026-11-26)
- **Write an expander's output values before making its pins outputs, and look up what the value register wakes as.** The ADS7128's wakes as 0, so the ordinary order (direction,
  then value) pulled an active-low "arm" line low and would have armed a transmitter. A pull-up does not protect against it. (wireless-white-rabbit, 2026-12-24, found by an outside review.)
- **"Off" must not hang on the bus that may have failed.** With its expander silent, an "off" command answered with an
  error, the output stayed at 12 V, and the firmware's own table said OFF. When the write fails, pull the hardware line that
  resets every expander, before the command answers. Ask a simulated board for it: make each chip on the bus go silent and
  give every "off" again. (BenchPower, 2026-12-23)
- **A limit kept in a chip's register has to be looked at again.** A current monitor that lost its registers read on
  and stopped nothing, and the two that guard the whole board could be missing at power-up without a word. Compare the
  configuration and the limit of each in turn, for ever, and switch nothing on while a shared guard does not answer. Do
  not read a latched alarm's register for it: that read clears the alarm. (BenchPower, 2026-12-23)
- **A read from a chip that the stop switches off can be torn: look at the stop again before believing what was read.** When the button came
  down in the middle of a converter's status byte, its enable went with the expander's reset, the rest of the byte read as ones, and one of
  those is the flag for "more than 22 V on the output": the firmware reported that beside the button. It happened at one press in 160 on the
  emulated board, and only when the sweep of the button's moment ran a second time with other steps; the fast simulator, whose bus reads are
  whole, cannot show it without a press planted inside the read. Sweep an asynchronous event at more than one step, on the model that has the
  pins. (BenchPower, second review, 2026-12-24; `test_a_press_while_a_converter_answers` and its planted fault)
- **After a restart with outputs on, switch off what cannot be read back whole; never fill the gap with a default.** The
  firmware takes over what a watchdog reset left on. Six ways to get that wrong, all in one image, all found by an outside
  reviewer with the board's own simulator (BenchPower, GPT-6.3 Astra, 2026-12-23):
  - a converter that did not answer was taken for off, and stayed at 20 V;
  - a monitor that had lost its 0.1 A limit was given the default 1 A;
  - a ceiling of 3.3 V became the range's 5.3 V, because only the DAC's range could be read back;
  - an interlock opened for a port that was off stayed open, and nothing looked at ports that were off;
  - "switch off when the PC is gone" waited for a PC to have been seen first, which was before the restart;
  - no error said that a restart had happened.
  Put a restart into the middle of the simulator's tests, each time with one chip silent or without its registers.
- **Before writing an expander, read back that it is as you left it.** Its registers were changed by a reset line that a
  finger can pull for less time than one round of the loop: the next one-bit change then writes the other fifteen from
  memory, and what the button switched off comes on again. After a reset that did not arrive, make the lines inputs first and
  only then write levels. (BenchPower, the same review, 2026-12-23)
- **A command that waits has to ask, before it switches on, whether everything was stopped meanwhile.** "Off for 60 s, then
  on again" went on after the red button and after the PC had gone: count the stops nobody asked for, and compare. (BenchPower,
  the same review, 2026-12-23)
- **A power budget counts the higher of where a supply is and where it is told to go.** Told 5 V at 0.1 V a second, a supply
  at 20 V and 3 A was allowed 5 A at once: 100 W of a 60 W converter. (BenchPower, the same review, 2026-12-23)
- **A sensor that is broken counts as over its limit.** An open thermistor gave NaN, and `NaN > 95` is false. Test it with the
  sensor broken off and shorted. (BenchPower, the same review, 2026-12-23) Test it **while hot** as well: a fallback of "no thermometer: half current"
  gave half the current back to a board that had just shut down for heat. Keep the last limit until a cool reading, and believe the first
  reading after a restart whole, not through a filter that begins at 25 C. (EGGdy Currents, outside review, 2026-12-24)
- **A touch pad that never rises is shorted, not touched.** The timeout of the timing loop went on as a very long time, so a pad bridged to ground
  started a motor. Drop readings at the timeout. (EGGdy Currents, outside review, 2026-12-24)
- **A timed output ends by the clock of the core that makes it.** "On for 1 s" was counted in frames of the other core, which a blocking
  UART reply of 26 ms slowed: it could last 6 s. (EGGdy Currents, outside review, 2026-12-24)
- **A sensor can answer and have stopped measuring.** A Hall sensor that acknowledged with an old reading would have held a motor's coils at
  full current for ten minutes. Read the chip's conversion counter with the data (TMAG5273: the top bits of CONV_STATUS, the next byte), and
  add a check that needs no sensor: pushing for 10 s with nothing turning means rest. (EGGdy Currents, 2026-12-24, simulated)
- **State a limit on light in each LED's own range.** A slew limit of "0 to full in 300 ms" on the driver's scale let colours capped at half of it
  reach their own full in 170 ms; and a loop that catches up on late frames plays a fade at double speed. (EGGdy Currents, 2026-12-24)
- **Blame no part while a shared stop or reset line is low, or was a moment ago.** The line rises by an RC, and each chip calls it high at another
  voltage: chip A is awake and answers while chip B is still in reset. Count from the first moment at which the slowest must see it (BenchPower, 2026-12-23, simulated).
- **Make a stop latch, and let it be cleared only with the number of the stop that was seen.** Otherwise a script that clears errors before each step
  clears the stop that somebody pressed a second ago (BenchPower `:STOP:CLEar n`, 2026-12-23).
- **An over-temperature limit has to let the permitted load through.** A thermistor limit of 65 C was a guess; a heat model put the
  sensor at 82 C with every output inside its rating, so the unit would have shut down in normal use (BenchPower, 2026-12-23, computed).
- **Check the CRC and the status word that a converter sends anyway.** An ADC whose data line hangs on a pull-up reads -1
  count in every channel, a good 0.0000 V on a live input. (ADS131M08; BenchPower, the same review, 2026-12-23)
- **Test the write order in a host model** of the expander and the part, and check that breaking the order fails the
  test. (DroneChirp-ECP5, 2026-11-26)
- **An FT2232H's ACBUS0 and BCBUS0 are TXDEN while that channel is a serial port**, not free pins: a line that must
  rest where the board puts it goes elsewhere (data sheet, table 3.5). (ECP5-white-rabbit, 2026-12-24)
