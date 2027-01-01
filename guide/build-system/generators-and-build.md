# Generators, sources of truth and the build

Boards here are generated: Python writes the KiCad files and one command rebuilds everything. Sibling boards, scripted edits
and generated documents are in [siblings-and-documents.md](siblings-and-documents.md).

## Reproducible one-command build

- **Every generator is a step of the one build command: `grep` the build script for each script in `gen/`.** A footprint generator
  had been run by hand once and `build.py` never called it. An edit to it (paste off 120 pads) left the library and the board as they
  were, and the build passed. It was caught only because the board's diff was read and showed no pad changed, after a route of 27
  minutes. (BenchRF, 2026-12-24)
  The same for a figure: draw it again whenever the form of the log that it reads changes. One could no longer be drawn, and nobody noticed, because
  no check drew it. (a private radio project, 2026-12-31)
  **Let the check draw every figure into a folder of its own, fail if one cannot be drawn, and name those that differ from the published ones.** That
  figure had looked right on its page all the time, and it also showed a state that had been cured the day before. The other eleven, drawn from the
  same data, were equal to the last pixel, so "differs" is worth a look. (matplotlib 3.10.7; a private radio project, 2026-12-31)
- **One command makes everything:** schematic, PCB, checks, manufacturing files,
  renders, documents and cost estimate. `--clean` removes exactly what it generates, so
  it is obvious what lives in git (Lorenz P1, P2).
  **Run that command from the beginning once before handing over.** Single steps, each run when its input had changed, hid that one part's 3D body had
  never been written: the step that writes bodies had last run before the part was added. (a private radio project, 2026-12-31; a build of 35 steps)
- **Give every generated file that goes into the repository a largest size, in the program that writes it.** A simulation of 25 hours wrote its trace
  as all others do, four points a second: 12 MB in three lines, sixty times the usual file. All tests passed, and only a look at the list of files
  showed it. Runs of more than an hour now write one point a minute, and the runner fails above 600 kB. (a private radio project, 2026-12-31)
  - **A search over files of unknown size starts from a cheap literal.** The privacy check took five minutes for that one file, because its pattern
    for an e-mail address tried every start in each long line of digits. Let it look for the "@" and then a bounded distance around it. Time each
    check on the largest file that it will ever read, and take a check that is suddenly slow for a finding. (a private radio project, 2026-12-31)
- **Reproducible from a fresh clone** on another machine (Lorenz P2, P7):
  - Vendor every symbol, footprint and 3D model the board uses into the project's own library. A fresh KiCad AppImage has an empty
    `~/.local/share/kicad/10.0/symbols`. A folder with only the footprints in use also loads ten times faster than the whole library (a private radio
    project, 2026-12-30).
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
- **Let the build keep a digest of every file that each step read and wrote, and give it a command that only compares.** One board's published files
  were of three ages side by side, and a neighbour found it first. One hash over all inputs then said only "stale", twice, after a build of 35
  minutes; with a digest for each file the same command names the one that changed. Narrow the record to what the step uses, the land patterns on this
  board and the shared scripts that are imported, or every change elsewhere counts. If it covers files of another board that are not committed yet,
  the commit message names them. (a private radio project, 2026-12-30)
  **Leave the comments out of a checksum over source files.** Otherwise a better word in a comment asks for a new synthesis, and the comment stays
  wrong. Before the change, show that the old rule still gives the stored sum on the old files, and that the new one gives a single sum for both
  versions. (a private radio project, 2026-12-31)
  **Of a neighbour's script count only what an import runs.** A board's build calls two functions of another board's script. That script's author
  changed words in its own figure three times in an hour, and each time this build's record was out of date for all 25 steps. What stands under its
  `__main__` guard is left out now; a changed number above it still shows. And touch no script while the build runs: a word changed after its step
  makes 35 minutes of build stale. (a private radio project, 2026-12-31)
- **A stage that reads another stage's output must make it if it is missing**: the sim ran
  before the schematic and read `out/*.net`, which is not committed, so a fresh clone fell
  back to the committed results with a misleading message. (PID motor board)
  **If it is there, hold it against a tracked source.** A drawing tool was run alone and read the parts' places from the ignored build folder. The
  file was nine hours old, from before a round of cures, and the tool drew a wrong picture without a word: 35 parts under a shield where the board has
  38 of them. It now compares every place with the board file and stops at a difference. Run a tool alone only through the build's own list of steps,
  with the steps that feed it. (a private radio project, 2026-12-31)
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
- **After merging parallel branches, look for table entries defined twice, and rebuild.** Two agents, each in its own work tree, needed the same new chip and
  each added it to the part table under its own symbol. Git merged both without a conflict, because the lines were apart; Python keeps the last of two equal
  keys without a word, so one board was drawn with the other's symbol and four parts overlapped on its sheet. Each branch's own build had passed. A short script
  that walks the syntax tree and fails on a repeated dict key or function name now runs first in the build, and every board that uses a shared table is built
  again after the merge. (AMOD-and-RFMOD, 2026-12-30: `scripts/check_tables.py`, an LM74700 in `parts.py`)
- **When agents build from their own copies of the generator, rebuild the release board from the repo itself before
  calling it reproducible.** On DroneChirp RC3 the release board came from an agent's gen copy. The repo's gen/
  lacked that board's plan data and three hunks that had been ruled but never installed; only a test build from
  the repo, compared item by item against the release plan, showed it. List every file where the copy and the repo
  differ, with md5s, and rebuild from the repo plus the flags list before release.
  Compare every file of the rebuilt folder, the ones that nobody looks at too. A hand-back built again in a clean copy gave the same board, outline
  and parts list, and a schematic with one sentence more: the folder's had been drawn before a result file existed, and the new sentence quoted 31 dB
  where the published figure was 27. (a private radio project, 2026-12-30)
  **A drawing that prints results needs a check that it was drawn after them.** All checks of a plot against the geometry were clean, because the
  copper was right; only the printed text was old. Draw the sheet again into a temporary folder and compare the bytes, and print the schematic's hash
  beside the board's in the report. Copy the project file along: `kicad-cli sch upgrade` writes the project's name into the sheet, taken from the
  `.kicad_pro` beside it, so a sheet converted in an empty folder differs by one line. (KiCad 10.0.7; a private radio project, 2026-12-30)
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
  **To show that a redrawn picture has the old data, compare what is drawn and not how it looks.** In place of the function that writes the file put
  one that collects the coordinates of all lines, areas and bars, run the old and the new program, and compare the lists. It takes twenty lines, and
  names each helper line that was added. (a private radio project, 2026-12-31)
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
- **A result that rests on another board's number, its page and its tests read that board's file; none of them keeps a copy.**
  - A radio link's range used a specification's power and antenna gain. When the boards' own files had gain, cable loss and polarization, the same script gave
    25 km in place of 30, and 8.6 in place of 13.7 in the fast mode. It now reads those files and writes the page's table itself, and its check fails when
    they no longer agree.
  - An author changed two constants of a published formula. The program read the file and was right; its page, one scenario and two unit tests carried the old
    figures typed in, and three tests failed twenty minutes after a run with 83 of 83 planted faults seen.
  (a private radio project, 2026-12-30)
  - An amplifier's law, copied from another board's early budget, stayed wrong by up to 0.7 dB after its owner had corrected it there, until a third
    reader compared the tables. And a coupling of "22 dB, an estimate" stood in two scripts, two tables and several sentences: when it was solved, 29
    dB, each place had to be found by search. A number taken from a neighbour is a function call. (a private radio project, 2026-12-30)
  - "42.2 dBm, its worst channel" was typed into a script, with the place in the other board's page beside it. The owner then replaced one limit by a
    limit for each of 125 frequencies, and the typed figure stayed: 2 dB too strong at the very frequency at which all ranges are computed. No check
    could see it, because the script agreed with itself. A test now holds every step against the owner's table, and the typed figure is one of its
    planted faults. (a private radio project, 2026-12-31; computed)
  - **A rule that a program must follow stands in a file for programs, and the page's sentence is written from the same constants.** A control program
    took two numbers out of a page with a search pattern, so any better wording would have stopped it. Now the board's pin file has the rule, with
    worked examples, and one script writes both and reads both back. The page keeps its old words until the reader has moved over. (a private radio
    project, 2026-12-31)
  - **Take a digest of the neighbour's table, not of the neighbour's whole file.** A copied "60 °C" stood in three scripts and eight sentences of one
    board when its neighbour lowered that limit. The build reads the table from the neighbour's file now. It asks for a new run when the table
    changes, and not when another line of that file does. (a private radio project, 2026-12-31)
  - **One copy of a limit is for machines, and a program refuses to start if the page differs from it.** One pattern in one program did that for one
    limit. Every other place of the old figure had to be found by search, in thirteen pages. (a private radio project, 2026-12-31)
- **A table's key is a name and not the value it stands for: a field of its own says what each entry gives.** A table of drive levels had entries
  named "30" to "42". For months the entry "42" gave 42 dBm, and four functions of one program used its name as a number. Then a cure lowered the top
  level at 39 of 125 frequencies and put the values of a lower step under the old name, which now gives 40.2 to 41.9 there. The program's own tests
  passed against the old table. The check of everything together failed in three lines that looked like rounding, while on nine frequencies a signal's
  peaks would have been driven up to 1.8 dB too hard. When a table's meaning changes, add the field, let every reader take the value from it and
  refuse a table without it, and commit the table together with its readers. (a private radio project, 2026-12-31; computed)
  **Words for a reader are not a key for a program either.** A cost file named a bought radio module by its kind, and the tool that adds up a system
  knew it by those words, so as not to add it again from its own list. The author then rewrote the line for readers, and the module was counted twice.
  Every check passed; an old figure left in a sentence gave it away. Give the kind a field of its own, refuse a sum in which a module's price stands
  under a name that the tool does not know, and look at a sum that grows by exactly the price of one part. (a private radio project, 2026-12-31;
  computed)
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
- **A committed copy of another committed file gets corrected, and the next build puts the error back: let the step that writes the copy stop when somebody edited it.** Part definitions lay twice in a
  repository, as transcribed and as promoted for the model. Two supply currents were corrected in the promoted copies. The model, run alone, showed the new sum. Every run of the release gates wrote the old files anew in its own
  trial folder, and passed the board with 1299 mA in place of 1313; 57 checks said nothing. It was seen on a picture of the schematic, which read 1.30 A where the text beside it read 1.31. The step now compares first, and refuses a
  copy that is newer than its original and differs. After a trial in a copy of the project, also compare what the trial generated with what stands in the project. (CostasLink-FMC rev C, 2026-12-31)

## The circuit as a model, the schematic as a view

Jason, on the method: "pick techniques that are most appropriate and only fall back on the others' techniques if you
find that they are better than what you would have come up with." What was chosen, and what a day of it showed.
The board's own account is its `docs/METHOD.md`. (CostasLink-FMC, 2026-11-25)

- **Make the circuit a typed model before anything is drawn.** Each part's pins carry their kind, their supply and
  their limits from the data sheet; blocks are functions that connect pins by name. The netlist, the power tree, the
  bill of materials and the drawn sheets all come from it. On the earlier boards the drawing was the source, so a
  drawing slip was a circuit fault and every check ran on a list someone kept by hand. (CostasLink-FMC, 2026-11-25)
  Blocks that several boards share are expanded into the real netlist before the floorplan, so that rules, router, parts list and checks all work on
  one. (a private radio project, 2026-12-30)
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
  A script that remembers old values for a missing key draws the old design under the new name; a look-up by name "or else the whole file" hides a
  renamed part, and the error comes later and elsewhere. Stop, and print the name that is missing and the names that there are. (a private radio
  project, 2026-12-30)

## Determinism

- **Gerber and drill files carry the time they were plotted**, so a rebuild never gives the
  same zip. Stamp the design date over `TF.CreationDate`, the job file's `CreationDate` and
  the header comments, and give the zip entries a fixed date (GPS adapters'
  `mfg/make_release.py`); then an unchanged board makes the same bytes.
  KiCad 10.0.7 writes the time of the export into each GLB as well: to ask whether a model has changed, compare its binary part, not the file. (a
  private radio project, 2026-12-30)
  Do it straight after plotting and not only for the zip: then `git status` answers "did the board change?". (a private radio project, 2026-12-30)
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
  The same for a board that is built again from its scripts. All 25 steps passed, and the file differed from the committed one in 233,968 lines,
  because KiCad gives every item a new identifier and writes the items in that order. Compared without identifiers, 1,061 footprints, 11,362 tracks,
  4,791 vias and 1,812 filled areas, not one differed. Without that, "the rebuild passed" says only that the checks pass twice. (KiCad 10.0.7; a
  private radio project, 2026-12-30)
  **When shared functions are cut out of working code, store what the old code hands to the next program, and compare byte for byte.** Seven scenes
  gave Blender the same job files after the cut as before: a second of comparing in place of seven renders. A change of words alone is proved in the
  same way: run each changed script twice, compare its result files with the committed ones, and a reviewer need only look at the pictures. (a private
  radio project, 2026-12-31)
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
