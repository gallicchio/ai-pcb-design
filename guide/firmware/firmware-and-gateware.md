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
- **A table that a reset must make harmless needs a "written" bit for each entry.** Memory in an FPGA keeps its contents through a reset, so the
  transmit levels of the last program would have been used after it. With the bits, an entry not written since the reset counts as the largest
  attenuation. The bench resets eleven times, loads half the table after each and compares every level. (a private radio project, 2026-12-30;
  simulated)
- **Let no reset cut a serial transfer in the middle.** An AD936x whose chip select rises too early takes the transfer as suspended, and reads the
  next command as its rest (UG-570, page 113). The writer finishes its transfer through a reset; the bench resets at random moments and wants whole
  transfers. (a private radio project, 2026-12-30; simulated)
- **When a request waits for a shared port, let the newest one win.** A level that had waited past its slot was first written late and then followed
  by the right one, which cost the time of both. Found by a bench that takes the port away at random. (Verilator 5.053; a private radio project,
  2026-12-30; simulated)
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
  Ask also who gives the clock to the logic that holds the port of the chip that gives the clock. Logic that takes over a chip's serial port lets the
  port through while its own clock stands still, or nobody can set that chip up. It was found by writing the start-up steps for the bench; the test
  bench had begun with a clock. (Verilator 5.053; a private radio project, 2026-12-30; simulated)
- **Try a board's controller in a real FPGA before that board exists: a second bench design makes the missing clock itself and takes it away when the PC says so.** Any FPGA board with a clock
  output and a clock input does, joined by one cable. A PLL makes the clock, an output register gates it in whole pulses, and the PC stops it by holding the serial line low for more than 10 ms. One
  script asks the same questions of the simulation and of the board. DroneSAR's passed in under two minutes on ECP5-2ADC-2DAC: a lost clock noticed 20 times out of 20. It cannot show two clocks that
  drift, since both come from one oscillator. (DroneSAR, 2026-12-25; measured)
  - **Time a break on a serial line by the baud rate, not by the PC's clock.** 2 ms asked of pyserial's `break_condition` lasted 8.6 ms by the PC's clock. A zero byte holds the line low for nine bits: 7.5 ms at 1200 baud,
    15 ms at 600. So a break just short of the limit can be tried as well as one just over it.
- **Search the finished program for the paths of the computer that built it.** One `assert` is enough to put a source file's full path, user name and all, into the
  image. The build's check runs `strings program.bin | grep -F "$HOME"` and fails on a hit. (a private radio project, 2026-12-30)
- **Let somebody write a program against the register map before calling the map finished.** The first such program wrote nothing wrong and would
  still have been silent: the map did not say that all channels are forbidden after loading, nor that one register of six counts only at the commit.
  The cure is the start-up order as code, played into the simulated core, and run again with one step left out at a time. (a private radio project,
  2026-12-30; simulated)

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
- **Mark the end of a frame on USB or a serial line with a byte that can never occur inside it.** COBS coding keeps the zero free for that: a reader
  that starts in the middle is right again at the next frame. 220,000 checks with damaged frames and garbage, none misread. (a private radio project,
  2026-12-30, on the PC)
- **Take a standard's published examples apart by a script, not by hand.** 32 values and 15 broken messages came out of the text of RFC 9529, with
  their printed lengths as the check, and there were no typing errors to hunt. (a private radio project, 2026-12-30)
- **Let the small controller inside speak the protocol of the big one outside.** A device that must work with and without a computer needs no second
  main program: a few hundred lines on the second processor core send the same commands into the same buffer. What was tested over the cable holds
  without it, and a computer that is plugged in later finds nothing unusual. (a private radio project, 2026-12-30; simulated)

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
- **Measure a battery at the same moment of the cycle each time, when the load is smallest.** A transmitter pulls the voltage down for milliseconds; a
  reading while the radio only listens says more than an average over everything. (a private radio project, 2026-12-30; not measured)
