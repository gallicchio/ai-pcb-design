# Inbox

Lessons caught in the middle of work, waiting to be filed under their topic. One bullet each:
the rule in bold, the reason, the board and the date, and the topic you think it belongs to.

This page is capped at 25 entries (`scripts/check.py`). File entries at the next pause, by the
rules in [MAINTAINING.md](MAINTAINING.md), and never start a new board with entries here.

<!-- entries below; newest last -->

- **Before asking the owner or searching the web, look at what he already has: his purchase
  records, and his other boards' research notes.** On a timing node's first day both were missed
  at first.
  - The purchase records answered four questions before they were asked: two FPGA evaluation
    boards that the protocol's official core supports (a peer for interoperability tests, already
    on the shelf), a GPS clock with the time-code output the board must read, a spare oven
    oscillator, and that no 1 Gb/s optical modules were owned. Search the file names, open only
    the records a question needs, and keep prices paid and who paid out of anything committed.
    The owner's planning notes say where the records are.
  - A sibling board's `docs/research/` already held the transceiver study the new board needed
    (the family, the rails, stock, the latency facts, and two more owned boards with SFP cages).
    The first response called the transceiver unproven, and the owner had to point there (Jason,
    2026-12-23: "There is a lot of work on SERDES that you've already looked into"). Before the
    first web search, `ls` every sibling board's `docs/research/` and grep the boards for the
    block's name.

  (ECP5-white-rabbit, 2026-12-23.) Topic: working, under "Log, questions and decisions".

- **When two boards that depend on each other are started in parallel sessions, read the
  sibling's log before writing your own questions, and again at the start of each session.** A
  radio module for an SFP cage and the timing node it plugs into were started the same evening
  by two agents. The node's repository was empty when the module's session first listed it, and
  held a full first response fifteen minutes later. That response changed the module's
  recommendation twice:
  - it had already found, from the owner's purchase records, that he owns no switch from any
    maker but does own two kinds of FPGA board with SFP cages (transceivers to 3.75 and
    16 Gb/s). That turned "a module for anyone's switch" into a question, with "a module for
    the hosts on the shelf" as the pick;
  - it planned an FPGA whose two transceiver lanes are one dual, which the module's plan needs
    to know before the node fixes its part.

  Each board's repository is read-only to the other board's agent. So what one board needs of
  the other goes in a page in its *own* repository, and the owner passes it on.

  (RabbitEars, 2026-12-23; from planning, before any design.) Topic: agent-ops,
  under "Several agents at once".

- **Before proposing a bought board as a test bed, check that it has the connector the test
  needs.** A first plan offered two FPGA evaluation boards for proving a fibre link before the
  PCB. The owner asked (2026-12-23): "Do these have the SFP cages to really test this?" Neither
  did: both bring the transceiver to SMA jacks, so each would have needed an adapter as well, and
  the owner chose to go straight to his own board. Read the board's feature list for the exact
  connector, and give the whole price (board, adapter, cables) beside the price of a small run
  of the real PCB. (ECP5-white-rabbit, 2026-12-23.) Topic: planning, under "Budgets, estimates
  and prices".

- **Before using an open library's transceiver settings at a line rate its authors did not run, compare them with designs
  whose settings came from the vendor's own tool.** For the ECP5 at 1.25 Gb/s, liteiclink's solver divides the line rate by
  the PLL's oscillator divider; two SGMII designs multiply the reference to 1.25 GHz with that divider at 2, which its rule would
  call half the rate. `gh search code` on one parameter's name (`D_TX_VCO_CK_DIV`) found the designs in a minute. (ECP5-white-rabbit,
  2026-12-23; read in settings, not measured.) Topic: fpga, under "Transceivers".

- **A current read through a PWM is right only as a mean over whole periods, so choose the two rates together, and never average "the samples since
  the last tick".** An 8 kHz PWM sampled 16,000 times a second is seen at two phases only, and at a quarter strength the reading was 0.002 A
  for 1.2 A. At 9 kHz, 16 samples cover nine periods evenly. Then a tick that came early averaged a few samples, all in the on-time: a coil at
  48 % looked like one that takes 2.6 A, was called shorted and was not used again. Take the last 16 samples whatever the tick brought, and do not judge
  below about a tenth, where all 16 can miss the on-time. (HappyBFieldDay, 2026-12-24; found on an emulated RP2354A, `firmware/emu/`, not
  measured.) Topic: firmware, under "RP2350 and Pico SDK" or the host tests.

- **Timing a touch pad's rise in a loop: read the pin first, then the clock.** The other way round, an interrupt between the two reads gives a rise
  that is too short. A pad that learns its untouched state from the shortest rise then feels a finger that is not there, and keeps feeling it. Do not
  relearn from one reading either. (HappyBFieldDay, 2026-12-24; seen within half a second of starting on an emulated chip, not measured.)
  Topic: firmware.

- **Before your own board exists, its firmware can meet the real chip on a sister board, with its hands tied.** Compile the same `main.c` with a header, included last, that turns every
  pin call into nothing; disable every output in the pad as well (RP2350: `PADS_BANK0` OD); let it look at its own pins every tick, leave for the bootloader by itself after a few minutes, and write only
  to flash sectors that the other board does not use. Prove on an emulator that no pin is ever driven, and check that the shipped program is the same bytes as before. In 80 seconds on another board's RP2354A it gave the
  loop's timing (within 5 % of the emulator's), page and erase times (0.66 and 32 ms), the converter's rate and the watchdog's way back. Never load the real program there: its outputs meet the other board's.
  Try the script that will talk to the board against the emulator first, behind a pseudo-terminal: ours took a hung program, which keeps its USB port until the watchdog bites, for a port that was gone.
  If the PC simulator models your board's parts behind the hardware layer, link that model into the image: the whole program and its self-test then run on the chip, not only its loop (BenchRF `firmware/bare/`,
  the same chip and day: 29 checks). And start a measurement from the code that watches, in RAM: from a real flash BenchRF's loop began three bits late and
  failed good LED pulses. The emulator had passed it at no wait states, and gave the same wrong reading with 8 clocks added to each instruction: rehearse with a slow flash too.
  (HappyBFieldDay, 2026-12-25, `firmware/trial/`; both measured on one chip.) Topic: firmware, or verification.

- **Break a bus on purpose from inside the chip, prove that it is broken, and only then ask whether the firmware mended it.** A recovery that has never met its
  fault is untested: 4665 light frames on a real chip had not needed ours once. Three faults that an RP2350 can make on its own I2C pins, with no wire added:
  - a START without a STOP on the wires, while the pins stay the I2C block's: the pads' overrides (`gpio_set_outover` low, `gpio_set_oeover` high), SDA low, SCL low, SDA free, SCL free;
  - the same for the block alone, no wire moving: SDA's and SCL's function to SIO and back, SDA first both times;
  - a target that holds SDA: by hand, begin to read a register that is 0 and stop after two clocks.
  - The proof: three plain transfers that run into their time limit, or SDA read low. Then the firmware's own next transfer must mend it. On an RP2354A 24 breaks of 24
    were real and 24 were mended, for one failed transfer each. (HappyBFieldDay, 2026-12-25, `firmware/trial/`; measured on one chip.) Topic: firmware (rp2350), or verification.

- **Ask the schematic checker for a symbol that lies on another symbol: neither the netlist nor
  the ERC sees one.** The helper that ends every unwired pin took the pin's side from the
  library symbol. For a chip drawn mirrored (`mirror y`) left is right, so a pin's ground was
  drawn inside the chip's own body: connected, 0 ERC items, netlist the same as the model, and on
  the page the pin ended in nothing. Swap left and right for a mirrored part, and compare every
  symbol's box with every other's (0.6 mm of slack, `PWR_FLAG`s left out). The same check found a
  ground on the corner of each of six comparators. (ECP5-white-rabbit, 2026-12-29.) Topic:
  schematic, under "Symbols and IC drawing".

- **Lay a generated sheet out from measures, not from coordinates.** Seventeen sheets with typed
  places for headings and notes had to be moved by hand whenever a circuit grew. Now each section
  is a function of its corner. The first pass draws every circuit far from the others only to
  measure it; then the page's program tries every width and takes the page of least area
  between 1.3 and 1.75 times as wide as high; the second pass draws. A sheet is then a list: rows
  and columns of sections, each with its heading, its circuit and its boxes. Numbers in the boxes
  come from the design's own table, so a changed resistor changes the sentence.
  - The first version took the smallest A size that fitted. Pages came out half empty with small
    circuits, and the owner sent the same request again. Cut to its content (KiCad's paper
    "User") an A2 page became 425 x 352 mm, and at full view everything on it is larger.
  - Put the finished pages beside the example the owner named, at one scale, before saying "done".
    That showed what no check asks for: limits in large letters at each jack, and for each main
    part why it and not another.
  (ECP5-white-rabbit, `gen/page.py`, 2026-12-29.) Topic: schematic, under "Flow, sheets and
  wires".

- **Hold a box that says where a part stands against the board file, and count a budget from the
  model in the build.** Seventeen sheets, two readers who had not written them, 49 points, no wrong
  part or net. Three kinds not yet in the list:
  - where a part stands: a thermometer "beside the transceivers" was 39 mm from them, a series
    resistor "beside the FPGA" 32 mm: measure from pad to pad;
  - what the gateware does, told from the plan: "gives the edge a time" by a 21 ps carry chain
    where today's bitstream gives 2 ns. Say "today", and what is a later step;
  - a sum made before the circuit it adds up: the power budget said 16.8 W at most, 18.9 when
    counted from the model, and four files quoted four figures. It is now a step of the build:
    each part on a rail must be named by a row, and a file that quotes another total fails it.
  (ECP5-white-rabbit, `sim/power_budget.py`, 2026-12-29.) Topic: schematic, under the rule that a
  box states a fact that no netlist check tests.
