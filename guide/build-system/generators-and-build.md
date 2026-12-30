# Generators, sources of truth and the build

Boards here are generated: Python writes the KiCad files and one command rebuilds everything.

## Reproducible one-command build

- **Every generator is a step of the one build command: `grep` the build script for each script in `gen/`.** A footprint generator
  had been run by hand once and `build.py` never called it. An edit to it (paste off 120 pads) left the library and the board as they
  were, and the build passed. It was caught only because the board's diff was read and showed no pad changed, after a route of 27
  minutes. (BenchRF, 2026-12-24)
- **One command makes everything:** schematic, PCB, checks, manufacturing files,
  renders, documents and cost estimate. `--clean` removes exactly what it generates, so
  it is obvious what lives in git (Lorenz P1, P2).
- **Reproducible from a fresh clone** on another machine (Lorenz P2, P7):
  - Vendor every symbol, footprint and 3D model the board uses into the project's own
    library. A fresh KiCad AppImage has an empty `~/.local/share/kicad/10.0/symbols`.
  - Relative paths only (Icepi P15): the next rule.
  - The KiCad AppImage path comes from an environment variable with a default.
- **All paths are relative** (Jason, 2026-10-06: "In general, *all* paths should be
  relative"). Nothing committed may name a place on one machine: no `/home/<user>/`,
  `/Users/`, `/tmp/` or mount point.
  - Inside a repository, a path is relative to the file that holds it or to the
    project: `os.path.dirname(__file__)` in scripts, `${KIPRJMOD}` in KiCad's library
    tables and 3D model paths, `${workspaceFolder}` in editor settings, plain relative
    links in documents.
  - A tool outside the repository (KiCad, oss-cad-suite, a bench library) comes from
    `PATH` or one environment variable, whose default may be under `~`. One module
    finds it for every script (GPiBridge's `tools/kienv.py`).
  - Scratch files go in a gitignored build directory inside the project, or come from
    `tempfile`; never a fixed name in `/tmp`.
  - Generated files count. A KiCad netlist records its schematic's absolute path in
    `(source …)`, and plotting from the GUI stores the output directory in
    `.kicad_pcb` (`outputdirectory`) and `.kicad_pro` (`last_paths`). Rewrite them
    as relative in the step that writes them. CMake build directories, compiled host
    tests and KiCad's `fp-info-cache` stay out of git.
  - Before every commit: `git grep -I -n -E '/home/|/Users/|/tmp/|/mnt/'`, and with
    `-a` instead of `-I` for the binary files (STEP, PDF, PNG, executables).
  - Audit on 2026-10-06: about 100 committed files in the older projects broke it.
    - Library tables and 3D model paths into three other people's home directories
      (`/home/<user>`, `/Users/<user>`): SyzygyRadioDrivers, PMOD_direct_to_SMA, VerifierPCB, Photodiode
      amplifiers, STM32. Those boards open without their libraries and models anywhere
      else.
    - Netlists with an absolute `(source …)`: ECP5, GPSDO, IcepiZeroADCDAC,
      SyzygyRadioDrivers' review, and the old Windows ones (`C:\Users\<user>\…`).
    - Icepi's inherited plot directory, `/home/<user>/…`.
    - Scripts reading data or scratch files from outside the repository:
      SyzygyRadioDrivers' `SMABridgeTestAnalysis/`.
    - About 30 scripts name tools under `~`, many with no environment override
      (ECP5's `gen/gen.py`, `gen/kisch.py`, `tools/kisym.py`; GPSDO's `gen/kigen.py`).
    - The root `.gitconfig`'s diff driver in someone's `/home/<user>/.venv`.
    - Caches committed by mistake: `fp-info-cache`, `temp-freerouting.dsn`, STM32Cube's
      `.mxproject`.
- **A stage refuses an input whose own check failed.** The drawing's comparison with the model failed and said so, but the commands were chained by hand through
  `| tail -4`, which hides both the exit code and the reason, and the router spent half an hour on a netlist with two nets joined. The board's
  generator now compares the netlist with the model itself, in under a second, and stops; and the finished board's pads are held against the model
  too (BenchPower `gen/board.py`, `tools/check_board.py nets`, 2026-12-23). In a chain typed by hand: `set -e -o pipefail`.
  **A filter on a finished log hides as much:** the last three lines of a run in eight parts showed three that had passed and not the two that had failed,
  and the owner was told it was clean. Print every command's exit code, and search for the bad words, not for the good ones.
- **A stage that reads another stage's output must make it if it is missing**: the sim ran
  before the schematic and read `out/*.net`, which is not committed, so a fresh clone fell
  back to the committed results with a misleading message. (PID motor board)
- **"Laid by the same generator code" does not mean "the same copper" as a board that went through reworks.**
  - On the pod's RC3, today's generator matched the released board's last code tree in every planned-copper function.
  - Yet its planned board lacked 184 items of the released board's copper in the EM-verified boxes. They were fan-out
    stubs re-routed in reworks, legs tuned by the post-pass, ground vias moved by the return-via join, and items shifted
    0.05-0.08 mm.
  - Check a planned-only board one way, its items inside the routed board, box by box (DroneChirp-TXR
    tools/rc3/plan_in.py). A two-way diff lists every routed net.
  - Prove kept copper on the finished boards, and send every box that changed to the EM owner.
- **With git worktrees, what git ignores goes stale in the main checkout.** The builds ran in a second worktree and only the commits were merged, so the main checkout kept a draft order a day old, from before
  two switches were added, with the right file names, in the folder that the shared parts list points at. Nothing reports it: `git status` is clean in both. Let the release copy its package to the one place the
  documents name, or write the commit into the package and have the reader compare it. (a private radar receiver board, 2026-12-26)
- **When agents build from their own copies of the generator, rebuild the release board from the repo itself before
  calling it reproducible.** On DroneChirp RC3 the release board came from an agent's gen copy. The repo's gen/
  lacked that board's plan data and three hunks that had been ruled but never installed; only a test build from
  the repo, compared item by item against the release plan, showed it. List every file where the copy and the repo
  differ, with md5s, and rebuild from the repo plus the flags list before release.
- **Moving a jack moves what was behind it.**  The back's QR code, the board's long back wires (the Pmod lines), the
  gutter labels of the tiles above and below, and a neighbour's ground symbol all met the moved jacks.  Each was
  caught by a check (the QR-over-hole check, DRC's silk rules), so run the full build after every tile, not at the
  end. (AMOD-P and AMOD-A, 2026-10-25)
- **The pcb stage reads the tiles' JSON written by the sch stage.**  An edit to a board module followed by `--stage
  pcb` alone silently builds the old silk: run `--stage sch --stage pcb`. (AMOD and RF-MOD, 2026-10-28)
- **The settings a shipped board was built with are the generator's defaults, or they are in a tracked file.**
  Every CostasLink-FMC board for a day had been built with four environment settings (no annealing, the negotiated
  router, the latency nets first, a time budget) written only in the trial log under `build/`, which git ignores.
  The generator run plain placed 334 of 690 parts elsewhere. Found only because a new silkscreen step was tested
  by rebuilding the board; the test to keep: run the generator with nothing set and compare the placement with
  the shipped board's, part for part. (CostasLink-FMC, 2026-11-27)
  The same for the schematic: a pod's generator run plain still drew the circuit two releases old over `hardware/`, because
  the newer revisions had been drawn with an argument into folders of their own. It was found before a redraw, by running it in a copy
  and comparing netlists. When a revision is adopted, make it the default and have the generator refuse the others. (DroneChirp-TXR, 2026-12-29)
- **After a change in a generator, compare the output with the last commit, form by form, without the identities.** Paste was taken off a hand-soldered jack in the footprint's
  source, everything was rebuilt, every check passed, and the board still had the paste: the library was written by a step that nobody had run. A comparison that said "nothing
  gone, nothing new" showed it. Let the board build write its own library first. And look at the paste layer of every part that is soldered later by hand: domes of
  solder keep an edge jack off the board. (RabbitEars, 2026-12-24.)
- **A file the generators read is made by the build, not by a tool somebody ran once.** Two cases in one change of one
  resistor. The placement read a table of footprint sizes written by a separate tool; the first 0603 resistor on the board
  was not in it and the build stopped with a KeyError three steps later. And the table of JLCPCB codes for passives was
  filled by a tool that reads the built model, so the order was build, pick, build again: the release, made between the
  second and third, found a capacitor "without a code" that had one. A build step for each table, placed before its first
  reader; and when a tool reads the build's output to write the build's input, say so at its top.
  (DroneSAR-C, `head/build.py`, 2026-12-24)

## One source of truth per fact

- **One source of truth per fact**, and everything else derived from it:
  - pin assignments drive the schematic, the firmware constraints and the pinout
    document (Icepi P7, GPSDO P29);
  - part numbers live in one parts table;
  - the revision and date live in one place, and the silkscreen reads them;
  - placement drives the silkscreen labels that belong to parts (GPSDO r29: hand-placed
    "H"/"T" markers drifted away from their heaters).
- **One place for every parameter and every computed passive** (Jason, 2026-10-12: "Is
  the source of truth for the schematic, PCB, and simulations duplicated or all in one place
  (one place for each parameter or passive value)? If that source of truth is changed, does
  everything downstream get updated and remade? If there are hard coded things that cannot be
  traced to a single initial source of truth (often in markdown documentation), check that
  they are at least up to date."). Ask it of every board before an order, and do what follows.
  - **A value the arithmetic chooses is written once**, in the design script (CostasLink's
    `sim/budget.py`). The schematic generator gets it through a lookup to the parts table's
    nearest stocked value, which asserts the match (`gen/levels.py`: `res_key`, `cap_key`,
    `VAL`). Every note that quotes it is formatted from the same results. A passive may be
    typed into a generator only when nothing else uses its value: a decoupling capacitor, a
    pull-up. A resistor that also enters a latency sum or a trim's reach is a parameter.
  - **Run-time code gets the board's numbers from a generated module** (CostasLink's
    `gateware/board_constants.py`, written by the build from the budget). The driver and the
    register scripts import it, because they travel to the target without `build/`. A test
    fails when the module differs from the build. A constant copied by hand into a driver
    goes stale silently. The driver's `A_REG_V` had been the 10 m case's level, not the
    regulated one: 0.1 dB.
  - **Changing the source remakes everything downstream in one command**: the netlist, the
    board, the gateware includes, every analysis and its plots, the block diagrams. Any study
    a document quotes is a build step. A study left out of the build breaks unnoticed:
    CostasLink's `sim/wifi_channels.py` had crashed since its last edit. Only the network
    steps (release, cost) stay manual, and the build says so.
  - **Hand-written documents are checked, not trusted.** Every number a document quotes from
    the build has a claim in a docs step (`tools/doc_check.py`): a pattern, the files, the
    value it must read now. A claim that no longer matches anywhere fails too, so rewording a
    sentence cannot drop its check silently. Chat logs, review rounds and changelog rows are
    history and are not checked. Mark a past number as past in the text ("build 17 had …").
  - **Evaluate the design as fitted, not as computed.** Run the design arithmetic again with the
    stocked values the schematic draws, in the same script, and assert the result.
    - CostasLink's Costas loop was designed for 3000 Hz, ζ 0.707; the fitted 10 k makes it
      2916 Hz, ζ 0.687.
    - The budget had printed an "E24" 9.1 k that the board never had.
    - Its block diagram quoted the computed values, with a 2 % overshoot. A phase step's real
      overshoot with the PI's zero is 21 %.
  - **Then grep for the old number.** "If I change this, what still says the old value?" Two
    auditors (subagents, one per document group) checked every number in CostasLink's documents
    against the JSON (Prompt 30). The audit found:
    - 23 computed or shared passive values typed into five sheet generators. They were
      consistent, but nothing tied them to the budget.
    - A sheet note giving the log amp's input noise as 0.8 mV. That is the demodulator's input
      noise; the right figure is 2.3 mV, 9 dB more.
    - The driver's hand copies of the gains, levels and noise bandwidths. Its bring-up check also
      left out the I2C part added two prompts before.
    - The latency and its halves quoted in nine places as they were before build 18's 33 Ω made
      them 23.5 ns (8.5 + 15.0).
    - The supply current, in five documents, a revision behind. The budget also counted six
      comparators where the board has eight.
    - About 80 more stale figures in the plan: the noise floors, the isolation table, the ranges
      and the header pins.
    - Figures that no script computes at all, such as section 19's passive knobs. A figure no
      script produces is a figure nobody can update: write the script.
- **Number the probe points by name, never by the order they were drawn** (op-amp board, 2026-10-24).
  A `testpoint()` helper that hands out TP1, TP2, ... as it is called renumbers every later loop when
  one is inserted earlier on the sheet, and the board generator, whose wires name "TP6", then
  connects six loops to the wrong nets and shorts half the board. Keep one `TP_NUMBER = {"IN-": 1,
  "IN+": 2, ...}` table and have the helper refuse a name it does not know.

**When a decision moves a part, a load or a rail, every reader of the budget moves with it** (DroneChirp-TXR, 2026-12-09)

- **One budget file has many readers.** DroneChirp's `sim/budget.py` writes `build/budget.json`, which the schematic's
  notes, the PI cases, the document check and the power-path model read, and the firmware's documents quote. Decisions made a
  part DNP, moved loads to other rails and put a heater group on 3.3 V; the budget was not rerun, and for eight days
  every one of those readers quoted the old board. After any decision that changes parts, values or rails, rerun the
  budget in the same step and grep its JSON's name across gen/, sim/, tools/ and firmware/. (DroneChirp-TXR, 2026-12-09)
- **Keep the old board's block beside the new one** (`power` and `power_rc21`) and make each reader choose its board
  explicitly. Otherwise rerunning the budget silently changes the old board's gates: here a waived rail on the old
  board became a pass because the new board's DNP part drew nothing. (DroneChirp-TXR, 2026-12-09)
- **Loads declared outside the PCB follow the budget too:** the SYZYGY DNA's maximum 3.3 V load stayed at the old
  board's 750 mA after the new board's 3.3 V draw grew to 1.45 A. (DroneChirp-TXR, 2026-12-09)
- **A simulation run "just to check" can overwrite the output the documents cite** when its default is to write.
  Copy the shared output aside first, or give it a scratch output path. (DroneChirp-TXR, 2026-12-09)
- **A table the board's Python and the schematic's Python share must import nothing.** placement.py imported the band
  sheet's module, which imported levels.py, which imported sim/filters.py and numpy. KiCad's own Python has no numpy,
  and the board build died. Put shared tables in a module with no imports (gen/bank.py). (DroneChirp-TXR, 2026-11-22)
- **A `try: ... except Exception` does not catch SystemExit.** placement.py's guarded `from parts import PARTS` killed
  the board build in KiCad's Python, because parts.py raises SystemExit when it can't import numpy. The fix is the
  one DroneChirp-TXR's design gave (2026-11-22; `guide/build-system/`, "One source of truth per fact"): put the table the board needs in a module with no imports (gen/bank.py INLINE_PARTS). (DroneChirp-TXR rev B, 2026-11-23)

## The circuit as a model, the schematic as a view

Jason, on the method: "pick techniques that are most appropriate and only fall back on the others' techniques if you
find that they are better than what you would have come up with." What was chosen, and what a day of it showed.
The board's own account is its `docs/METHOD.md`. (CostasLink-FMC, 2026-11-25)

- **Make the circuit a typed model before anything is drawn.** Each part's pins carry their kind, their supply and
  their limits from the data sheet; blocks are functions that connect pins by name. The netlist, the power tree, the
  bill of materials and the drawn sheets all come from it. On the earlier boards the drawing was the source, so a
  drawing slip was a circuit fault and every check ran on a list someone kept by hand. (CostasLink-FMC, 2026-11-25)
- **Declare every loose end, with who will take it.** A net that leaves a block for one not yet in the model is
  entered as "expected by ..." and reported as waiting. Anything alone on a net without such a line is an error. The
  loads of blocks not yet modelled are entered the same way, so the power tree means something from the first day. (CostasLink-FMC, 2026-11-25)

## Part definitions from data sheets

- **A part definition is a transcription with a line cited for every value, checked by program.** Each value quotes
  the words of the line it came from in the data sheet's text (`pdftotext -layout`), and a script fails any quotation
  that is not on that line. "Not stated" is a value: it is what tells the designer a pin's behaviour with its
  supply off is unknown. A `traps` list in each definition carried most of the day's design changes. (CostasLink-FMC, 2026-11-25)
- **A definition is for one orderable part number.** One data sheet covers variants whose pins and limits differ: an
  eFuse family whose pins 2 to 4 change with a digit, a switch whose clamp voltage is another digit, a converter
  whose letter changes its mode, a modulator in two bias versions, an amplifier whose pin table is for its other
  package and whose own numbering is only in a drawing. Three of today's definitions were of the survey's variant,
  not the chosen one. (CostasLink-FMC, 2026-11-25)
- **When two tables of one data sheet disagree, record both with their lines.** Today: a demodulator's output
  common mode (3.8 V in one table, 3.2 V in another); an ADC's strap levels (two tables, two supplies); a gate
  whose table swaps two pins' descriptions. (And one omission: a comparator whose single version has no
  thermal-pad row at all.) Then design so that neither reading matters, or put the measurement on the list. (CostasLink-FMC, 2026-11-25)
- **Reading agents: give them the schema, a checker and one worked example, and nothing to decide.** A second reader
  is told not to open the first reader's files. Each reading of two dozen data sheets cost about 300,000 tokens.
  Read an agent's list of traps before its tables: the first three traps of one report contradicted the brief. (CostasLink-FMC, 2026-11-25)

## Generator structure and hygiene

- **Choose the sheet and the board's place on it before the first route, and write page, origin and title block from
  one generator constant** (gen/board_info.SHEET on the pod). (KiCad 10, DroneChirp-TXR, 2026-12-01)
  - **Jason wants the sheet to hug the board** ("the correct size"), not the smallest standard one: on A4 the pod
    filled a third of the page. Use a User page by one rule (tools/board_frame.hug_sheet, `translate_board.py --hug`):
    - as wide as the wider of the whole drawing and the title block, plus the frame and 2 mm of air each side, with
      the drawing centred;
    - as high as the frame, 2 mm, the drawing, 3 mm, the title block and the frame, so the title block sits below
      the board;
    - each rounded up to 5 mm, the outline's corner on a whole millimetre. The pod: 140 x 225 mm, corner (30, 15).
  - Measure the whole drawing, not the outline: the pod's edge SMAs reach 6.2 mm past it.
  - KiCad's default sheet has 10 mm margins, the frame's inner line 12 mm from the paper's edge, and a title block in
    the bottom-right 110 x 34 mm.
  - A generator needs the page and origin before it has a board, so the constant holds the rule's numbers. Check them
    against the rule on the finished board (`translate_board.py --check`, in pcb_check).
- **Every tool must ask the file where its board is.** The pod had `O = 25.0` in eight scripts, page windows typed
  into the EM models, and one generator constant, all agreeing by accident. One module now does it
  (tools/board_frame.py) (KiCad 10, DroneChirp-TXR, 2026-12-01):
  - a tool that reads the board's text gets the tree with every page position in one fixed "design" frame;
  - a tool that uses pcbnew gets a fresh load of a design-frame copy, and saves back onto the file's own page;
  - the generator's own modules place by its constant, so they refuse a board that isn't there.
  - Shift at the parse, before any arithmetic, and round to the file's 1e-6 mm. Then the moved board loads with the
    same floats, bit for bit, and an EM model's geometry XML is byte-identical before and after.
- **A cache keyed on a file's size and mtime must also record what its numbers mean.** When the reader changed from
  page positions to the design frame, a cache written by an older copy of the reader would have been read in the wrong
  frame. The new reader refuses a moved board's cache unless it carries the new key. (KiCad 10, DroneChirp-TXR, 2026-12-01; two more in DroneSAR, 2026-12-28: kept images that did not say with what isolation they were made)
- **A pad table keyed by pad number loses pads.** A vertical SMA jack's four legs are all pad "2";
  a USB-C's four shell pads are all "SH".  Keyed by (ref, number) they collapse to one, and a router
  or a silk clipper that reads that table puts vias and silk on the three it cannot see.  Keep
  every pad in a list for obstacles and the (ref, number) map only for wire ends. (AMOD-P and AMOD-A, 2026-10-25)
- **One hand-laid geometry per circuit kind, reused with an offset.** The non-inverting op-amp
  stage was laid once (`opa_tile`) and used by five tiles; a double tile uses it with x + 21.5.
  The hours go into the first instance; the rest are free and DRC-clean. (AMOD-P and AMOD-A, 2026-10-25)
- **A tile's local net names share a namespace with its helpers'.**  The power header names its FET's gate `G`; a
  laser driver's own gate net, also `G`, merged with it.  The merge is legal, so ERC and the netlist check were silent;
  DRC found it only as one unconnected pad.  Give FET nodes distinctive names (`GQ`, `SQ`), and grep a helper's nets
  before reusing a short name. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Run the stage that consumes your edit.**  The panels' text reached the board through the tiles' JSON, written by the
  schematic stage; rebuilding only the board stage drew the old text, and a debugging round went to a placement bug that
  was not there. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **Pass every width.**  A ground stub that defaults to "the tile's first wire" took a 1 mm motor rail's width on two
  tiles and shorted the pads beside it.  A default borrowed from elsewhere is a bug waiting for the first wide wire. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Write the final expression, not a placeholder.**  `X if False else Y` left in while iterating reads as logic and is
  dead code; write Y, or a TODO the build fails on. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **A generator that checks itself against the thermal model catches a stale layout.** firmware/tools/heater_design.py
  refuses to emit gains unless its model reproduces the layout study's group powers. When the zone moved 3 mm after
  the study, `make check-gen` failed (0.875 W against 1.041 W) instead of shipping gains for a board that no longer
  existed. (DroneChirp-TXR, 2026-11-22)
- **Match a footprint by more than a word in its name.** `"SMA" in footprint` matched the DO-214AC diode (`D_SMA`) as
  well as the jacks; the launch code cut a 4 mm antipad through every inner layer under a power diode. Found only
  because a capacitor beside it could not be routed. (CostasLink-FMC, 2026-11-27)
- **A pass vendored from another board: check each of its functions is called.** The pass that puts a ground via in
  a fill island holding a pad had come with the tidy code and was never called here. (CostasLink-FMC, 2026-11-27)
- **A consumer's fallback hides a producer's missing key** (same day). The latency-path tool added each transmit
  pair's delay through to the divider after it had already written its JSON, so the key never reached the file. The
  README's trajectory figure read that file and fell back, silently, to each pair's delay to its array. Its text
  quoted the tool's printed figures, which were right. Write a tool's output last. Have a consumer say when it falls
  back, or fail if the key it was written for is missing. (CostasLink-FMC rev B, 2026-12-09)

## Determinism

- **Gerber and drill files carry the time they were plotted**, so a rebuild never gives the
  same zip. Stamp the design date over `TF.CreationDate`, the job file's `CreationDate` and
  the header comments, and give the zip entries a fixed date (GPS adapters'
  `mfg/make_release.py`); then an unchanged board makes the same bytes.
- **Hash every UUID the generator writes.**  The schematic's rectangles wrote their key
  ("box/fuse") as the UUID; `kicad-cli sch upgrade` replaced the invalid strings with random
  ones, so the sheet changed on every build.  `uid(key)` (uuid5) everywhere. (PID motor board)
- **KiCad gives new items random UUIDs, so a script that picks among items by UUID (e.g. the first DRC marker's item)
  is not repeatable: a rerun of the same step on the same input can give different copper.** Seed the generator
  (pcbnew.KIID.SeedGenerator, PYTHONHASHSEED=0) for any reproduction test, and prefer a geometric order (position,
  layer) over UUID order in the script itself. Judge reruns by item comparison, not file md5. (KiCad 10, DroneChirp RC3)
- **Check that a generator change touched only what it meant to by comparing boards as sets of items, not by line
  diff.** Two builds of the same DroneChirp ECP5 planned board, from the same code and seed, wrote the same 14,080
  items in a different order: a line diff showed ~2,500 moved lines. Split the .kicad_pcb into its top-level
  items, blank every UUID and date, and compare the two multisets. A one-area change then shows as exactly that
  area (2 zones only on one side), and a true no-op shows as nothing. Build a control from the same code as well,
  so the comparison isolates the change.
- **A clean-up that runs only under a one-off flag must run at every build.** A flag let old routes survive a small
  change of placement: under it the generator dropped each planned ground via that now stood on a kept track, and
  stored the new fingerprint with the routes. The next plain build found the fingerprint right, skipped the
  clean-up, and wrote one ground via on a signal's track. KiCad gave the via the track's net, so no short and no
  error: the only trace was one "via dangling" warning, and a board file that no longer matched the committed one.
  Make such a step unconditional (it does nothing on a clean board), build once without any flag before committing a
  board made with one, and let the build fail on dangling copper, not only on errors. (a private radar receiver
  board, 2026-12-24; found by building the committed sources again)
- **A committed generated file must come out the same on every run** (2026-12-10). After a reboot, one release
  check rewrote the board and the root schematic sheet: 37,000 and 3,000 lines of git diff. In the sheet, the
  wires were the same, in a new order, because its planner walks sets of net names and Python seeds string hashing
  at random. Pin `PYTHONHASHSEED=0` in every generator whose output is committed (re-exec if it is unset). In the
  board, only silk moved: a fix-up step places labels around reference text that a later step moves, so one pass
  had not settled. Run the release's writing steps twice on a copy (with the `.kicad_pro` beside it, or the zones
  refill under default rules) and diff with UUIDs masked and lines sorted. Commit the pass that no longer changes. (CostasLink-FMC, 2026-12-10)

## Sibling boards and revisions

- **A second board from the same pipeline** (GPiBridge Lite, 2026-10-06): one
  environment variable selects it, and one module holds every path that differs
  (project, checks, release folder, image names), so the two never overwrite each other.
  Refactor the shared code into functions first, and after each step check that the
  first board's schematic and board files come out **byte for byte** the same: with
  deterministic builds that is a free regression test, and it caught a refactor that
  had silently run a whole drawing section five times.
- **When one board's script reuses another's, assert which folder each shared module came from.** Both boards had a `circuit.py`; an import that put the other board's folder first in
  `sys.path` silently gave the wrong circuit. (DroneSAR-D, 2026-12-25)
- **Two boards that share a release script share its scratch files.** Both exported the part positions to one `build/pos.csv`; a run that read while another wrote saw no parts at all, one time in six. Give each run a temporary folder. (DroneSAR, 2026-12-26)
- **With both seeds set KiCad may still write the same items in another order** (two screw holes changed places: 16,594 lines of diff, a new hash, and a good release called old). Compare the files as sets of top-level items without
  their uuids; if they are equal, keep the old file. (DroneSAR-C, `tools/same_board.py`, 2026-12-26)
- **Board IDs.** To tell variants apart in one firmware image, look first for a
  resistor that both boards already have in the same place, and fit it with a different
  value or to the other rail (GPiBridge's DC pull-up, 10 k up, became the Lite's 1 k
  down). The spare pin first chosen for a strap turned out to be walled in by
  decoupling copper.
- **A board's placement record is not a shared file, even if its code is generic.** A placement script that holds the
  board's own base md5, outline and steps changes with every placement step, and making it "shared" between two boards'
  repos blocked the other board's parity gate at each step. Fork it, or keep the steps in a data file beside it. (DroneChirp, 2026-11-26)
- **The next revision's netlist beside the released one, from the same generator** (DroneChirp-TXR RC3, 2026-12-01).
  A switch (`--rc3 N`, a module constant the sheets test as `RC3 >= n`) draws revision N into a frozen set of its own;
  without it the generator writes the released board byte for byte, re-checked IDENTICAL after every edit.  Keep the
  new parts in a table of their own that is merged into the part table only for that build, and build the set's
  library beside it with the library script's own steps, then compare it with the released library: only added files
  may differ.  Otherwise an unused new symbol or footprint quietly changes the released board's library the next time
  anyone regenerates it.  Make each revision small, gate it fully (ERC, pin audit, a net walk per new circuit) and send
  the layout side the comparer's delta: refs, nets, footprints, and every package change before it is drawn.
- **Draw a part added late at the END of its sheet** (CostasLink, Prompt 31).  The generators number
  references in drawing order, and the board's hand anchors are by reference: a DNP pull-up drawn beside
  the TCXO renumbered R220-R227 and the anchors then placed the wrong parts (a 49.9 ohm into a jack's
  leg, a DRC fault).  The balun's DC blocks and the TCXO's pull-up are drawn last, after the sheet's
  other parts, and the build's netlist is diffed against the last commit's for the sheet's references.
- **Variants of one instrument keep one harness.** Generate a function-to-pin map (`build/harness.json`) from each
  board's netlist and compare them in a release gate ("Two boards built in parallel drift unless a check stops them", 2026-11-25). (DroneChirp, 2026-11-26)
- **A fix found on one board goes to every board that copies the part, the same day.** (motor-pid rev A, 2026-10-29)
  - The op-amp's review round 1 (2026-10-27) found its KF301 footprint had read the "3.60" of the front view as a depth, and turned the CPL 180 so the wire openings face the edge.
  - motor-pid, generated from the same code, kept the misreading for two more days. All three of its terminal blocks would have been fitted with the openings facing into the board.
  - AMOD-and-RFMOD's KF301 still had it (body -4.0 / +3.6, table 0) and was fixed in that board's pre-order checks the same day, 2026-10-29 (CPL +180, body 3.7 / 4.0, a wire-face check in `check_outputs.py`); the op-amp's own 3D model kept the old depths.
  - The same happened to the first-designator lookup in PLACEMENT_CHECKS. motor-pid's copy dropped the lines for J3, J6 and D3/D4 and had none at all for D5/D6.
  - After a lesson names a part or a function, grep every board for it, **on every branch**: `git grep -l -i <part> $(git for-each-ref --format="%(refname:short)" refs/heads)` in each repository.
    A search for files missed the one other copy of a faulty footprint: it was on a branch, checked out under `build/`. (ECP5-white-rabbit, 2026-12-26)
- **A new footprint goes into a folder of its own, not into the previous revision's.** KiCad reads a whole folder to
  load one footprint. Ten files added to rev A's folder gave every footprint of rev A's board another UUID, with not a
  line of rev A's design changed. (GPiBridge rev B, 2026-11-21)
- **After changing a generator that an older revision shares, rebuild the older revision in a copy and compare.**
  Schematic byte for byte; tracks, vias, and footprints with their UUIDs. It found the folder above, and two lines of
  the schematic's generator moved past each other: the order things are drawn in is the order of the file. Do it in a
  copy: a newer KiCad rewrites the old board's fills and file format, and the diff in place is all noise. (GPiBridge rev B, 2026-11-21)

**Two boards built in parallel drift unless a check stops them** (2026-11-25, DroneChirp-TXR and DroneChirp-ECP5)

When a design forks into two boards that must stay equivalent, copies drift within hours. Each agent edits its own copy,
and the coordinator improves the original. In the first scan, 18 shared files had drifted: the second board's filter and
pattern tools still had a superseded filter row. Its enclosure was still the first board's, byte for byte. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

- **Classify every common file** in a manifest (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25):
  - shared: byte-identical;
  - forked: differs, with the reason written down;
  - home: one copy, which the other repo links to;
  - ignored: caches and generated files.
  New files in a shared directory are shared by default.
- **Add a check script to both boards' release gates.** It fails on a shared file that differs, a shared file present
  in one repo only, or differing drone-facing connector pinouts (each board writes build/harness.json by function, not
  by reference designator). It warns on unclassified files. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Number every cross-board change** as a parity item, keep each board's status in its own file, and send the change to
  both agents in the same turn. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Where code must differ only in numbers,** split it into shared logic plus a per-board config, rather than copying
  and editing. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Make every shared step say which board it tested.** A second board built by the first one's scripts reported "every check
  passed" while its FPGA timing step had placed the FIRST board's receiver on the FIRST board's pins: the script took its
  files from the folder of the code, not of the board. Pass the board's folder to every step, print the board's name and
  one fact only it has, and look for each step's input files by path before believing the first green build. (a private radar receiver board, 2026-12-23)

## Scripted edits and renames

- **Never replace a string you have not proved non-empty.**  A scripted edit computed `old` as a slice that came out
  empty, and `s.replace("", new)` inserted `new` between every character of a 50 kB board module.  It was recovered
  by striding the corrupt text (`s[L::L+1]` with `L = len(new)`), but every scripted edit now asserts `old` is non-empty
  and occurs exactly once, and a scratchpad copy is taken before each one. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Rename with a tokenizer, not a regular expression.**  The same two characters were tile names, USB-C pin names
  ("A4": "VBUS"), local net names ("N1", "P1"), a 4046's R1 and C1, a paper size (an A1 sheet), a PBM header ("P1\n")
  and the reel suffix of part numbers (ADL5350ACPZ-R7).  Change a whole-string token only where the code makes it a tile
  (the tile constructor's first argument, the silk number, the keys of the per-tile dicts), change prose by word with a
  list of protected phrases, then grep the diff for a changed token glued to a hyphen or a part number.  Net names built
  on the tile name ("/X3_V33") hide from a word-boundary search: search for the name followed by an underscore too. (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **A document can hold two numberings.**  The tutorial's appendix kept the plan's tile numbers beside the as-built
  ones; renaming the whole file would have pointed the plan's "Y9, an H-bridge" at the built board's noise source.
  Rename only the as-built sections and mark the plan's names as its own. (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **Rename the file with its references.**  An appendix's text was changed to new board names and its images kept the
  old file names: three broken pictures, found a day later.  After any rename, loop over every referenced file and
  check it exists. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **After a scripted edit of a generator, list its definitions.** A cut "from marker A to marker B" took five
  functions that lay between; another script checked everything and wrote at the end, so one failed assertion lost
  all of it. Small edits, each written when made; then `grep -n "^def "`. (GPiBridge rev B, 2026-11-21)

## Generated documents

- **Generated documents.** From the source of truth, generate:
  - the pinout (ASCII art), a bring-up handbook and the end-user guide (GPSDO P29);
  - PDFs and PNGs of every sheet, layer plots cropped to the board outline (Lorenz P2),
    and 3D renders from several sides.
- **Look at the output.** Export the schematic to PDF/PNG, render the board, and look,
  as Jason will. Most of his corrections were visible in one glance at a render.
  - **To look at one corner as the fab prints it**, use
    `GPSDO-PYNQ-Z2/pcb/silk_region.sh BOARD X0 Y0 W H out.png`.
  - It plots F.SilkS, F.Mask and Edge.Cuts one at a time
    (`kicad-cli pcb export svg --mode-single --page-size-mode 0`). It crops
    each by rewriting the SVG's `viewBox` in board millimetres, recolours it
    and stacks the three.
  - One plot of all the top layers buries the silkscreen under copper fill
    and Fab text (GPSDO r45).
- **Every page fits what is on it: sized to it, centred, filling it** (Jason, 2026-10-29: "The
  board in ./mfg/release/CostasLink-PYNQ-Z2_assembly_top.pdf should take up the entire page (with
  a reasonable margin). Right now, if I were to print it, I couldn't read it. In general, the
  schematics, PCBs, and PDFs should be sized and centered properly. I've seen many examples of
  things hanging off of the page or the page being far too big for the thing on it.").
  - Schematic sheets, board plots, assembly drawings, block diagrams, renders and figures. The
    drawing spans the paper less a margin of about half an inch (12.7 mm, past any printer's
    unprintable edge), in whichever orientation suits its shape, with its centre at the page's.
    Nothing hangs off an edge; nothing sits in a corner of a page several times its size.
  - **The exporters do not do this.** kicad-cli plots a board 1:1 where it lies on its sheet. The
    CostasLink assembly drawing put the 120 x 100 mm board in the top-left corner of an A4 page,
    using 41 % of its width. Its `--scale 0` (autoscale) stayed on A4, at 77 % of the height and
    66 % of the width, 10 pt off centre (KiCad 10.0.7).
  - **Fit it after export:** CostasLink's `tools/fit_pdf.py fit IN OUT --caption "... scale
    {scale}:1"`.
    - It measures each page's drawn box with Ghostscript's bbox device, scales it onto Letter and
      centres it, all in vectors.
    - It prints the scale in the bottom margin, because a fitted drawing is no longer 1:1.
    - `make_release.py` runs it on both assembly drawings and refuses one that fails `check`.
  - **Plot drawings meant for paper in black** (`--black-and-white`). KiCad's pale yellow
    F.Silkscreen and pink B.Silkscreen hardly show on a printed page.
  - **A schematic's sheet size is chosen for its content.** The content fills the frame the
    same way the frame fills the page; a block that overflows gets a bigger sheet, or goes on
    a sheet of its own.
  - **Check it in code and by eye.** `fit_pdf.py check` prints each page's fill and its
    offset from centre. It cannot see a drawing clipped at the edge, or a circuit lost in one
    corner of a frame that fills the page. Render each page with `pdftoppm` and look at it whole.
  - **A board that hangs off its sheet at 1:1 must be plotted at another scale first** (the
    op-amp, 2026-10-29).  Its board sits at the sheet's origin, so at scale 1 its left jacks
    were off the A4 page, where the bbox device cannot see them.  At any scale but 1 kicad-cli
    centres the board (measured: `--scale 1.5` put the outline 150.1 mm wide, 1 pt off
    centre), so plot at 1.5 and fit from there; the op-amp's copy of `fit_pdf.py` takes
    `--from-scale 1.5`, so the caption's scale is against the board, not the plot.
  - **Make the fitted PDF the same every build:** Ghostscript's pdfwrite writes a date, a
    document ID and an XMP packet; `-dOmitInfoDate -dOmitID -dOmitXMP` drop them (gs 10.06),
    and two rebuilds then match byte for byte.
  - **Check that no text crosses the frame.**  The op-amp's title block (110 mm) holds about
    60 characters of title and 79 of each line under it; a 113-character company line and a
    98-character comment ran off the A2 page, and the schematic's overlap check, which reads
    the generator's boxes, passed them.  `pdftotext -bbox-layout` gives every printed line's
    box: fail any outside the frame, the frame's own ruler (one or two characters) excepted
    (op-amp `scripts/check_outputs.py`, `check_prints`).
- **Bound every scripted edit of a hand-written document by the thing it replaces.** A
  table copied from a generated file ends at its last row, not at the next `##` heading.
  Keep a scratch copy of the document before the edit and diff after it. CostasLink's
  PLAN.md lost 70 lines of prose after a refreshed table (Response 10). The project had
  never been committed, and the text came back only from the session transcript.
- **A document-claims check must collapse whitespace before matching** (op-amp board,
  `scripts/gen_docs.py`). Prose wraps at 80 columns, so a regex written for "open-loop gain of about
  139" never matches "open-loop gain of\nabout 139" and reports every claim stale. Normalise the file
  with `re.sub(r"\s+", " ", text)` first; write the patterns against the normalised text.
- **Block diagrams are generated, annotated and pedagogical** (CostasLink, 2026-10-09, Jason's request).
  Once the design is settled, draw it as block diagrams whose block titles read at a glance and whose
  EVERY arrow carries a box with the signal's level (dBm and mV), centre frequency, bandwidth and DC
  offset, plus a thumbnail of the signal in time or frequency, and a "how to read this" paragraph for
  the students.  Make them from the budget's JSON (docs/blockdiagram.py -> docs/images/block_*.svg, text
  kept as text so it zooms) so the numbers cannot drift from the design; a PNG for the README.  A
  stray `%` in a formatted matplotlib string is the usual crash.
- **Give each tile its own picture in its handbook entry.**  Render the board's top at about 25 px/mm, find the board
  in the image by its solder-mask green (columns and rows where G > R + 12 and G < 110), and crop each tile's frame
  with 0.9 mm round it.  A table with the picture in the first column and the description beside it means the reader
  never scrolls back to the board.  Save as JPEG: a render compresses badly as PNG. (AMOD and RF-MOD, 2026-10-28)
- **Generate the README's tables and the handbooks from one source.**  A per-tile record (what it does, the chip and
  its maker's page, specs, limits, experiments, how to cable it, what to buy) feeds both, so they cannot disagree. (AMOD and RF-MOD, 2026-10-28)
  Make it a step of the build: a threshold, its budget and the text changed together an hour before the end. (a private radio project, 2026-12-30)
- **An assembly drawing is plotted from Fab, silkscreen and outline, without the drawing sheet.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - `--include-border-title` puts the board 1:1 in the corner of an A4 frame. F.Cu plotted black buries the silk under the
    pours.
  - Plot F.Fab, F.Silkscreen and Edge.Cuts (B.Fab, B.Silkscreen mirrored), then fit to Letter with the scale in a caption
    (CostasLink's `fit_pdf.py`).
  - On a page with slack, put the caption half a margin under the drawing. At the paper's foot it widens the drawn box
    that `fit_pdf.py check` measures, and a centred drawing fails as off centre.
- **Numbers written into prose get a script that computes each one and looks for its words in the page.** One list of (what, computed value, the words as the
  page has them) fails both when the design moves and when the page is edited. DroneSAR's tutorial quotes 36 numbers that way (`tutorial/check_numbers.py`, 1 s);
  its README had gone on saying a panel was "not designed yet" after it was. (DroneSAR, 2026-12-25)
- **Check each connector's sentence in the documents against the model.** The notes, the README and the label said
  the 1 pps input was 50 ohm; the model had the termination unfitted (rightly: a 3.3 V source of 50 ohm would be
  1.65 V into 50 ohm, under the threshold). (CostasLink-FMC, 2026-11-26)
