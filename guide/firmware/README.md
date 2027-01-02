# Firmware and gateware

Read when the board carries a microcontroller or an FPGA: before the pin map is fixed, and before the order.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Firmware is part of the design](firmware-and-gateware.md#firmware-before-ordering)
- [Vivado drops the tristates inside an IP Integrator module reference](fpga-tools.md#fpga-tools-and-constraints)
- [An ECP5 design can build clean, meet timing, load, and still be dead: count the global clocks](fpga-tools.md#bring-up-gateware)
- [A safety check that runs only between transfers is not one](firmware-and-gateware.md#board-identity-sense-pins-and-supply-watches)
- [Generate FPGA constraints for differential inputs from the pin plan](fpga-tools.md#fpga-tools-and-constraints)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Run-time code gets the board's numbers from a generated module: [build-system/generators-and-build.md](../build-system/generators-and-build.md#one-source-of-truth-per-fact)
- Bring the board up on a PC before it has power: [bringup/design-for-bringup.md](../bringup/design-for-bringup.md#the-simulated-bench)
- Never loosen a firmware test's bound to make it pass: [verification/gates.md](../verification/gates.md#gates-added-on-dronechirp)
- Every line that turns power on needs a resistor that holds it off with its driver blank: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- An ADC ID divider referenced to the ADC's own supply is ratiometric: [analog/accurate-analog.md](../analog/accurate-analog.md#comparators-level-shifting-and-dividers)
- Never route flight-critical wiring through a payload board: [planning/before-the-schematic.md](../planning/before-the-schematic.md#payload-safety-and-radio-silence)
- For every line between two boards, write what each code means in every state, and check all states: [agent-ops/several-agents.md](../agent-ops/several-agents.md#several-agents-at-once)
- An input without a resistor of its own rests where the processor's reset pull puts it, not where the program's pull-up would: [schematic/checks-and-resting-levels.md](../schematic/checks-and-resting-levels.md#resting-levels-of-control-lines)
- Take each cure out once, and watch its test turn red: [verification/planted-faults.md](../verification/planted-faults.md#faults-planted-on-purpose)
- Ask of every protection what it reads when its own supply is gone; let the program refuse readings that cannot be: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- To keep a spot that no sensor touches below its limit, use its difference from the nearest sensor, in kelvin for each watt: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#thermal-models)
- Compute a protection in the very fault that it is there for, not in normal use: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- A limit that protects a part is computed for the worst part that is still good, and the figure says which part it is for: [power/fuses-and-limits.md](../power/fuses-and-limits.md#limits-beside-limits)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [firmware-and-gateware.md](firmware-and-gateware.md) | Firmware and gateware | 31 | 16 KB (~4k tokens) | 2026-12-30 |
| [fpga-tools.md](fpga-tools.md) | FPGA tools and bring-up gateware | 49 | 34 KB (~9k tokens) | 2026-12-30 |
| [host-tests.md](host-tests.md) | Testing firmware and gateware on a PC | 55 | 39 KB (~10k tokens) | 2026-12-31 |
| [latched-parts.md](latched-parts.md) | Latched parts behind I2C expanders | 26 | 11 KB (~3k tokens) | 2026-12-31 |
| [links-and-running-boards.md](links-and-running-boards.md) | Links, clocks and boards that run | 44 | 28 KB (~7k tokens) | 2027-01-01 |
| [radio-chips-and-protocols.md](radio-chips-and-protocols.md) | Radio chips and radio protocols | 30 | 16 KB (~4k tokens) | 2026-12-31 |
| [rp2350.md](rp2350.md) | The RP2350 and the Pico SDK | 27 | 15 KB (~4k tokens) | 2026-12-31 |
| [stored-state-and-limits.md](stored-state-and-limits.md) | Stored state, power cuts, locks and limits in a program | 62 | 45 KB (~11k tokens) | 2026-12-31 |
| [time-load-and-chance.md](time-load-and-chance.md) | Time, load and chance in tests | 26 | 19 KB (~5k tokens) | 2027-01-01 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Firmware and gateware](firmware-and-gateware.md)

**[Firmware before ordering](firmware-and-gateware.md#firmware-before-ordering)** (13 rules, newest 2026-12-30)

- A program that somebody else wrote, for another board or another chip, is run at this board's pins before the order: "unchanged, and its pins agree" is not a test
- A check that the data sheet leaves in doubt must not stop the rest of a self-test
- Firmware is part of the design
- A reset must clear every valid bit of a pipeline, and a test must try it at every clock
- A reset does not recall what was commanded just before it
- A table that a reset must make harmless needs a "written" bit for each entry
- Let no reset cut a serial transfer in the middle
- When a request waits for a shared port, let the newest one win
- Write the experiment's gateware before ordering too, and read its reset state against the board
- Logic clocked by the board it controls needs a second clock that watches the first
- Try a board's controller in a real FPGA before that board exists: a second bench design makes the missing clock itself and takes it away when the PC says so
- Search the finished program for the paths of the computer that built it
- Let somebody write a program against the register map before calling the map finished

**[Protocols and host tools](firmware-and-gateware.md#protocols-and-host-tools)** (11 rules, newest 2026-12-30)

- A bus adapter's write must wait as long as a busy instrument does
- A host tool must set every option of a shared adapter it relies on
- A protocol copied from another product copies its dead ends
- A driver empties the unit's error queue before it sends, not only after
- Press Ctrl-C at a thousand moments of a driver's query, and look at the hardware after the `finally` block
- A driver kept in another repository goes stale the day the command reference changes, and its tests do not show it
- Where the firmware keeps its own files in the store the user writes to, the user's commands refuse those names, and a test tries them
- Name an I2C multiplexer by its bus as well as its address, and refuse when two fit
- Mark the end of a frame on USB or a serial line with a byte that can never occur inside it
- Take a standard's published examples apart by a script, not by hand
- Let the small controller inside speak the protocol of the big one outside

**[Board identity, sense pins and supply watches](firmware-and-gateware.md#board-identity-sense-pins-and-supply-watches)** (7 rules, newest 2026-12-30)

- Tell an open pin from a divider with the pad's pulls
- A board that can see a switched supply checks it before driving the chips it feeds
- Let firmware act on sense pins only for IDs it knows,
- A safety check that runs only between transfers is not one
- A rail-good gate must use readings taken after the rail came back
- A rail's alarm limit is the supply's lowest legal voltage less all that stands before the point of measurement
- Measure a battery at the same moment of the cycle each time, when the load is smallest

### [FPGA tools and bring-up gateware](fpga-tools.md)

**[FPGA tools and constraints](fpga-tools.md#fpga-tools-and-constraints)** (30 rules, newest 2026-12-30)

- Before planning a build on a large AMD part, check that a licence is issued for the computer that will run it
- A 7-series GTP that samples something other than ordinary data needs `RXLPMOSINTNTRLEN` high
- Read the gateware with every tool that will build it, each time it changes
- The 7-series transceiver wizard gives each lane its own word-clock buffer even when all lanes share one reference
- In Vivado's simulator, do not index single bits out of a very wide vector inside a loop
- Vivado builds a processor with an empty memory when it cannot open the `$readmemh` file, and only a critical warning says so
- Read Vivado's utilisation report after each change to a memory: it may take the block RAM's output register into a multiplier and build the memory from LUTs
- Simulating a 7-series transceiver from LiteX in xsim: four traps
- FPGA tool facts that cost hours
- The bench PC's `PATH` hides the system's tools behind a vendor's
- Vivado drops the tristates inside an IP Integrator module reference
- FPGA tool facts (`guide/firmware/` has the earlier ones) (ECP5-2ADC-2DAC bring-up plan, 2026-11-15): - `ecppll` fits only its first output exactly
- Read a generated constraint file against each pin's job
- Compare the FPGA's constraint file with the other board's harness table by a script, not by eye
- Generate FPGA constraints for differential inputs from the pin plan
- Give an input-only bit of an `inout` port its own `BB` cell with T = 1
- Check that no pad is in use on a ball that is not the design's
- Before trusting a test bench moved from Icarus to Verilator, plant a fault that only the bench's own models can notice
- Name the ECP5 multiplier yourself to get its input registers
- A Verilog concatenation is unsigned, and makes the whole expression so
- Simulate a converter's DDR bus from its timing figure, not from "even bits on one edge"
- Demand that every placement seed meets the clock, not one
- Give the placement and routing step a time limit, and let its message say "try another seed"
- Place and route a new block alone, on the real part, before it goes into the big build
- A register that steers hundreds of places wants copies of its own
- An estimate of logic by counting operators needs each block's deadline beside its row
- Prove the FPGA's pin plan with every primitive the board will ever ask of it, before the layout is routed
- A transceiver's P and N may be exchanged on the board where that saves a crossing, if the exchange is written once and read by all
- Make the build fail on nextpnr's hold warnings: it calls a clock "met" while its hold times are broken
- Compare the configuration clock with the flash's limit for the command the FPGA uses, not with its headline speed

**[Bring-up gateware](fpga-tools.md#bring-up-gateware)** (19 rules, newest 2026-12-30)

- LiteX's serial boot fails without a word if a frame is longer than the UART's receive FIFO
- The OSS CAD Suite brings its own `lsusb`, which knows no `-d`
- Gateware written for a bring-up should need the least of its host
- Run a new board's gateware on an older board with the same FPGA and Ethernet chip before the new one is ordered, and feed one channel past the converters
- When a stream loses a packet, read the PC's own port before looking at the board
- Receive a board's stream in one thread and write it to disk in another, with seconds of memory between them, and raise Linux's socket room
- Decide at a frame's first byte whether there is room for it, and test with every buffer full
- An ECP5 design can build clean, meet timing, load, and still be dead: count the global clocks
- A divided clock starts in as many places as it divides by: read which, and give the PC a way to start it again
- An oscillator that follows another needs a range for both parts' errors, added
- "No 8b/10b errors" does not prove a pair's polarity
- Plant the skew, the noise and the bad start in a bench, and check that the bench's own timing is random
- A Zynq UltraScale+ design without the processor's block (PS8) stops the Linux that runs beside it, however it is loaded
- Step the phase of only one output of an ECP5 PLL, and leave PHASESEL constant
- A block RAM can lose words though nothing writes to it: its read clock has only to glitch while the address moves
- A clock that comes from a chip without power is noise, and it puts input gearboxes out of step for good
- A training pattern that is the same for every sample cannot see a pin that is a whole sample off
- yosys takes a name used before its declaration for a new wire that nothing drives, and builds the bitstream; Icarus stops
- An ECP5 output delay tap (`DELAYF`) is about 27 ps, not the nominal 25

### [Testing firmware and gateware on a PC](host-tests.md)

**[Host tests of firmware and gateware](host-tests.md#host-tests-of-firmware-and-gateware)** (52 rules, newest 2026-12-31)

- Before the board exists, run the Verilog that the bitstream is made from, all of it, with the PC's real program at its serial pins
- Break every joint and hold every line of the board's own netlist, one at a time, in the simulator that the bring-up program runs against
- Test a bus slave against a master that keeps the standard to the letter; a home-made master and a home-made slave can be wrong together
- Compare a time measurement with the truth and not only its scatter
- Test a radio's host with a plain cable first, by a second pattern
- Run the host's driver against the RTL
- Let someone who has not seen the controller write the chips' models, and make every silence of a data sheet a parameter
- Put the reset first in a clocked block that a behavioural model listens to
- A path into another module's signals simulates and synthesizes to nothing
- Give a memory card the rest of its block before you ask it anything
- Run the finished gateware and firmware on another board before yours exists
- A task with arguments that several `always` blocks call on the same edge must be `task automatic`
- Test the pin layer against the datasheets on a PC
- Check the protocol with somebody else's decoder
- Test two implementations of one standard against each other also where no printed example goes, first of all where an encoding changes its length
- Give a library each of your own messages with every single bit wrong once, before you build on it
- When a netlist puts a new output on a pin that was unused, grep the init code for that pin
- Set the speed of every pin that carries a clock or an edge: an STM32's reset value is the slowest
- When a netlist moves a load to the other side of a fuse or a switch, search the firmware for every use of that rail's reading
- Read what a vendor library writes to a flash's status registers before trusting its block protection
- Test a chain of shift registers with a pattern and its inverse, not with the present setting
- A program that types to a firmware's shell waits for the echo of each letter and for the prompt after each command
- Run a unit's PC driver against the firmware's simulator from its first second
- Give a detector a second event on the heels of the first
- Two converters, each with its own clock into the FPGA, need their words lined up, not only their bits
- Run the compiled program, not only its logic, against the netlist before ordering
- Write each output once in a round of the main loop
- Take the emulated board's truth from the copper, the netlist and the data sheets, never from the firmware's headers
- Do not sample a switched current at a round interval
- A sensor that measures freely will one day be read while it writes its results
- Cut every wire of the netlist, one at a time, and ask whether anything notices
- Give the simulated board every load the real one will meet before trusting a fault detector
- A simulated plant made of pure sines hides whatever lives in the edges
- Whatever the firmware learns at start, learn twice and compare
- Two people holding hands move both pads; one person who touches something earthed moves one
- Read a touch pad beside a transmitting coil at several points of the coil's wave, and average
- Never learn a lower reading as the bare pad at once
- A block that keeps something beside the system's time follows the time's number, not a count of its pulses, and stops with a flag when the number jumps
- Test a LiteX part through a real register bank, by the registers' names, not by writing its signals
- Generate the design at its real size in the same sitting as the scaled-down test
- Compile the host tests with `-fsanitize=address,undefined`
- Draw what the pins do in one real cycle of the simulated board, and look at it
- List the states that the real part can be in, and give its stand-in every one of them
- Put the real thing in the place of a stand-in before believing the timing
- A simulator must not be kinder than the board: look for everything that it gives away for nothing
- A calibration that passes on one simulated board has been tried on one board: run it on dozens, each with its own offsets and noise
- Build the simulator again before its tests count
- Run the files that touch the hardware on the PC as well, with the few SDK functions they use replaced
- A test that reads another author's table asks what is true of any such table, not what stands in this one
- A part's memory works line by line: test it with the same line twice
- Test a reader with its author's own writer, not with bytes made by yourself
- A model of a register bank that accepts everything tests nothing: give it the logic's own rules

**[Proofs and exact comparisons for gateware](host-tests.md#proofs-and-exact-comparisons-for-gateware)** (3 rules, newest 2026-12-30)

- Do not exempt reset from a safety property
- Compare pins to the clock and words inside the core to the bit, not "about then" and not at the output alone
- Hold your quick model against the real logic with your own program's writes

### [Latched parts behind I2C expanders](latched-parts.md)

**[Latched parts behind I2C expanders](latched-parts.md#latched-parts-behind-i2c-expanders)** (26 rules, newest 2026-12-31)

- An expander can't update a 10-bit word in one write,
- Leave the expander's pins as inputs at power-up (0xFF),
- Write an expander's output values before making its pins outputs, and look up what the value register wakes as
- "Off" must not hang on the bus that may have failed
- A limit kept in a chip's register has to be looked at again
- A read from a chip that the stop switches off can be torn: look at the stop again before believing what was read
- After a restart with outputs on, switch off what cannot be read back whole; never fill the gap with a default
- Before writing an expander, read back that it is as you left it
- A command that waits has to ask, before it switches on, whether everything was stopped meanwhile
- A power budget counts the higher of where a supply is and where it is told to go
- A sensor that is broken counts as over its limit
- A guard that looks for "nothing there" must first see its sensor move
- No answer from a chip is "not known", never "no fault" and never "off"
- A touch pad that never rises is shorted, not touched
- A timed output ends by the clock of the core that makes it
- A sensor can answer and have stopped measuring
- A check that switches something off for one bad read needs a second read, if the part sends no checksum
- State a limit on light in each LED's own range
- Blame no part while a shared stop or reset line is low, or was a moment ago
- Make a stop latch, and let it be cleared only with the number of the stop that was seen
- An over-temperature limit has to let the permitted load through
- Take a sensor's "data ready" by its level as well as by its edge, if it stays up until it is read
- Check the CRC and the status word that a converter sends anyway
- Test the write order in a host model
- An FT2232H's ACBUS0 and BCBUS0 are TXDEN while that channel is a serial port
- Look for your board's chips on boards you already have, and run your driver on them before you order

### [Links, clocks and boards that run](links-and-running-boards.md)

**[Links, clocks and boards that run](links-and-running-boards.md#links-clocks-and-boards-that-run)** (36 rules, newest 2027-01-01)

- Close a tracking loop on the board, never over a network
- A measurement of a transceiver's state can move that state
- Test a receiver over a cable at the weakest swing that the real source may give, not only at the sender's default
- A script that claims shared equipment must stop when the claim is refused
- "It runs" is no proof that the last command was taken
- "Ask for a restart" is not "restart": a watchdog restart is a countdown, and whoever asks again or goes on feeding begins it anew
- A watchdog that one core feeds says nothing about the other: feed it only while every part that matters has given a sign of life
- "Nothing there" needs the counter that would have moved
- Silence is not a sign of health: show when each unit was last heard, beside the list of those that complained
- Sweep an asynchronous command over every cycle around the event that it may meet
- "Stop at once" lets the packet that is armed go out whole
- A strobe "at the moment of" something has a delay: simulate it, and write the number beside the test point
- A test partner must speak the protocol's start-up, not only its idle
- "Valid" is no proof that the pulse comes: count the pulses, and compare nothing while the count stands still
- A protection that forbids a service to change something may forbid it to ask, too
- A pin that must go to its safe level needs a way there that uses no clock that can stop
- A watchdog in the FPGA reaches only the FPGA's own pins: list what hangs behind a serial expander, and who switches that off
- An expander's output registers wake as ones: write them, read them back, and only then make the pins outputs
- A server that commands a transmitter needs a dead man's rule, at the module and not at the controller
- Loading the FPGA is not a power cycle: its registers go back and the chips around it keep theirs
- A chip on the board can lose its settings while the processor lives: count its failures in a row, take the lines to safe, and start it again from its reset pin
- Ask a chip for its state before the command that changes it, and run a new watch against healthy chips
- Count what a program drops by its kind
- Before a program obeys a report, it compares the report with what it can count itself
- A flag that an interrupt or another core sets needs a named owner who clears it: try each such event twice in a row
- Check that the console's text comes out where the plug is
- A new watch over a running system can be the fault: give its sensor time for a first whole reading
- Take a time-out on a hard block from the bench or the data sheet, never from its simulation model, and give the block's stand-in the real time
- Before you widen what an actuator can do, find every gain in front of it, and simulate the start from both ends of its range
- A setting that the shell confirms is not in use until its effect is seen
- A time stamp keeps its last value for ever: count its edges before you believe it
- End a pulse by its own length, not by the clock's reading
- A flip-flop that samples every other tick must find both edges of a waveform on the same kind of tick
- Test a block as it is joined to the others, not alone
- An MMCM or PLL whose input clock comes through a cable needs a reset after every outage, from logic on a clock that never stops
- A helper program that holds a board's outputs on needs five things: an end that switches off on every path, a lock against a second copy, signals that interrupt a read...

**[Lines that two boards or two programs share](links-and-running-boards.md#lines-that-two-boards-or-two-programs-share)** (8 rules, newest 2027-01-01)

- Ask of every "done" which wire tells it, and in every simulated run compare what was reported sent with what left the antenna
- Simulate together all the units that share a line or a time slot: each one alone passes
- Look, then act, must be one step
- When two owners take turns on a set of lines, make one line say who has them, and let the other owner drive only while it says so
- Read a fault line before enabling as well as after: low before means "not ready", low after means "fault", and only the second is counted
- A start-up time has a least, a usual and a most: whoever waits needs the most, or better the line itself; whoever checks "nothing happens before" needs the least
- A shared open-drain line cannot be read while you pull it, nor for some microseconds after,
- For each network port, write which computers can reach it as delivered, and which setting opens it

### [Radio chips and radio protocols](radio-chips-and-protocols.md)

**[Reading a radio chip's data sheet](radio-chips-and-protocols.md#reading-a-radio-chips-data-sheet)** (12 rules, newest 2026-12-31)

- Look up every command code in all the places where the data sheet prints it, and let the maker's published driver settle a difference
- Check each free choice of the chip against its page before the protocol counts on it
- Count a packet bit by bit, header and coding included, before promising air times
- Before choosing how far a radio hops, ask how many calibrations the chip stores and when it may calibrate
- Calibrate before loading a packet
- Look up the reset state of every pin that can start something
- Find out what BUSY means for each way of starting
- A chip's "sent" comes later than the last bit
- Load the maker's patch after every reset, not once
- Set every setting of a mode again after each change of mode: what the chip keeps through it is not in the data sheet
- A radio chip's own noise figure may stand in no data sheet: work out its range, and carry the range
- When an option's whole gain rests on one assumed figure, print the assumption beside every result, and sweep it

**[Protocols for hopping radios](radio-chips-and-protocols.md#protocols-for-hopping-radios)** (18 rules, newest 2026-12-31)

- What a lost radio needs to follow a packet must not depend on what only that packet can tell it
- A search weighs what it could have heard, not that it has listened, and begins at the likeliest place
- Hopping inside a packet makes long packets weaker, unless the code can bridge a lost dwell
- A signal wider than the channel grid touches several channels: count them before working out the loss
- If the two ends send with different power, choose mode and path by what the other end hears
- A radio that has a guaranteed slot must not use the free slots as well
- Radios that are switched on together collide on the first try, always
- Two radios that have no address yet share one nonce
- A nonce made from the time means silence after a restart, until the time has passed the stored mark
- Count propagation in the time budget
- A rejection figure is for one strong signal: add up all of them
- A limit on sending must first count what the network cannot do without
- A rule that measures what it changes argues with itself: subtract your own change before you compare
- A message that must arrive once, over a way that confirms nothing, is sent several times under one number
- When the end of something is repeated for safety, stop repeating it as soon as the same thing is given again
- Position = part number x part size is right only while the size stays
- Planning the next step must not take away what the present one still needs
- Give the pins that select a hop profile a Gray code

### [The RP2350 and the Pico SDK](rp2350.md)

**[RP2350 and Pico SDK](rp2350.md#rp2350-and-pico-sdk)** (27 rules, newest 2026-12-31)

- An RP2350's pads have their inputs off after a reset; an RP2040's have them on. A program written for the RP2040 reads 0 at every pin it never set up
- RP2350 and the Pico SDK (2.1.1), two traps found on the bench
- Raspberry Pi's debugprobe builds for an RP2350 of your own without a patch
- The SDK's USB reset interface lets the PC name a GPIO as the "activity LED", and the boot ROM drives it
- The boot ROM runs none of your safety code
- A failed write to something live needs an answer of its own
- The Pico SDK's UART console blocks the loop, and its USB names are cut at 20 characters
- Call `tud_task()` before every bus transfer that can run into a timeout, not once a round of the main loop
- Reset the RP2350's I2C block after every transfer that times out, also when both wires are high
- An RP2350's I2C block believes only its own pins
- Emulating an RP2350 through a watchdog reset into BOOTSEL
- Several RP2350s on one BOOT line need a diode each, and RUN a pull-up of its own
- The Pico SDK does not wait for the STOP after an I2C address that nobody answers
- After every mend of an I2C bus read back each chip's settings, and judge a sensor by readings that change
- To free an I2C bus after a restart, clock only while SDA is held low, then send START and STOP
- After a multiplexer has switched, throw away what the ADC's queue already holds
- Work out a divider into the RP2350's ADC with the input at 100 k, the least its data sheet promises
- Give an SPI converter's wires the controller's weakest drive that still meets its timing
- Test every way in that the documents name, on the board as it runs
- Open-drain on an RP2350
- An RP2350 with a reference clock other than 12 MHz cannot be loaded over USB while it is new: bring SWD out
- `wait` is a word of the PIO assembler and cannot be a label
- Before relying on a weak pull-down at an RP2350's pin, look up the chip's stepping: erratum E9
- An RP2350's pin comes out of reset with its pull-down on: switch it off in the program wherever a resistor on the board is to hold the line high
- Keep interrupts on while flash is written, with the whole program in RAM
- Compute the stack of every core from the finished build; the default is small
- Look at what one library call brings along

### [Stored state, power cuts, locks and limits in a program](stored-state-and-limits.md)

**[Power cuts and stored state](stored-state-and-limits.md#power-cuts-and-stored-state)** (14 rules, newest 2026-12-31)

- Test a power cut by cutting the power, not by stopping the program
- Cut the power inside every write, and between the two halves of every change that takes two steps
- A simulated flash memory takes the real part's time, and loses what it had not finished
- List everything that survives a restart and everything that begins again at 0, and look for whatever joins the two
- Whatever you hand out is stored before the other side can use it
- While a new limit is being stored, the old one still holds: keep the limit that is asked for apart from the limit that is stored
- Whatever may never be used twice needs a memory of what was used, and that memory outlives the list of present users
- A device that comes back repeats its last order: treat the repetition as the same order
- A retry must not destroy what it falls back on: before it erases, it knows where the last good copy lies
- Ask what a device forgets without power before you load anything into it
- A setting written to a chip's working registers and not to its stored configuration is gone at the chip's next reload: look up when that is
- "Not there" can mean "not yet"
- When a device learns to start by itself, look again at every state in which you leave it
- Do not store what a control loop changes

**[Locks, keys and steps that cannot be undone](stored-state-and-limits.md#locks-keys-and-steps-that-cannot-be-undone)** (9 rules, newest 2026-12-31)

- Before locking anything for ever, read it back and compare; after it, try it
- Two chips that share a secret also share a bus, and somebody can hold a probe to it: ask of each result whether it passes in clear
- Say in the name or in an assertion of a decryption function whether its length counts the tag; a comment is not enough
- Whoever searches memory for a secret must know every form in which it can lie there
- `memset` at the end of a function does not clear a key
- A static buffer inside a function is forgotten by the code that erases and by the test that searches
- An operation that wears a part must have a price for whoever asks for it
- A button that erases needs a time, and the time needs a test with a line that rises late
- What must not wait stands first in the function, before every early return

**[One program that runs several units](stored-state-and-limits.md#one-program-that-runs-several-units)** (10 rules, newest 2026-12-31)

- Take all decisions about a group before you change its first member
- A rule that gives away what is spare must be able to take it back without being asked twice
- One bad entry in a list must not stop the loading of the others
- A list and the event that needs it may come in either order
- A start that fails must give back what it took
- Forget what a unit had counted before you restarted it
- A cause that clears itself needs a latch of its own, and the latch is armed only after the event is over
- A diagnosis that switches off its own evidence must be kept until the power has been off
- Repeat a command that got no answer once, then give up loudly
- A number with a special meaning ("0 = everybody") must be out of reach of names and lookups

**[Limits and budgets in a program](stored-state-and-limits.md#limits-and-budgets-in-a-program)** (29 rules, newest 2026-12-31)

- Round down where a budget binds, and check by turning the rounded value back into the budgeted quantity
- "Lowest" is not "harmless": work out what the lowest setting still gives and takes
- A rate limiter whose bucket is smaller than one packet lets nothing through, for ever
- Limit an average by a small purse that fills all the time, not by a sum over a window
- A limit on heat is one sum over one sliding window: "half of the time, and no burst longer than X" lets a train of short bursts through
- Build a limit on the most that the format allows, not on the usual value: "the longest packet" is computed from the largest payload
- Beside a limit, say what it limits and what enforces it: a part, a program, or nobody
- What a part may do and what it gets are two numbers: publish the second
- When two rules guard one thing, say what each of them protects, and let the stricter one count
- Tie a rule to what causes the danger, not to a setting that usually goes with it
- Judge a reading by the range that its author calls healthy, not by the limit at which the protection acts
- Know which side of an error is the dangerous one, and send every unknown to the other
- "Not measured" needs a value of its own, and the reader must keep it
- Do not note "done" before the called function has said that it worked
- Store with a value the time at which it was valid, and say what is used when it is too old
- Store what was measured, not what was concluded from it
- A permission that rests on how a thing stands on the bench is proved each time it is used, not once
- Test a limit with a load that would exceed it, and show in the same test that without the limit it does
- Judge by the same sample that you counted
- A device whose sending you cannot measure is limited by the line that lets it send, not by a count kept afterwards
- A part's alarm as delivered protects nothing that you did not check
- A protection that waits for a sensor's next regular reading is as slow as that sensor: ask of each link of the chain which clock it waits for
- Find a frozen sensor by asking whether it moves when it must, not whether it has been quiet
- A rule that lets go "after a while without an error" counts the uses in that while, not the time
- Let a probe that fails make the next one rarer
- When one setting serves several uses at once, take the safest of them, and test it with a table that is not flat
- Two thresholds, on and off, differ by what the switch itself changes, and by the noise
- The end of a warning is defined by what its reader wants to know, and tested in the state in which it should end
- Give each choice that takes turns a counter of its own, and pass the turn on when it was used, not when it was offered

### [Time, load and chance in tests](time-load-and-chance.md)

**[Tests in simulated time](time-load-and-chance.md#tests-in-simulated-time)** (26 rules, newest 2027-01-01)

- Start a block at every phase of every counter that runs on between its runs
- A long check runs on a copy of what it checks that stays as it is, and an error that is not the design's stops it
- A simulated board whose time is the PC's fails tests of a moment on a busy PC: let a test put its fault at the moment a command arrives
- Let time pass in the simulator while the PC computes and while a command travels
- Choose constants on a hundred random starts or more, and test the winner on starts it was not chosen on
- A few random runs show the middle and not the tail: do not print the span of five as the range
- Equal quantiles are a finding, not a result: something in the test is not random
- A limit for one random run cannot be both safe and sharp: put a second one on the mean of several
- A test draws its random numbers from one seed, prints it, and can be given one
- When a check fails now and then, work out how often before you blame the load
- To show that a call never waits, take its quickest time, not its slowest
- Try an asynchronous event at many moments, and count how many of them catch a planted fault
- Work out when each counter overflows, make it turn over where everything timed by it comes out even, and start a test just before that moment
- Test a scheduler with as many units as it is made for: two hide what ten show
- Never wait for a time that the clock cannot show
- Let the simulated hardware be waited for by events, not by polling
- Keep one scenario that must fail for each thing the scenarios are to catch
- End a simulated run later than the longest delay in it
- Cut an event-driven simulation at every event that can reach the receiver, not only at the receiver's own
- Draw the rare value on purpose
- When a bench's random numbers change, look at the bench's own limits again
- Count what became of every order, and let the bench add the counts up
- Cap the log of a bench
- Test the participant that does nothing
- Start one test from the state in which a device leaves the factory
- Before running a simulation's tests side by side, find the file they all write
<!-- index:end -->
