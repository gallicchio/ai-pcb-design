# The guide, by topic

One directory per topic. Each topic's `README.md` says when to read it, lists the few rules to
start with, and indexes every rule by its own opening words; the other files hold the rules in
full. [AGENTS.md](../AGENTS.md) says which topics to read at each stage of a board.

<!-- index:begin -->
| topic | read it when | files | rules | size | newest lesson |
|---|---|---|---|---|---|
| [agent-ops](agent-ops/README.md) | Read before starting any job that runs longer than a minute, before running several agents at once, and whenever a shell command surprises you. | 2 | 69 | 56 KB | 2026-12-31 |
| [analog](analog/README.md) | Read when the board measures or produces an accurate voltage or current. | 1 | 28 | 15 KB | 2026-12-30 |
| [bringup](bringup/README.md) | Read `design-for-bringup.md` while the schematic is still open, because it changes what goes on the board; read `bring-up-plans.md` when you write the plan and its table of tests, before the order; read `at-the-bench.md` before the board is powered. | 3 | 103 | 86 KB | 2026-12-31 |
| [build-system](build-system/README.md) | Read when setting up a board's repository and generators, and whenever a number or a file is about to exist in two places. | 2 | 88 | 64 KB | 2026-12-31 |
| [fast-digital](fast-digital/README.md) | Read when the board has edges faster than about a nanosecond, differential pairs, memories or an FPGA. | 1 | 60 | 31 KB | 2026-12-31 |
| [firmware](firmware/README.md) | Read when the board carries a microcontroller or an FPGA: before the pin map is fixed, and before the order. | 9 | 349 | 223 KB | 2026-12-31 |
| [kicad](kicad/README.md) | Read before scripting KiCad or trusting what its DRC, ERC or zone fill reports. The facts here are bound to a version (KiCad 10.0.x unless a rule says otherwise). `footprints-and-3d-models.md` is for footprints, 3D models and pictures made with Blender; `other-software.md` holds the quirks of tools that are neither KiCad nor a simulator. | 3 | 117 | 70 KB | 2026-12-31 |
| [manufacturing](manufacturing/README.md) | Read before making the JLCPCB package, and again before the order is placed. | 3 | 75 | 94 KB | 2026-12-31 |
| [mechanical](mechanical/README.md) | Read as soon as the board has a connector, a header, a cable, a mounting hole or a housing: at placement at the latest. | 2 | 64 | 56 KB | 2026-12-31 |
| [parts](parts/README.md) | Read when choosing any part or checking stock, and again on the day of the order. | 2 | 82 | 56 KB | 2026-12-31 |
| [placement](placement/README.md) | Read before the floorplan, and whenever a part moves. | 2 | 85 | 49 KB | 2026-12-31 |
| [planning](planning/README.md) | Read before the schematic: when writing the plan, choosing the architecture, or about to commit to a part. | 1 | 54 | 35 KB | 2026-12-31 |
| [power](power/README.md) | Read on every board, since every board has rails; closely when it carries amperes, heat, a battery, a heater or coils. | 5 | 159 | 117 KB | 2026-12-31 |
| [reviews](reviews/README.md) | Read before calling a design finished, and before setting up a round of reviews by other models. | 2 | 32 | 55 KB | 2026-12-31 |
| [rf](rf/README.md) | Read when any signal on the board is above about 100 MHz, or a millimetre of copper matters. | 6 | 221 | 140 KB | 2026-12-31 |
| [routing](routing/README.md) | Read before any copper is laid. The files follow the order of the work: stack-up, pours and fan-out; planned copper; the router and closure, with trials and diagnosis for a board that does not close; then tidy passes and checks. | 5 | 242 | 158 KB | 2026-12-31 |
| [schematic](schematic/README.md) | Read before drawing or generating a schematic, and before calling one done. | 2 | 80 | 64 KB | 2026-12-31 |
| [silkscreen](silkscreen/README.md) | Read before placing any text on the board, and again before release. | 1 | 70 | 39 KB | 2026-12-31 |
| [simulation](simulation/README.md) | Read before simulating anything, and before believing a simulation. | 4 | 211 | 114 KB | 2026-12-31 |
| [standards](standards/README.md) | Read when the board plugs into something a standard defines: FMC, SYZYGY, Pmod, a flight controller's GPS port. | 1 | 18 | 9 KB | 2026-12-30 |
| [teaching](teaching/README.md) | Read when the board is for students or for children. | 1 | 43 | 25 KB | 2026-12-29 |
| [verification](verification/README.md) | Read on every board. `gates.md` is the list every build runs, opening with the checks no board ships without; `writing-checks.md` is how to write a check that can fail; `planted-faults.md` is how to show that it does; `pin-audit-and-circuit-rules.md` holds pin audits, the rules on a circuit model and the rail resistance tool. | 4 | 157 | 103 KB | 2026-12-31 |
| [working](working/README.md) | Read `with-the-owner.md` at the start of any board for Jason Gallicchio: what he expects in the log, the questions file, commits and the hand-offs. Read `figures-and-documents.md` before you draw a figure or write a README or a page. An agent working for someone else can skim it as one owner's standing requests. | 2 | 60 | 47 KB | 2026-12-31 |
<!-- index:end -->
