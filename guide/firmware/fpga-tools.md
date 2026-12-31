# FPGA tools and bring-up gateware

## FPGA tools and constraints

- **Before planning a build on a large AMD part, check that a licence is issued for the computer that will run it.** Vivado's free edition builds the XC7Z012S and the XCZU7EV; the ZCU102's XCZU9EG needs
  the Enterprise edition, and its licence files are tied to a network card. Vivado says so only after minutes, at synthesis. Until the licence is there, build the same design for the nearest part of the same family,
  speed grade and transceiver that the free edition takes: it proves the wizard's settings, the size and the timing. Never work round the tie. (Vivado 2024.1; RabbitEars, 2026-12-24)
- **A 7-series GTP that samples something other than ordinary data needs `RXLPMOSINTNTRLEN` high.** The wizard ties it low and UG482 v1.9 does not explain it.
  Low, the receiver's threshold stays wherever its last reset left it, up to 200 mV off: a one-bit receiver on the clock-recovery hold was deaf at 253 to 377 mV after most resets.
  High, 96 of 96 looks read 50.0 % ones, and links ran down to 126 mV. Ordinary 8b/10b words at 1.25 Gb/s and full swing did not care: 11 of 11 starts and 200 of 200 receiver restarts
  either way (ECP5-white-rabbit, 2026-12-30; small swing not tried). When a receiver is moody, count the ones of a ten-and-ten pattern at small swing, then bring out the inputs that the
  wizard ties off, one register bit each: all eleven took one build of ten minutes and a run of two (RabbitEars on two Brain-1s, 2026-12-30).
- **Read the gateware with every tool that will build it, each time it changes.** Verilator, Icarus and Yosys all took `wire a, b = x;`; Vivado refuses it, and for a night two of three hosts could not have been
  built. `xvlog` alone reads the whole core in a second (RabbitEars, 2026-12-30).
  Verilator 5.053 also took a register that was used before its declaration, which Icarus Verilog 14 refused. (a private radio project, 2026-12-30)
  It refuses SystemVerilog's reserved words as names in a plain Verilog file (`soft`, `before`, `inside`, `within`, `final`), which Icarus with
  `-g2005` accepts. (a private radio project, 2026-12-30)
- **The 7-series transceiver wizard gives each lane its own word-clock buffer even when all lanes share one reference.** Two buffers of one frequency are two clocks, and logic that serves both lanes from the first
  has no timed path to the second. Timing was met and nothing warned. Point every lane's user clocks at the first lane's buffer after generating the core, and let the build script fail when more
  than one buffer drives the transceivers' user-clock pins. (gtwizard 3.6, Vivado 2024.1; RabbitEars, 2026-12-24)
- **In Vivado's simulator, do not index single bits out of a very wide vector inside a loop.** A search through a 160,000-bit register did not end in five minutes; cutting out the 4400 bits that could match first
  made it a second's work. (xsim 2024.1; RabbitEars, 2026-12-24)
- **Vivado builds a processor with an empty memory when it cannot open the `$readmemh` file, and only a critical warning says so.** Timing was met and a bitstream came out. Give the hex files' full path or lay them beside
  the sources Vivado reads, stop the build on any critical warning, and count in the routed checkpoint how many of the memory's blocks have a non-zero `INIT_00`. (Vivado 2024.1; ECP5-white-rabbit, 2026-12-25)
  A test bench has the same hole. `reg [1023:0]` for a file's name holds 128 characters; in a longer folder every `$readmemh` failed with a warning,
  and one bench reported success over nothing. The name now has 1024 characters, and a bench that cannot open a file stops, which has a test of its
  own. (a private radio project, 2026-12-30)
- **Read Vivado's utilisation report after each change to a memory: it may take the block RAM's output register into a multiplier and build the memory
  from LUTs.** The only sign is the warning `Synth 8-6849 Infeasible attribute ram_style`: 384 LUTs in place of half a block RAM. A register for the
  memory and another for the multiplier were not enough; only a separate module with the true dual-port template was accepted. (Vivado 2022.1; a
  private radio project, 2026-12-30)
  The shape of a deep memory counts too: one array of 12,288 words took 18 block memories, three arrays of 4,096 take 12. (Vivado 2022.1; a private
  radio project, 2026-12-30)
- **Simulating a 7-series transceiver from LiteX in xsim: four traps** (Vivado 2024.1; ECP5-white-rabbit, 2026-12-25; `gateware/peer/test_phy.py` there gets round all of them):
  - LiteX writes combinational blocks that pass through their reset values with blocking assignments; xsim takes that for edges, and two blocks can wake each other for ever at one instant of simulated time. Write each signal as
    its own `always_comb` for the simulation.
  - The transceiver's model never gives the falling edge of `RXPMARESETDONE` that UG482 (p. 53) tells the reset sequence to wait for. The bench has to supply it.
  - The PLL's model drifts against a recovered clock by nanoseconds. Logic that crosses between the two then fails by chance, which looks like a fault of the design. Record the words before and after the crossing first.
  - `xelab -L unisims_ver` takes a cell from Vivado's library before your own module of the same name, silently. Give a stand-in another name, and look in `xelab.log` for which was compiled: two results that agree to the
    picosecond with the run before the change are the sign.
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
  Met again with an FPGA suite's old cmake and GCC ahead of the system's: the project's check script now sets `PATH=/usr/bin:$PATH` in its first lines. (a private radio project, 2026-12-30)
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
- **Compare the FPGA's constraint file with the other board's harness table by a script, not by eye.** On the first run they differed in most places,
  and one FPGA output was wired to an output. (a private radio project, 2026-12-30)
- **Generate FPGA constraints for differential inputs from the pin plan.** Declare the P ball as LVDS, and give the N
  ball no port. One LPF declared an input's N side as a 3.3 V output that would have driven against a buffer's output. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Give an input-only bit of an `inout` port its own `BB` cell with T = 1.** In a vector with one driven bit, yosys tied the others to constant 0, both with `assign d[2:0] = 3'bzzz` and with nothing
  assigned; the FPGA then drove them low and their readers saw a constant. The RTL simulation passed, and a microSD card seemed dead for five weeks. Let the build script fail
  when the synthesised JSON has an `inout` port with a constant bit. (yosys 0.70; ECP5-2ADC-2DAC, 2026-12-24)
  Two derived boards had it at the card and also at the configuration flash's data output, where every saved setting would have been lost at the next start. Give the check a list of the
  pins the design must read as well, and fail when a pin on it has no reader. (two private boards, found in the netlist before the order, 2026-12-24)
  - **The check for `inout` ports sees only a top module that declares them so.** LiteX writes a pin that goes to a `TRELLIS_IO` instance as `input wire`, and the check passes whatever happens. Start from
    the list of pins that must be two-way: on each exactly one `TRELLIS_IO`, its T not constant, its O with a reader. (ECP5-white-rabbit, 2026-12-24)
- **Check that no pad is in use on a ball that is not the design's.** A `TRELLIS_IO` whose B goes to no port (a spare `Signal()` given where an I2C class wanted a clock pin) is no error: nextpnr puts it on
  any free ball, with or without `--lpf-allow-unconstrained`. By the seed it pulled down the configuration flash's data line, an Ethernet transmit line or the USB serial
  input, while "every port is on its ball" passed. In the placed JSON compare the `NEXTPNR_BEL` of every `TRELLIS_IO` with the balls of the board file, both ways, and its `DIR` with the pin's.
  (`check()` in ECP5-white-rabbit's `gateware/g5/node.py`; tried on a ten-line design, and it finds the pad in six old placements, 2026-12-24)
- **Before trusting a test bench moved from Icarus to Verilator, plant a fault that only the bench's own models can notice.** Verilator 5.053 is many times faster and
  was wrong twice without a word. It takes `always @(a or b)` for combinational logic whatever the body does, so a synthesizer's model never woke at its trigger and
  counters of timing faults stayed at 0, because nobody asked them; `initial forever @(a or b)` waits in both simulators. And a delay written as a sum with a condition
  inside `#( )` came out as 19 ns where Icarus made 7.5; the same sum put into a `real` first is right in both. Both looked like faults of the design. (DroneSAR's
  digitizer, 2026-12-25, simulated)
- **Name the ECP5 multiplier yourself to get its input registers.** yosys leaves `MULT18X18D`'s own registers unused and puts
  them in the fabric, 1-2 ns of wire away. An explicit instance with `REG_INPUTA_CLK("CLK0")` and `REG_INPUTB_CLK("CLK0")` took a correlator from
  one placement in four at 117.5 MHz to four in four, at the same latency; keep a behavioural model under `ifndef SYNTHESIS` and
  compare the two engines' answers. (yosys and nextpnr of oss-cad-suite, a private radar receiver board, 2026-12-23)
  The block alone does not show the fault: a radio core ran at 170 to 185 MHz by itself before and after, and in the full chip one placement of two had
  put a multiplier 57 columns from its registers: 114 of the 125 MHz wanted, and 142 with the same seed after the change. On a slow grade keep one fabric register between a block RAM and the multiplier as well: nextpnr has
  5.8 ns for the RAM's output on grade 6, against 1.4 ns on the 5G parts' grade 8. Where Vivado reads the file too, guard the instance with `ifdef YOSYS`: Vivado defines
  `SYNTHESIS` as well. (RabbitEars `gateware/rtl/re_mul.v` in ECP5-white-rabbit, 2026-12-24)
- **A Verilog concatenation is unsigned, and makes the whole expression so.** `{i[7], i, 2'b0} - offset` extended a negative
  offset with zeros and moved the answer by up to 190 MHz. Write `$signed({...})`. A simulation with a nonzero, negative offset found it; one with
  zero offsets would not have. (a private radar receiver board, simulated, 2026-12-23)
  The same in a conditional: `c ? signed_a : {concatenation}` makes the whole expression unsigned, and the sign of `a` is lost before it is widened.
  Compute both sides in signed wires first. Verilator 5.053 does not warn; a comparison of products with the model found it. (a private radio project,
  2026-12-30; simulated)
- **Simulate a converter's DDR bus from its timing figure, not from "even bits on one edge".** The ADC gave a sample's even
  bits at the falling edge and its odd bits at the next rising edge; the FPGA's 1:4 input cell starts its word with a rising
  edge. The receiver compiled, met timing, and paired the bits of neighbouring samples. A page of test bench with a counter
  as the signal and plain models of the input cells showed 0 of 460 words right, and 460 after the fix. (a private radar receiver board, 2026-12-23)
- **Demand that every placement seed meets the clock, not one.** A build that accepted "1 of 4 placements" passed a small,
  correct change that had taken the design from 120 to about 103 MHz. Twelve seeds of the old and the new source showed that it was no bad luck.
  The slow path was in untouched logic: one shared gate served a detector at the ADC's pins and a counter at the DAC's, and its net crossed the
  chip twice. Two redundant clears in the counter had made the sharing possible; without them all 24 seeds met 117.5 MHz, at 125 to 144. (a private radar receiver board, 2026-12-23)
- **Give the placement and routing step a time limit, and let its message say "try another seed".** nextpnr has none: one seed of a design stood at
  30,000 unrouted arcs with the number rising, after twenty minutes of routing, where a design 70 look-up tables smaller routes in two and a half. The next seed
  was placed, routed and met every clock in eight minutes. Look at the "remaining" column of the log: a healthy run falls steadily. (ECP5-white-rabbit, 2026-12-24)
- **Place and route a new block alone, on the real part, before it goes into the big build.** A time-code encoder passed its simulation and
  then missed 125 MHz in the full design (117.5), after twenty minutes. The block alone, behind a small register bank, takes half a minute a turn, and
  its slowest path names the logic: three 32-bit compares feeding the calendar's carries in one cycle. Deciding in one cycle and acting in
  the next took the block from 160 to about 205 MHz. Expect the full design to be slower than the block alone, by a quarter here.
  (ECP5-white-rabbit, 2026-12-24, `gateware/g6/irig_fmax.py`)
- **A register that steers hundreds of places wants copies of its own.** The slowest path of one core was a single gate and 13.7 ns of wire, behind a
  bit that steers 850 places. `max_fanout` on that register gave 1.9 ns back. (Vivado 2022.1; a private radio project, 2026-12-30)
- **An estimate of logic by counting operators needs each block's deadline beside its row.** One was good for tables and memory (13 % too low, 4 % too
  high) and poor for multipliers, 41 where 64 were needed, because the time in which a block must answer had not been counted. (Vivado 2022.1; a
  private radio project, 2026-12-30)
- **Prove the FPGA's pin plan with every primitive the board will ever ask of it, before the layout is routed.** A dummy design with one
  of each (both transceivers, their reference inputs, every clock input with its PLL or edge clock, every DDR input and output, every pull) placed at the
  planned balls takes minutes to place. It refused a plan that every table had allowed: one edge clock had to reach pins on both sides of an ECP5, which works only through
  an `ECLKBRIDGECS`. Plant two faults (a clock on a pin with no clock path, a pair on two balls that are no pair) and see both refused.
  (ECP5-white-rabbit, nextpnr, 97 of 97 pins, 2026-12-24)
  **nextpnr-ecp5 places a double-rate cell on any ball**, also in bank 8, where a built board has shown there is none, and on the top side. Read from its log where each `IOLOGIC` went and
  refuse all but the left and right edges. Four faults of five were refused by the tool and this one only by that line. (DroneSAR-D, `gateware/digitizer_pins.py`, 109 lines, 2026-12-25)
- **A transceiver's P and N may be exchanged on the board where that saves a crossing, if the exchange is written once and read by all.** Three pairs crossed at an
  ECP5's transceiver balls; exchanged there, all lie on one layer with no via. The list lives in the pin plan, the gateware inverts exactly those lanes from it, and the schematic says it
  beside the pins. Inverting is a bit in the transceiver for receive and one `XOR` for transmit. (ECP5-white-rabbit, 2026-12-24, simulated)

- **Make the build fail on nextpnr's hold warnings: it calls a clock "met" while its hold times are broken.** nextpnr-ecp5 0.11 prints `Hold/min time violation for clock ...`
  as a warning, and leaves it out of the report's clock figures. One seed of three had three such paths on a 10 MHz clock kept on local wires (`noglobal`), under a script's line
  "every clock met". A slow clock does not help: hold does not depend on the period. A local clock is for one flip-flop or a small counter; one that drives tens of them needs
  a global. `pnr()` in the board's `gateware/g5/node.py` now stops on the warning (ECP5-white-rabbit, review and build log, 2026-12-24).
- **Compare the configuration clock with the flash's limit for the command the FPGA uses, not with its headline speed.** An ECP5 reads its flash with 03h unless told otherwise;
  a W25Q128JV takes 133 MHz for other commands and 50 MHz for that one, and the ECP5's clock is 20 % loose. `MCCLK_FREQ=62` would have loaded on most benches and failed on some
  boards, or warm. 38.8 is the setting below 50 / 1.2 (ECP5-white-rabbit, found in review, 2026-12-24).

## Bring-up gateware

- **LiteX's serial boot fails without a word if a frame is longer than the UART's receive FIFO.** At 3 Mbaud bytes come faster than the boot program on a 62.5 MHz VexRiscv takes them, and
  `litex_term`'s frames of up to 255 bytes overran a FIFO of 128: the boot program answered the magic word and then took no frame. Frames of 60 bytes loaded 35 kB in under 3 s. At 115,200 baud
  the processor has 26 times as long for each byte and should keep up (not tried), so a first try at the slow rate proves nothing. (DroneChirp-ECP5's bench design on ECP5-2ADC-2DAC, 2026-12-30; measured at 3 Mbaud)
- **The OSS CAD Suite brings its own `lsusb`, which knows no `-d`** and lists every device: a script that counted one board's USB interface with `lsusb -d` counted 41. Call `/usr/bin/lsusb`
  by its path once the suite's environment is loaded. (the same day; the suite of 2026)
- **Gateware written for a bring-up should need the least of its host.** `pmodbench` runs from the host board's
  oscillator, its serial channel and its Pmod pins: no PLL, no converter, no memory. It can be used as soon as the
  host passes power, JTAG and a first bitstream, whatever its later stages find. (AMOD and RF-MOD bring-up plan, 2026-11-15)
- **Run a new board's gateware on an older board with the same FPGA and Ethernet chip before the new one is ordered, and feed one channel past the converters.** A radar
  digitizer's core ran on ECP5-2ADC-2DAC with a generator in the head's place: receiver 1 heard it through two DACs, two cables and two ADCs, receiver 2 straight. The straight
  one was compared bit for bit with the Python model, so whatever the other showed besides was the analog path: Q 5.5 ns after I, the same from 0.4 to 3 MHz. The trial's
  script ran against the simulated board first; on the real one the logic passed at once, and the two mistakes left were in the host's software (a recording that ended
  at the first silence, and one that began with the last one's packets). (DroneSAR, 2026-12-25, measured)
- **When a stream loses a packet, read the PC's own port before looking at the board.** `ethtool -S` counts frames with a wrong check sum (`rx_crc_errors_phy` on a Mellanox
  port), and they vanish without another trace. 1 and 3 packets were lost in two runs of 916,000; the port had counted 1 and 3. The PC's 100 Gbit/s link to the switch had
  a poor lane, and the board had dropped nothing. Number the packets, and let the board mark a gap that it made itself, so that the two kinds can be told apart. (DroneSAR on
  ECP5-2ADC-2DAC, 2026-12-25, measured)
- **Receive a board's stream in one thread and write it to disk in another, with seconds of memory between them, and raise Linux's socket room.** A disk stands still now and then:
  the bench PC's own did for 0.6 to 1.8 s, and in one thread a pause of 1.5 s lost 25,000 packets of a 25.7 MB/s stream. Linux limits what a
  program may ask for (`net.core.rmem_max`): 0.2 MB on many systems, 9 ms of that stream, which lost 57 and 97 packets in 15 s even with the second thread; 4.2 MB, the limit found on a
  Raspberry Pi 5 with kernel 6.18, lost none in three such runs. Read the limit instead of assuming it. A fast PC set up for it hides both until the program moves to a Raspberry Pi. Plant the pause in the
  recorder's test, and see that the one-thread version fails it. (DroneSAR's recorder, 2026-12-25, measured on the PC against a stand-in for the board)
- **Decide at a frame's first byte whether there is room for it, and test with every buffer full.** A receiver looked for a free buffer when the frame was complete; with all
  four full, the fifth had by then been written over the one being read. And choose a test's addresses so that the IP header's check sum carries, once and twice: with
  10.0.0.x on both sides it never did, and a planted fault in the carry was not found. (DroneSAR's digitizer, 2026-12-25, simulated)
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
  - **Make the build count them and fail above eight.** A second board had "at most eight" in its plan, and its
    larger bitstream was built with eleven: the build printed the number, nothing compared it, and every clock met.
    An outside reviewer caught it, counting nine from the clock domains; the tool's own log ("promoting clock net",
    the DCCA line of the utilisation table) said eleven. Read the count from the log, never from the source.
    (ECP5-white-rabbit, 2026-12-24; nothing built, so the eleven were never loaded)
  - **Which clock is the ninth is luck, and a count is not enough: read the placed design.** On another board it was the feedback of the converters' PLL, in a file already released; twenty scenarios of the simulated board had passed, since they
    run the source. A one-second script in the build now asks nextpnr's own files three things: every net under "promoting clock net" also stands under "routing clock net"; every PLL tile in the `.cfg` that has an input
    has an arc to its `CLKFB`; the log has no "Hold/min time violation", which nextpnr only warns of while it calls the clock met. It takes each of the three away in memory first and must notice. Keep one faulty
    placement to try such a check on. (a private radar receiver board, 2026-12-26, read in the files)
  - **In Migen and LiteX the attribute is a tuple on the signal:** `sig.attr.add(("noglobal", 1))`. A plain string
    that is not in LiteX's own table is dropped without a word. Put it on every name the net has (the pad's signal
    and the clock domain's), then look for `(* noglobal = 1 *)` in the Verilog and for the net's absence from the
    promoted list.
  - **A transceiver's recovered clock may have no local way out.** With `noglobal` on the receive clock of an ECP5
    DCU channel, nextpnr-ecp5 failed in routing ("Failed to find a route for arc 2") after thirteen minutes: one
    build, one seed. A clock that only a frequency counter wanted was given up instead. Count a DCU's clocks as
    globals when the eight are shared out.
- **A divided clock starts in as many places as it divides by: read which, and give the PC a way to start it again.** 125 MHz made from 250 by a CLKDIVF stood 4 ns away in half of all
  starts, and with it every output and time stamp, while the guide blamed the transceiver. A phase meter (a slow beat clock) and a register that repeats the start let the PC
  bring the board back to its own place. **Two dividers on two sides of the chip** must see their start in the same cycle: launch it from a flip-flop on the fast clock. From another clock,
  73 of 400 simulated starts put them a cycle apart when one wire was 0.8 ns longer (ECP5-white-rabbit, `gateware/g5/test_start.py`, simulated, 2026-12-24).
  With the stop released by flip-flops on the fast clock itself, 2000 starts of 2000 on a real LFE5U-25F kept both sides in step, spread evenly over
  the fast clock's cycle (measured on ECP5-2ADC-2DAC, 2026-12-25).
- **An oscillator that follows another needs a range for both parts' errors, added.** A tuning word scaled for small steps covered 14 ppm; the ordered part may be 50 ppm off and its partner
  too, and the loop would have stood at its end with a good link and no error shown. Let the range move slowly when the word nears its end, and show the word to the user
  (ECP5-white-rabbit, found in review, simulated, 2026-12-24).
- **"No 8b/10b errors" does not prove a pair's polarity.** An idle with P and N exchanged is another legal pair of codes: 0 errors, and no link. Check the byte that must follow the comma, and
  say "exchanged" when it is the inverted one (ECP5-white-rabbit, found in review, simulated, 2026-12-24).
- **Plant the skew, the noise and the bad start in a bench, and check that the bench's own timing is random.** A bench that timed each new start from the clock whose start it measured found
  one outcome 400 times; a random wait before each gave 195 and 205 (ECP5-white-rabbit, 2026-12-24).
- **A Zynq UltraScale+ design without the processor's block (PS8) stops the Linux that runs beside it, however it is loaded.** CERN's White Rabbit node for the ZCU102 has none. Loaded over JTAG on two boards, and with
  `fpgautil` from the running system on one, it killed Linux at once each time (console, network, emergency keys); designs with the block were loaded dozens of times under the same system without harm. That the missing
  block is the cause is likely and not proved. Shut Linux down first (`poweroff`), then load over JTAG, and count one PS8 in the utilization report of a design that is to live beside Linux.
  (ECP5-white-rabbit and RabbitEars, measured, 2026-12-25)
- **Step the phase of only one output of an ECP5 PLL, and leave PHASESEL constant.** With CLKOS and CLKOS2 of one `EHXPLLL` stepped in turn, each time
  PHASESEL had gone to the other output and back, both moved one step more, always later, whatever PHASEDIR said. Asked for +50 and -61 ppm, the clocks ran
  +0.00 and -111.01; each alone was exact to 0.01 ppm. A control loop on top of it locked once in four tries, which looked like a fault of the loop. FPGA-TN-02200
  does not mention it; the cause is not known. Two steered clocks take two PLLs, which were then exact together. It is the change of PHASESEL that does it: one output stepped 1.07 million times
  with PHASESEL left alone gave none too many and none too few (a private radar receiver board, on the same board, 2026-12-29). Put it into the simulated PLL as well: the model
  written from the note passed the faulty design. (ECP5-white-rabbit on ECP5-2ADC-2DAC's LFE5U-25F, measured with counters, 2026-12-25; `gateware/ecp5_bench` there)
- **A block RAM can lose words though nothing writes to it: its read clock has only to glitch while the address moves.** 16 `DP16KD` of an LFE5U-25F, write enable low, lost 959 words in
  some 790 rounds of 0.17 s when short pulses lay over their read clock at any moment, and none when the address stood still, when the read port was disabled, or with a clean clock. Pulses, gaps and pairs of
  edges a nanosecond or more apart did nothing in a thousand million tries; closer edges and slivers do it. The word stays wrong until it is written again, and nothing reports it. Xilinx says so for the 7 series
  (UG473 p. 12: "even if write enable is Low"); Lattice's ECP5 guide speaks only of writes. So list the memories that are filled once, or only by the bitstream (tables, programs, filters), and are read with a clock
  that can stop, switch or be recovered from a line. For each: hold the read enable low from a clock that keeps running until that clock is steady, or fill it again after every link-up. Never make a memory's
  clock in plain logic: use `DCCA` or `DCSC`. One chip at room temperature: it can happen, how often is not known. (ECP5-white-rabbit on ECP5-2ADC-2DAC, measured, 2026-12-29; `gateware/ecp5_bench` there)
- **A clock that comes from a chip without power is noise, and it puts input gearboxes out of step for good.** Each `IDDRX2F` counts the edge clock by itself, so one that counts a short pulse its neighbours miss hands
  its bit over a sample early or late until the FPGA is loaded again. On an LFE5U-25F with pulses of about 0.5 to 9 ns laid over a 250 MHz clock, pins had moved at 64 % of 430,000 starts. With `ECLKSYNCB`'s stop held
  from a clock that keeps running until the converter is up, and the reset of `CLKDIVF` and the gearboxes let go before the clock (Lattice's order, FPGA-TN-02035), at none. The same noise behind that divider spoilt no
  block RAM in 422 rounds of 0.17 s. The noise was made on purpose: how much an undriven LVDS pair makes, a board has to show. (a private radar receiver board, measured on another ECP5 board, 2026-12-29)
- **A training pattern that is the same for every sample cannot see a pin that is a whole sample off.** Eyes, each bit alone and the wrong-bit mask all came out right in simulation with one pin's gearbox put out of step. Ask
  once more with a pattern that turns over from sample to sample, in both orders. (the same board, simulated, 2026-12-29)
- **yosys takes a name used before its declaration for a new wire that nothing drives, and builds the bitstream; Icarus stops.** Put `` `default_nettype none `` into every file, benches too, and simulate before loading.
  (the same board, 2026-12-29)
- **An ECP5 output delay tap (`DELAYF`) is about 27 ps, not the nominal 25:** 27.3 and 27.0 in two builds, a line through all 128 taps, speed grade 6, room
  temperature, one board. Over the whole line that is 0.25 ns, so measure it where the end matters. (the same bench, 2026-12-25)
