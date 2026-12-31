# ai-pcb-design: start here

Lessons from about twenty printed circuit boards that coding agents designed with Jason
Gallicchio: what the owner had to ask for, and what a fab, a placement preview, a reviewer, a
check, a simulation or the bench found. About 1,500 rules, 750 KB. **Do not read it all.**
This page says what to read, and when.

## How it is laid out

- **`guide/<topic>/README.md`** says when to read the topic, lists up to ten rules to start
  with, and indexes every rule of the topic by its own opening words. About 2,000 to 5,000
  tokens each.
- **`guide/<topic>/<file>.md`** holds the rules in full: the reason, the numbers, the board
  and date that taught each one, and how it is checked. About 2,000 to 11,000 tokens a file.
- [guide/README.md](guide/README.md) lists the 23 topics with their sizes.

Three ways to use it:

1. **Starting a stage of a board** (the table below): read the topic's README, then its rule
   files in full. That is the price of not repeating a mistake that has already cost a board.
2. **Looking for one thing:** `grep -rn -i "<word>" guide/`, or scan the topic's index and
   open the file at that heading.
3. **Finishing a stage:** go down the topic's index as a checklist.

## What to read at each stage

| stage | read |
|---|---|
| First session on a board | [working](guide/working/README.md) (what this owner expects), [agent-ops](guide/agent-ops/README.md), [planning](guide/planning/README.md), [build-system](guide/build-system/README.md), and [verification/gates.md](guide/verification/gates.md) so that you know what "done" will mean |
| Choosing parts | [parts](guide/parts/README.md), [power](guide/power/README.md) |
| Schematic | [schematic](guide/schematic/README.md), [bringup/design-for-bringup.md](guide/bringup/design-for-bringup.md), [standards](guide/standards/README.md) if a connector follows one, [firmware](guide/firmware/README.md) if there is a processor or an FPGA |
| Drawing, fetching or copying a footprint | [parts: codes, packages and footprints](guide/parts/sourcing-and-choosing.md#codes-ratings-packages-and-footprints), [mechanical: connector drawings](guide/mechanical/mechanical.md#connector-drawings-and-footprints). Then run [tools/lands](tools/lands/README.md) on the new footprint, before the part is placed |
| Placement | [placement](guide/placement/README.md), [mechanical](guide/mechanical/README.md) |
| Routing | [routing](guide/routing/README.md) (five files, in the order of the work), [kicad](guide/kicad/README.md). Before writing or extending a router, look at [KiCadRoutingTools](guide/routing/router-and-closure.md#maze-router-and-rip-up) |
| Silkscreen | [silkscreen](guide/silkscreen/README.md) |
| Any simulation | [simulation](guide/simulation/README.md) |
| Before calling anything done | [verification](guide/verification/README.md), then [reviews](guide/reviews/README.md) |
| The fab package and the order | [manufacturing](guide/manufacturing/README.md), and [parts](guide/parts/README.md) again for stock |
| Figures, the README, a board's pages | [working/figures-and-documents.md](guide/working/figures-and-documents.md) |
| The bring-up plan, before the order | [bringup/bring-up-plans.md](guide/bringup/bring-up-plans.md) |
| Boards on the bench | [bringup/at-the-bench.md](guide/bringup/at-the-bench.md) |

Read these with the schematic and the layout when the board has them:
[rf](guide/rf/README.md) (above about 100 MHz),
[fast-digital](guide/fast-digital/README.md) (fast edges, pairs, memories, FPGAs),
[analog](guide/analog/README.md) (accurate voltages and currents),
[power](guide/power/README.md) (amperes, heat, heaters, coils),
[teaching](guide/teaching/README.md) (boards for students or children).

## On every board

These have each cost a dead board, a stopped order or a lost week. Each links to the rule.

- **Every power pin of every IC, by voltage; every pair's polarity, connector to chip; every
  standard connector against the standard's drawing, from the placed pads.** Scripts that fail
  the build, from tables transcribed from the data sheets. Parts marked do-not-fit are checked
  both fitted and not. [verification/gates.md](guide/verification/gates.md#checks-no-board-ships-without)
- **Every footprint is compared with the part that will stand on it, none passed over.** Checks against JLCPCB's drawings skip what JLCPCB does not
  list; lay those parts' own terminals on the pads. `tools/lands/check_lands.py` fails each footprint that nothing has compared.
  [verification/gates.md](guide/verification/gates.md#checks-no-board-ships-without)
- **A claim of "checked" names the script and its output file.** A schematic note, a comment
  or a review brief saying "verified" is not evidence. [verification/gates.md](guide/verification/gates.md#checks-no-board-ships-without)
- **A check that measures nothing must fail, not pass; so must one that skips an item without saying which.** Every gate is proved once by
  planting the fault it exists to catch. [verification/writing-checks.md](guide/verification/writing-checks.md#checks-that-can-fail)
- **Read the data sheet of every chosen part before designing its block,** and expect it to
  change the choice. A part remembered is a part not read. [planning](guide/planning/before-the-schematic.md#reading-every-data-sheet)
- **One place for every parameter, all paths relative, one command rebuilds everything.**
  [build-system](guide/build-system/generators-and-build.md#one-source-of-truth-per-fact)
- **Plan every fine-pitch chip's fan-out; never leave it to the router.**
  [routing](guide/routing/stackup-pours-and-fanout.md#fine-pitch-fan-out)
- **Check every part's rotation by laying JLCPCB's own drawing over your pads, back side
  included, before paying.** [manufacturing](guide/manufacturing/cpl-rotations-and-preview.md#rotation-predictions-and-preview-checks)
- **The order notes follow JLCPCB's form line by line, every remark one line of at most 200 characters,**
  and `tools/order_form/check_order_notes.py` stops a release that does not. [manufacturing](guide/manufacturing/order-form-and-release.md#order-form-options)
- **The impedance table says what the copper is:** width, gap and stack-up, measured by `tools/impedance/check_impedance_table.py`.
  [fast-digital](guide/fast-digital/fast-digital.md), [manufacturing](guide/manufacturing/order-form-and-release.md#order-form-options)
- **DRC with zero errors and zero unconnected, on the filled file that ships.**
  [verification/gates.md](guide/verification/gates.md#the-numbered-gates-1-to-33)
- **Firmware is part of the design:** written and building before the board is ordered.
  [firmware](guide/firmware/firmware-and-gateware.md#firmware-before-ordering)
- **Bring the board up on a PC before it has power:** every bench step rehearsed against a
  simulated board. [bringup](guide/bringup/design-for-bringup.md#the-simulated-bench)

## On the shared workstation

- **Never stop a process by a name or a pattern (`pkill`, `killall`, `kill $(pgrep ...)`):** it
  takes other sessions' jobs with it. Stop what you started, by the handle you kept, and put
  that sentence into every sub-agent's brief.
  [agent-ops](guide/agent-ops/jobs-and-sessions.md#background-jobs-and-pids). A hook refuses
  such a command before it runs: [tools/claude_hooks](tools/claude_hooks/no_kill_by_pattern.py).

## How to take a rule

Each rule records something that happened, and gives its reason, its evidence and its date so
that you can judge it. None is a mandate. Some are marked as general practice from a book, or
as not yet tried on a board; version-bound facts name the version (KiCad 10.0.x, openEMS
0.37, JLCPCB's pages as of late 2026). If you can do better, or know something newer, do
that, **and change the rule in the same session** so the next agent starts from there:
[MAINTAINING.md](MAINTAINING.md).

**Weigh a rule by what it records.** Where it records a fault or physics (a dead port, a stopped
order, a hot via), break it only with evidence that its reason does not apply. Where it records
what the owner prefers, it is a strong default, not a law. Break it when the board is very tight,
or when squeezing out the last bit of performance or the last penny of cost; write the reason in
the board's log and tell him. He has named these as preferences (2026-12-22): SMA or MMCX over
U.FL, SMA jacks spaced for a torque wrench, a jack at every test point, JLCPCB soldering
everything, and every header pin labelled beside itself.

**Paths.** `guide/...` and `tools/pin_audit/...` are here. Any other path or list in a rule
(`tools/x.py`, `gen/...`, `REVB 14`) is in the repository of the board the rule cites. Many boards
began in a shared private repository, OpticsPCBs, and now have their own; read
`OpticsPCBs/<board>/...` as `<board>/...`.

Citations such as "(ECP5 P31)" or "(GPSDO r29)" name the board and the prompt or round in its
log that taught the lesson; [boards/README.md](boards/README.md) lists the boards and the short names.
"(Rosenberg)" is Hans Rosenberg's *Electronic Product Development Checklist*, version 5 (2025).

## When this board teaches you something

Record it at once, in the topic a reader would be in when they need it:
[MAINTAINING.md](MAINTAINING.md) says how. If you are in the middle of something, put it in
[INBOX.md](INBOX.md) and file it at the next pause.

## Also here

- [tools/README.md](tools/README.md): scripts that worked on these boards (generators, checks,
  release, simulation, bring-up benches), with a pointer to the best copy of each. Copy and
  adapt them, or write better ones.
- [boards/README.md](boards/README.md): the boards, how far each got, and what each is the best
  example of.
- [LEGACY.md](LEGACY.md): where each section of the old single file, `CLAUDE_PCB.md`, went.
  Board repositories still cite it by section number.
- If a `private/` directory is present, read `private/README.md` next: it holds what could not
  be published.
