# Links, clocks and boards that run

## Links, clocks and boards that run

What gateware and its programs showed on real boards and in links between two of them.

- **Close a tracking loop on the board, never over a network.** One lost packet silences ssh for 200 ms, the shortest time after which Linux sends it again. RabbitEars' PC steered its receivers that way:
  two free crystal oscillators ran apart by 11 ns rms in 200 ms, a third of the code's chip, and a night lost 18 links, each after a pause of 226 to 261 ms. To find such a
  cause, log how long each loop was left alone and hold the losses against it; then make the pause on purpose and count. The loop now runs in the small program on the
  board, every 4 ms, and the simulator has a case in which the PC says nothing for 0.3 s. (RabbitEars, measured and mended 2026-12-26)
- **A measurement of a transceiver's state can move that state.** Switching a GTH or GTP receiver to its own loopback and back lets the clock recovery stop at another place within a
  bit: the flight time over a cable moved by up to 4 ps from start to start. Ask once after each reset and remember the answer. (RabbitEars, measured 2026-12-26)
- **Test a receiver over a cable at the weakest swing that the real source may give, not only at the sender's default.** Two Zynq-7000 boards passed every link test for four days at 743 mV peak to peak; turned down to 377, which the module they wait for may give,
  one lane did not join once in 12 tries. The sender's swing is a register, so a plain cable can stand in for a weak source. (RabbitEars, 2026-12-29)
  - **Count ones.** Play ten ones and ten zeros and count what arrives at each swing: a threshold off the middle shows as 70 to 95 % ones long before anything else explains it. The transceiver's own loopback shows nothing of it.
  - **A 7-series GTP sets its threshold during the receiver's reset, and what arrives meanwhile puts it off,** by up to some 200 mV, anew each time. Reset it while it listens to its own sender in the near-end PMA loopback (ten ones, ten zeros, the equaliser
    not held): 32 of 32 were then good down to 377 mV, against 6 of 32 listening to a cable. Four lanes of two boards; the GTH of an UltraScale+ did not do it.
- **A script that claims shared equipment must stop when the claim is refused.** A loop printed the refusal and went on; the program behind it read a register of a board on which another session was measuring. Claim everything first, look at the result, give back what was taken
  if one is refused. (RabbitEars, 2026-12-29; nothing was harmed)
- **"It runs" is no proof that the last command was taken.** A tool loaded a new date into a running code generator, read the status bit "running", and said
  done; the bit was the old load's. Ask for the state that only success gives (running and nothing waiting), and let "off" clear the state. The test's stand-in had
  ignored the earlier load, so it could not show it. (ECP5-white-rabbit `wrfull.py irig out`, 2026-12-24)
- **"Ask for a restart" is not "restart": a watchdog restart is a countdown, and whoever asks again or goes on feeding begins it anew.** A program was
  to restart ten seconds after its computer had gone. The Pico SDK's `watchdog_reboot(0, 0, 10)` loads 10 ms and lets them run out, but the loop came
  by every millisecond and asked again, and the other core's feeding loaded the same 10 ms. The maker's own `watchdog.c`, run on a PC with a played
  counter, showed no restart in 50 s. Ask once, set a flag, and let nobody feed after that: 11 ms in the same model. (a private radio project,
  2026-12-31; shown in an independent review)
  One function now asks, once, and ends the feeding, and a script lets no second place call the library's. With the old way put back the test fails in
  3 of 3 runs. (RP2350, Pico SDK 2.1.1; a private radio project, 2026-12-31; simulated, by a third reader)
- **A watchdog that one core feeds says nothing about the other: feed it only while every part that matters has given a sign of life.** On a chip with
  two cores the one that ran the radio fed the watchdog. The other stored counters, looked at the erase button and read the thermometer beside an
  amplifier. If that one stopped, the first would have gone on sending by its last figure, for ever. Now each core counts its turns, and the watchdog
  is fed only when both counts have moved. Test that it does not bite a core that is only slow, too. (a private radio project, 2026-12-31; found by
  reading, cured and simulated)
- **"Nothing there" needs the counter that would have moved.** A decoder that never locked was reported as "no pulses at all" with a 1 pps on the jack. Read the input's own
  edge count before and after, and say the number and what it looks like. (the same)
- **Silence is not a sign of health: show when each unit was last heard, beside the list of those that complained.** The radio with the worst fault,
  no antenna on its most sensitive receiver, is the one whose report cannot get out. (a private radio project, 2026-12-30; simulated)
  - **A unit that learns looks better at first than it is.** A radio without an antenna had closed a few pieces of its band after ten seconds and
    nearly all of them after minutes. A verdict from such a count needs the time since the start beside it. (a private radio project, 2026-12-30;
    simulated)
- **Sweep an asynchronous command over every cycle around the event that it may meet.** A load that crossed clocks in the very cycle in which an earlier one was carried out
  put the new time on the old one's second: one cycle in 125 million, found by reading, then shown by a loop of 24 runs that fails on the old code. Take new values in only
  where no event is in hand. (ECP5-white-rabbit `gateware/g6/test_irig.py`, simulated, 2026-12-24)
- **"Stop at once" lets the packet that is armed go out whole.** A stop command fell between arming a transmitter and its start in 122 of 480 moments
  tried, 0.125 ms apart: the amplifier on and no signal. Whatever is armed goes out, and nothing new begins. Some 150 random moments had missed it,
  and [every moment in small steps](time-load-and-chance.md#tests-in-simulated-time) showed it in seconds. (a private radio project, 2026-12-31;
  simulated)
  **Find out what a cut in the middle costs before you make one.** Taking an amplifier's permission away during a packet harmed nothing on the board.
  The radio took it for a bad antenna and sent more weakly for a minute. When the reason can wait, the cut waits for the end of the packet now. (a
  private radio project, 2026-12-31; simulated)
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
- **A protection that forbids a service to change something may forbid it to ask, too.** systemd's `ProtectClock=` also stops the harmless question to
  the kernel how good its clock is, because both go through one call: `systemd-analyze syscall-filter @clock` lists `adjtimex`. Look the call up in
  that list before you harden a service that reports on time. (a private radio project, 2026-12-30; read, not tried as a service)
- **A pin that must go to its safe level needs a way there that uses no clock that can stop.** The disable pin of a radio module rose in good order after a watchdog, an
  unplugged module or the PC's switch, every step on the lane's own clock; with that clock stopped in a slot the module would have sent for ever. A second
  path on another oscillator's clock now raises it when the first clock stands still for 1 us or has not obeyed for 16 us. Test it by stopping the clock. (the same, 2026-12-24)
  Met again with an amplifier's enable: with the radio's clock stopped in the middle of a burst, a guard on another clock lowered the pin after 10 us;
  without the guard it never fell. A permission from another board gates the output pins directly for the same reason, and the sequencer hears of it
  afterwards through its synchronizer, which keeps the order when the permission comes back. (SBY 0.70, a gate planted behind the synchronizer was
  noticed; a private radio project, 2026-12-30; proved and simulated)
- **A watchdog in the FPGA reaches only the FPGA's own pins: list what hangs behind a serial expander, and who switches that off.** An amplifier's supply and 12 V on two antenna jacks sat on
  I2C expanders. With the PC's program dead, the modulator went off in 500 ms and those stayed on for ever. Now the program beside the board switches them off when its input ends, at a
  signal, or after 15 s of silence, a parent process does it if that program is killed, and both read the pins back. What is still not covered, a carrier that stands still, is written in
  the guide for the bench. (CostasLink-FMC rev C, GPT-6.3 Astra's review, 2026-12-31; simulated)
- **An expander's output registers wake as ones: write them, read them back, and only then make the pins outputs.** With the first write lost on the bus and the second taken, a whole
  bank of loads would have switched on. (TCA6408A, TCA9555; the same review)
- **A server that commands a transmitter needs a dead man's rule, at the module and not at the controller:** if the one who asked is silent for 2 s,
  sending stops. (a private radio project, 2026-12-30)
  When the link is gone, ask what the other end does now, not what it was told last: it goes on for as long as its own watch allows, and until then nobody
  may count it as silent. (a private radio project, 2026-12-30; simulated)
- **Loading the FPGA is not a power cycle: its registers go back and the chips around it keep theirs.** A tool looked at an I2C expander to see whether a board was
  "just switched on"; after a new bitstream through JTAG the expander was still set, so the delay lines stayed at zero with nothing said. Leave a mark in a register that a
  loaded bitstream clears (LiteX has `ctrl_scratch`), and look at both. (the same, 2026-12-24)
- **A chip on the board can lose its settings while the processor lives: count its failures in a row, take the lines to safe, and start it again from
  its reset pin.** A dip of the supply is enough. A radio chip that reset itself, or hung with its busy line high, was never started again in five
  simulated runs of five, and the radio was deaf until somebody switched it off. The amplifier's line stood on without a signal for up to 22 ms, where
  every planned scenario had shown less than 1. The jobs without an answer had been counted all the time; **a counter that nobody reads is no error
  handling.** (a private radio project, 2026-12-31; shown in an independent review)
  **A count of missing answers is blind where silence is normal.** A radio that searches for its network hears nothing for minutes. When its chip lost
  the settings in that time without a word, nobody noticed: in 8 of 8 runs it was never a member again, where a good one joins after 30 to 97 s. Ask
  such a part for its state now and then; at the end of each search, in a trial, that found it after 9.3 s. (a private radio project, 2026-12-31;
  simulated by a third reader)
  The program asks so at the end of each search now. (a private radio project, 2026-12-31; simulated)
- **Ask a chip for its state before the command that changes it, and run a new watch against healthy chips.** A cure asked "is it still receiving?"
  just after the interrupt flags had been read and cleared. The chip was busy with that command, and healthy chips were restarted 22 to 25 times in a
  run of 15 minutes. Asked one line earlier: none. The cure had come with a review whose own test passed. What found it was a new limit in every
  scenario: nothing may be restarted when no fault was put in. (a private radio project, 2026-12-31; simulated, the chip's stand-in made from the data
  sheet)
- **Count what a program drops by its kind.** "Not carried: 312" added up two kinds of message, and tells nobody that every one of the more important
  kind is missing. (a private radio project, 2026-12-31; found while writing the page)
- **Before a program obeys a report, it compares the report with what it can count itself.** Units reported which of many like things were bad, by one
  measurement, and a program took those out of use. Beside a very bad one the measurement is poor at its good neighbours too, so the reports named
  them. The program's own counts had told all along which ones worked. In the hardest case that was tried, obeying every report left 8 % of the
  messages, and obeying none left 50. A dozen lines now compare each report with the counts of the last two minutes, and one that they speak against
  is not followed. Ask for a minimum of evidence first (there, ten cases and two standard deviations). (a private radio project, 2026-12-31;
  simulated)
  **Compare like with like.** That comparison put all time slots into one heap and set them against the slots that a report left in use. Some slots
  stood empty, all of them of the wider kind, and a long report takes far more of the wide ones out. So what it left in use looked good, whatever the
  report said: in 21 of 240 simulated runs a wrong report was followed. Now each kind of packet is compared with its own kind, and each half minute
  with itself. The wrong report was refused in the same 240 runs and in 200 new ones. A report that makes no clear difference is still followed. (a
  private radio project, 2027-01-01; simulated)
- **A flag that an interrupt or another core sets needs a named owner who clears it: try each such event twice in a row.** The flag "erase button
  pressed" was set and never cleared. After an erase every new key was erased again in the next turn, together with the reply, until the power had
  been off; the erase by command had no such fault, and it was the one that was tested. (a private radio project, 2026-12-31; shown in an independent
  review)
- **Check that the console's text comes out where the plug is.** A Compute Module 5 sends its console to a debug port by default. Without one line in
  its start-up file the plug on the carrier board stays silent, and the first step of the bring-up fails on a good board. (a private radio project,
  2026-12-31; read)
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
  An output line, too, is read back at the pin, and the status goes by the line and not by what was written: one that does not follow is a fault that
  nobody else will report. (a private radio project, 2026-12-30; simulated)
  Nor is an acknowledged write a stored value. Every byte on a two-wire bus is acknowledged by the chip's interface, also when what lies behind it
  does not work; and a radio that obeyed at once wrote its clock chip only as the next second began, so a tool that ended right after its command
  would have let somebody pull the cable first. A program that says "the clock is set" reads it back some time later, which also shows whether the
  clock runs, and is tested with the power cut right after its last word. (a private radio project, 2026-12-30; read in the source, then simulated)
  **"Holds a value" and "holds the value just given" are two questions.** A clock chip that had kept an old time answered the first with yes. Read
  back and compare with what was written. (a private radio project, 2026-12-30; a planted fault that no test had noticed)
- **A time stamp keeps its last value for ever: count its edges before you believe it.** A dead monitor passed a whole bring-up, because a stamp that never changes looks like an output that never moves, and its "calibration" was kept. Ask whether
  the count has grown since the last look. If the count, the second and the tick are separate registers, read the count before and after, or two edges make one time that never was. (ECP5-white-rabbit `software/wrnode.py`, 2026-12-31, found in review; simulated)
- **End a pulse by its own length, not by the clock's reading.** "Fall when the second's count is N" leaves the output high for a whole second more, whenever a correction makes that one second a step short and N is skipped. Count from
  the rise. The test plants a short second and measures the width, not only the error counter. (the same, `gateware/g5/test_parts.py`, 2026-12-31)
- **A flip-flop that samples every other tick must find both edges of a waveform on the same kind of tick.** 10 MHz made of 25 and 25 ticks of 2 ns, retimed outside at 250 MHz, has one edge in the middle of the data and one on its
  boundary, whatever the delay; the search for the best delay looked at the rising edge only. 24 and 26 ticks cure it, for a second harmonic of -39 dBc. (the same, 2026-12-31, found in review; computed)
- **Test a block as it is joined to the others, not alone.** A block made two short pulses that wake a clock buffer, and its test passed. In the design they were ORed with a pulse that is high for the first 10 ms, so neither edge
  reached the pin. (the same, 2026-12-31, found in review)
- **An MMCM or PLL whose input clock comes through a cable needs a reset after every outage, from logic on a clock that never stops.** AMD's sheet asks for it: after LOCKED has fallen, the MMCM must be reset (UG974,
  MMCME4_BASE). RST was tied low in a design whose reference comes in at a jack. No simulation said so, because there the clock simply came back. Ten lines do it: while there is no lock, a short reset every 1.3 ms, longer than
  the 0.1 ms that a lock may take. Its bench has an MMCM that stays dead without the reset. (CostasLink-FMC rev C, 2026-12-31; simulated, and built with its timing met)
- **A helper program that holds a board's outputs on needs five things: an end that switches off on every path, a lock against a second copy, signals that interrupt a read, answers that cannot block for ever, and no
  Ctrl-C of its own when its parent handles that.** A fresh reader found the last four missing in a helper that had the first. With its reader stopped and the output pipe full, it never looked at its silence timer again, and the
  amplifier stayed on. Run the real `main()` in a test, with files in place of the board's memory and bus; the simulator had only its commands compiled in. (CostasLink-FMC rev C, 2026-12-31; 12 tests in 3 s)

## Lines that two boards or two programs share

- **Ask of every "done" which wire tells it, and in every simulated run compare what was reported sent with what left the antenna.** A radio chip
  reports "done" when it has finished, whatever the amplifier, the switch, the permission and the cable behind it did. The gates of one carrier board
  could refuse or cut a burst and told no radio: with the permission taken away every counter would have gone on as if all were well. An outside
  reviewer found it in the netlist and the source. The cure reads the amplifier board's fault line before a packet counts as sent; one line in the
  simulator, packets counted against packets radiated, proves it. Without the cure 4 of 4 packets were counted that had never left whole. (a private
  radio project, 2026-12-30; read and simulated)
- **Simulate together all the units that share a line or a time slot: each one alone passes.**
  - A transmit-enable that rose early, up to 236 ms before its packet, was harmless with one radio. With three receivers behind one "somebody sends"
    line it closed the neighbours' receivers, and the weakest link fell from 93 to 62 % of its packets. The first run with three showed it. The enable
    now rises 220 us before the first bit, and every scenario fails above 1 ms.
  - Two radios, programmed by two agents, both meant to send in the same two slots. Both simulations were green and neither had the other
    radio in it. Tracing one time in the existing simulator, the rise of the enable, took minutes and turned an argument into a number: 5443 of 6621
    packets (82 %) came after the other radio had claimed the slot.
  - **Simulate the other board's answer as well.** A core raised its transmit-enable at the slot's start and looked at the shared "busy" line 100 us
    later. The hub's board answers every granted enable by pulling that line low, so the radio would have waited for itself for ever. Both sides
    agreed with the interface's text and the core's bench was green. Reading the other board's netlist line by line found it; one line of the bench
    now plays that board.
  - **One pin with two meanings needs both benches.** The same pin is "busy" on one kind of unit and "yours" on another. The core pulled it low in
    both, and the second unit's bench had modelled the first one's wire.
  (a private radio project, 2026-12-30; simulated)
- **Look, then act, must be one step.** A program read the shared "somebody sends" line while it prepared a packet, up to a millisecond before it
  raised its own enable, and did not look again. Search for every read of a shared line, and work out how old the reading is when it is used. In a
  scenario made to clash, a second look directly before the enable let 650 packets give way; without it two transmitters were on at once 650 times. (a
  private radio project, 2026-12-30; found in review, simulated)
  A lock-out is such a look: a transmitter that plans one slot ahead (5 ms) and asks "locked out?" only while it plans sends one more burst after the
  fault. Ask again at the moment of action. Random fault times, compared with a model to the clock, found it. (Verilator 5.053; a private radio
  project, 2026-12-30; simulated)
- **When two owners take turns on a set of lines, make one line say who has them, and let the other owner drive only while it says so.** A command
  alone can be lost. The owner that lends makes its own pins inputs first, before anything else is computed. A planted fault, an owner that keeps
  driving, was found 2152 times in one simulated minute; on a bench nobody would have found it until something got warm. (a private radio project,
  2026-12-30; simulated)
- **Read a fault line before enabling as well as after: low before means "not ready", low after means "fault", and only the second is counted.** An
  unpowered neighbour and a broken one pull it low alike. One amplifier board did so for 6 ms after power-on, for 5 ms after a cleared fault, and as
  long as it had no supply. (a private radio project, 2026-12-30; simulated)
  A counter of faults otherwise counts one fault twice, because the next slot starts within those 5 ms: "not ready" needs an event of its own. The
  bench holds the line low for random times, the longest a quarter longer than a slot. (a private radio project, 2026-12-30; simulated)
- **A start-up time has a least, a usual and a most: whoever waits needs the most, or better the line itself; whoever checks "nothing happens before"
  needs the least.** An amplifier board was "ready 6 ms after power-on", computed for a supply that is there at once. The electronic fuse that feeds
  it takes 78 to 132 ms to raise its output, over all limits of its sheet (TPS1663), and the board is ready 70 to 121 ms after that begins. The first
  correction said "73 ms", which was near the least again. Give a file of times one zero, too: in one, some figures counted from the plug and others
  from the start of the simulation. (a private radio project, 2026-12-31; computed, found by a third reader)
  **Write "wait for the line", not the time that another board needs.** Three files gave a neighbour's 6 and 5 ms in words; a cure there made them 121
  and 1.5. The logic had never counted them, and it stayed right. Such a time stands on its own board's page, and whoever must name it elsewhere names
  that page beside it. (a private radio project, 2026-12-31)
- **A shared open-drain line cannot be read while you pull it, nor for some microseconds after,** because it rises through a resistor. Give the reader
  a dead time (4 us there), and the two units a rule for who goes first. (a private radio project, 2026-12-30; simulated)
- **For each network port, write which computers can reach it as delivered, and which setting opens it.** Pages said what a program's ports carry, and
  called it "simulated". In every simulation both ends had run on one computer. As delivered the ports answer only there, and for one of them no
  setting changes that. It came out when the owner asked what a person plugs in. The page has a table now: port, what it carries, who can reach it as
  delivered, the setting that opens it. A test holds the table against the program's settings. And beside "simulated" stands where the two ends ran.
  (a private radio project, 2027-01-01; read in the source and tried on one PC, never over a cable)
