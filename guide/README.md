# The guide, by topic

One directory per topic. Each topic's `README.md` says when to read it, lists the few rules to
start with, and indexes every rule by its own opening words; the other files hold the rules in
full. [AGENTS.md](../AGENTS.md) says which topics to read at each stage of a board.

<!-- index:begin -->
| topic | read it when | files | rules | size | newest lesson |
|---|---|---|---|---|---|
| [agent-ops](agent-ops/README.md) | Read before starting any job that runs longer than a minute, before running several agents at once, and whenever a shell command surprises you. | 1 | 36 | 23 KB | 2026-12-30 |
| [analog](analog/README.md) | Read when the board measures or produces an accurate voltage or current. | 1 | 26 | 14 KB | 2026-12-29 |
| [bringup](bringup/README.md) | Read `design-for-bringup.md` while the schematic is still open, because it changes what goes on the board; read `at-the-bench.md` before the board is powered. | 2 | 89 | 64 KB | 2026-12-30 |
| [build-system](build-system/README.md) | Read when setting up a board's repository and generators, and whenever a number or a file is about to exist in two places. | 1 | 81 | 48 KB | 2026-12-29 |
| [fast-digital](fast-digital/README.md) | Read when the board has edges faster than about a nanosecond, differential pairs, memories or an FPGA. | 1 | 56 | 28 KB | 2026-12-29 |
| [firmware](firmware/README.md) | Read when the board carries a microcontroller or an FPGA: before the pin map is fixed, and before the order. | 5 | 167 | 101 KB | 2026-12-29 |
| [kicad](kicad/README.md) | Read before scripting KiCad or trusting what its DRC, ERC or zone fill reports. The facts here are bound to a version (KiCad 10.0.x unless a rule says otherwise). `other-software.md` holds the quirks of tools that are neither KiCad nor a simulator. | 2 | 92 | 52 KB | 2026-12-29 |
| [manufacturing](manufacturing/README.md) | Read before making the JLCPCB package, and again before the order is placed. | 2 | 71 | 86 KB | 2026-12-29 |
| [mechanical](mechanical/README.md) | Read as soon as the board has a connector, a header, a cable, a mounting hole or a housing: at placement at the latest. | 1 | 52 | 44 KB | 2026-12-29 |
| [parts](parts/README.md) | Read when choosing any part or checking stock, and again on the day of the order. | 1 | 68 | 45 KB | 2026-12-30 |
| [placement](placement/README.md) | Read before the floorplan, and whenever a part moves. | 1 | 80 | 45 KB | 2026-12-26 |
| [planning](planning/README.md) | Read before the schematic: when writing the plan, choosing the architecture, or about to commit to a part. | 1 | 43 | 28 KB | 2026-12-29 |
| [power](power/README.md) | Read on every board, since every board has rails; closely when it carries amperes, heat, a battery, a heater or coils. | 4 | 127 | 82 KB | 2026-12-29 |
| [reviews](reviews/README.md) | Read before calling a design finished, and before setting up a round of reviews by other models. | 1 | 28 | 48 KB | 2026-12-29 |
| [rf](rf/README.md) | Read when any signal on the board is above about 100 MHz, or a millimetre of copper matters. | 3 | 172 | 110 KB | 2026-12-30 |
| [routing](routing/README.md) | Read before any copper is laid. The files follow the order of the work: stack-up, pours and fan-out; planned copper; the router and closure; then tidy passes and checks. | 4 | 233 | 144 KB | 2026-12-29 |
| [schematic](schematic/README.md) | Read before drawing or generating a schematic, and before calling one done. | 2 | 68 | 50 KB | 2026-12-29 |
| [silkscreen](silkscreen/README.md) | Read before placing any text on the board, and again before release. | 1 | 65 | 36 KB | 2026-12-29 |
| [simulation](simulation/README.md) | Read before simulating anything, and before believing a simulation. | 2 | 184 | 86 KB | 2026-12-30 |
| [standards](standards/README.md) | Read when the board plugs into something a standard defines: FMC, SYZYGY, Pmod, a flight controller's GPS port. | 1 | 18 | 8 KB | 2026-12-22 |
| [teaching](teaching/README.md) | Read when the board is for students or for children. | 1 | 43 | 25 KB | 2026-12-29 |
| [verification](verification/README.md) | Read on every board. `gates.md` is the list every build runs, opening with the checks no board ships without; `writing-checks.md` is how to write a check that can fail. | 2 | 137 | 76 KB | 2026-12-29 |
| [working](working/README.md) | Read at the start of any board for Jason Gallicchio: what he expects in the log, the questions file, commits, the README and the hand-offs. An agent working for someone else can skim it as one owner's standing requests. | 1 | 42 | 23 KB | 2026-12-30 |
<!-- index:end -->
