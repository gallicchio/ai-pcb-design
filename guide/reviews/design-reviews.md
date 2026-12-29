# Design reviews

The author's own review and rounds of reviews by other LLMs.

## Author's own review

- **Read the last revision's bring-up log against every new block.** Rev A of CostasLink measured that switching its modulator off and on pushes the transmit LO by 7 to 16 ppb, and its notes
  said to mute a slot by a zero baseband instead. Two revisions later one new gate tied that modulator's disable to the transmit/receive switch, so that every slot would have done it, with no
  way round. All gates passed: no gate knows what the bench found. List each measured fault with the pin or the net it hangs on, and look for that pin in the new netlist. (CostasLink-FMC, 2026-12-26)
- **Self-critical review.** End with the most likely causes of a dead-on-arrival board
  and what mitigates each (Lorenz P3: "If I got these back and told you they didn't
  work, what would be the most likely cause?").
- **Trace every path by hand before an order** (CostasLink, Prompt 32; `docs/PATHS.md` is the pattern):
  hop by hop from each jack or pin through every series and shunt part to the next IC pin, with the DC on
  the node, the level, the coupling, and a second table of every port's impedance, operating range and
  absolute maximum against what the circuit presents.  A netlist walker (`tools/path_walk.py`) supplies
  the hops so nothing is from memory.  Walking the paths this way is what found the ADC filters drawn
  capacitor-first and the balun with no blocks (Prompt 31), which five reviewers reading the sheets had
  missed.
  **Give the walk to a reader who has the netlist, the board, the interface and the data sheets, and none of the
  design's history, and ask two things more of it: every state of every switch, with what stands on each throw and
  what that part may dissipate; and every level at each stage's minimum and maximum, not only its typical.** On
  DroneSAR-C such a reader (60 paths, 487 pins of 52 parts, 40 minutes) found no wiring error after three reviewers
  and every gate, and five things none of them had: a switch state no rule named, a power table that was one
  typical amplifier's, a level that leaves its window when three parts are at their minimums together, two jacks
  with no path to ground for DC, and two parts whose data sheets were in another board's folder. None changed the
  board; one became a term in the controller's logic and four became rules of the interface and the bring-up.
  (DroneSAR-C `design_reviews/2026-12-24_Claude-Fable_paths/`, 2026-12-24; computed from data sheets, nothing built)

Two days of gates had passed a board with five faults in the one part of it no gate looked at: the circuit between
the demodulator and the comparators, and between the connector and the modulator. All five were found by reading the
routed board against the schematic, net by net. (CostasLink-FMC, 2026-11-26)

- **A figure in a review comes from the data, not from memory.** Three in the first draft were wrong (a share, a
  distance, a count); each took one script to get right. (CostasLink-FMC, 2026-11-26)
- **Give the author's review two fresh readers for the tables.** The model that designed the board wrote the brief and
  answered it, and passed an enable that holds itself on. Two sub-agents of the same model, given only the netlist, the
  placed board, the data sheets and one table each to fill (every power pin and every state; every pair, connector and
  pad 1), and told not to read the author's notes, found two receivers that would probably have been dead, two supply faults and an exchanged bit order in
  about 25 minutes. The task was a table to complete, not "look for problems". (a private radar receiver board, 2026-12-23) Again on Hertz to
  Heart (2026-12-24): in under 14 minutes each, two such readers disproved the author's "no firmware can short the bridge" (4 us at a reset),
  found the 24 empty pours, and a buck with more output capacitance than its data sheet allows. On EGGdy Currents (2026-12-24) a third reader
  took the firmware against the data sheets, compiled it unchanged on the host, and found that a rule the author's own test "proved"
  (no fade under 300 ms) was broken on every fade: the test measured the limit the code used, not the rule. Give them copies in a scratch
  directory, so that they cannot read the repository by accident.
- **When the sheets are drawn, read each block against the data sheet's figure, rendered and looked at, not only its text.** Three faults came out of a circuit that had passed every rule and 45 planted ones; two of
  them had passed a reading of the text and showed at a glance in the maker's drawing (where a timing resistor goes, on which side of a series resistor a pull-up stands). Write down for each block which figure it was held
  against, and which parts were only looked up in a listing. (DroneSAR-D, 2026-12-25, by two readers: each passed over a fault that the other found)
- **Have a second agent read the finished netlist against the data sheets before any copper is laid, and give it the
  sheets and not your conclusions.** On a 129-part radio that had passed its author's own checks with no error, the review
  found no wrong pin but eight things to act on, among them: no dead time between a power amplifier (0.8 us to fall silent) and the
  switches that then join the receiver (0.2 us); no DC block between amplifiers and filters whose sheets say nothing of DC;
  a bias resistor taken from the wrong frequency row; a claim that a host's reset silences the transmitter, when the arming
  bit lives in the module. Three of the eight added parts, which after routing would have meant starting the copper again. (RabbitEars, 2026-12-23.)

- **Give a fresh agent the commit, the standard's text and leave to break the code: it finds what the author's tests cannot see.** The same day that an IRIG-B encoder
  and decoder had passed five tests and a whole-design simulation, a reviewer that had seen none of the work checked the calendar over 95 million seconds with a model
  of its own (no error), then planted faults: several passed every test (a tens digit's carry, a stamp's lowest two bits). It named ten defects, nine of them outside the
  arithmetic: in what the PC's program concludes, in a claim about a delay, in tests that proved less than they said. All ten held up. (ECP5-white-rabbit, 2026-12-24)

## Outside review rounds

- **Before the order, give one fresh reader the questions above the board: is this the right architecture, will it work
  with what it must join, could it pass its standard, could it be published** (Jason, ECP5-white-rabbit Prompt 8,
  2026-12-24). Hand it the gateware and the partner's requirements with the board. It asked for no change of copper and
  found what the board-level reviews could not see: a one-bit fault at first light ("The attributes of an FPGA's hard
  blocks", in [fast-digital](../fast-digital/fast-digital.md)), a bring-up step that could not tell its two causes apart,
  and a licence notice that the released bitstream had outrun.

- **An audit by fresh agents, one topic each, told to trust no number and to rederive it from the data sheets and the copper with their own
  scripts, finds what the builders' own gates cannot** (Jason, DroneChirp, 2026-12-28: "checks of all assumptions, from the conceptual level,
  through the circuit and component choices, down to the layout and 3D electromagnetic simulation"). Seven auditors in one evening found six
  rank-A items on a board whose every release gate passed. None needed more than tracks or a BOM line. What made it work:
  - a written brief with ranks: A, the board fails at its purpose or a number that will be shown is wrong; B, it costs margin; C, a document
    is untrue; OK, checked and it holds. The OK rows are worth as much as the faults: they say what was looked at;
  - "every number names its script and its output file", each auditor writing in a folder of its own;
  - one named editor for each shared file (one auditor owned the timing budget; the others sent it their terms);
  - a second task for each auditor: carry out your own cures that need no copper, and list the rest as "before the order";
  - an index page with the findings, the copper list and what is the owner's to decide (`docs/audit_2026-12-28/README.md`).

- **Before ordering a board that follows a published design, hold a review from first principles: one agent designs from the
  requirements alone, one lists what was taken over with the reason on record.** Six agents on a drone radar's RF head, each
  with one question and no sight of the others: a clean-sheet design, forbidden to open the repository or the published
  design; the band's other users; the receive side; the source, transmitter and heat; the comparison with the published
  design, choice by choice; one programmable part against its data sheet to the register bit. The clean sheet arrived at the
  same skeleton, which is evidence no reader of the design can give, and at three figures the design had taken over
  unexamined. The comparison found six. The data-sheet reader found no wrong pin and five rules the firmware needed. The
  physics reviewers found two errors in what the bench was told to expect (a noise density 3.7 dB low, a gain 0.9 dB low).
  One board change followed, two 0402 positions. Two cautions. The "blind" agent reported that it had been shown the
  repository's AGENTS.md all the same (Claude Code, 2026-12): start such an agent in an empty directory and have it say what
  it was shown. And check each finding before acting on it: a filter's table and one rule's wording could not be confirmed
  in the hour, and the review's file says so. (DroneSAR, 2026-12-24)
- **Give the order's files to a reviewer of their own, with the release folder and the data sheets and nothing of the design's
  history.** After five reviews of a board (the author's, two agents', two other models'), a sixth by a newer model split the work
  in three for agents that had seen none of it: the order's files and land patterns, the firmware against the data sheets, the
  layout region by region from pictures. They brought 15 findings, no blocker; the two that could have cost boards were both in
  the order's files (paste printed onto holes that the remark did not ask to fill; paste on hand-fitted jacks), where no earlier
  reviewer had looked, because every brief had pointed at the design. (BenchRF, 2026-12-24)
  On DroneSAR-C two such reviewers (Claude Opus as a subagent, 7 minutes; Kimi K3.1 Pro, 28 minutes) each found the one blocker that every
  gate and four earlier reviews had passed: a regulator a quarter turn off its pads in the placement file. (2026-12-24)
  A reader of CostasLink-FMC's revision found an oscillator's pads turned by 90 degrees, which had passed every check of the two boards that carry it. **Name in the brief the footprints
  that were drawn by hand or copied, and ask the reader to hold each against the maker's outline drawing.** (2026-12-26)
- **Outside reviews.** When the board is ready, write a brief for other LLMs and keep
  everything about the reviews under one `design_reviews/` directory at the project's
  root (op-amp board, 2026-10-24, Jason: "make a new directory called design_reviews
  ... They should make a new directory within this design_reviews directory that
  includes the date and their name. They should write a report in their own directory
  and only ever modify files within their own directory, since many agents will be
  doing the review at the same time. If they need to copy or clone any part of this
  project, they should do it in their own directory"). The op-amp board's
  `design_reviews/DESIGN_REVIEW_PROMPT.md` is the template:
  - `design_reviews/DESIGN_REVIEW_PROMPT.md` is the brief; `design_reviews/README.md`
    explains the layout and indexes the rounds and their verdicts;
  - each reviewer works in `design_reviews/<YYYY-MM-DD>_<Model-Version>/` (letters,
    digits, dots, hyphens and underscores; `2026-10-24_Claude-Fable-5.1`), writes
    `REPORT.md` there, and gets the project in its `project/` subdirectory to build
    or change anything (since CostasLink-FMC, 2026-12-16, by `git clone`: see "Clone;
    don't copy" in "A brief for reviewers who run on the author's own machine"; before
    that by an `rsync` recipe in the brief, excluding `.git`, `build/`, the datasheets
    and `design_reviews/` itself); the project's `.gitignore` has
    `/design_reviews/*/project/` so the copies are never committed, and everything else
    a reviewer leaves is kept;
  - the brief says in bold, first, that only files count (below), lists what the build
    rewrites so "do not run the build in place" is concrete, states the claim to break
    with the board's own numbers, numbers the things to attack with the file to read for
    each, restates this guide's rules as checks (the reviewers cannot read it), **asks every reviewer to redo the
    power-pin voltage audit and the pair-polarity trace from the data sheets themselves, and to write each IC's table
    into the report** (`guide/verification/gates.md`, "Checks no board ships without": the ECP5's five reviewers did neither), gives a
    tools table with what each command writes, lists what is already known or decided,
    and prescribes the report's sections (verdict; findings table first, then each in
    full with severity, place, evidence, fix, confidence; the brief's questions answered
    by number; what was checked and found right; what could not be checked; publishing
    concerns; patches);
  - **"already verified" in a brief names the script and its output**, and lists separately what was only read.
    A reviewer told "verified" skips it: the ECP5's brief said "every IC's pin numbering against the datasheet ...
    FT2232H". That was true of the pin numbers and false of the voltages and the D+/D- order, and nobody re-checked;
  - the author's own review goes in the same place under its own model's name, written
    before reading anyone else's (below);
  - the date orders the rounds: a second round is a later date, not a "2" suffix. (The
    boards before the op-amp used `design_review_<Name>/` directories at the root and
    `design_review_<Name>2/` for the second round; leave those as they are.)
  Then reconcile the reviews by evidence (datasheet numbers), not by majority (ECP5
  P15-P17).
  - **What the op-amp's own round-1 review found** (2026-10-24, the author reviewing
    first, in `design_reviews/2026-10-24_Claude-Fable-5.1/REPORT.md`), each now a check:
    - **Derive what each switch position does on its own from the netlist.** A 2-pole
      DIP wired as a chain (pole 1 in series with the 1 k, pole 2 across the 1 k) made
      "2 alone" an open circuit while the board, the sheet and the handbook all called it
      "the bare 100 pF"; the checker's "pole 2 shorts R14" was true and useless. Write
      the switch table (each pole alone, both, neither) from the netlist, and assert
      each row.
    - **Mark ON on the silkscreen** at the side the footprint says, and make the
      preview check "the part's own ON marking is on the side of the silk ON". "On is
      toward the number" cannot be checked in a preview and was not true as drawn.
    - **A teaching board's bench-supply current limit is part of the design.** Compute
      what a scope's ground clip on every probe loop does (here 0.55 to 0.68 W into an
      0805 when Q2 C or Q3 E is grounded) and what a shorted output does; print the
      limit on the board and make it the handbook's rule, not a bring-up step.
    - **Rate the part JLCPCB stocks, not the famous maker's.** The C20526 "MMBT3904" is
      200 mW and 625 K/W where onsemi's is 350 mW and 357 K/W; "a short to a rail is
      survived" was written against the wrong datasheet.
    - **Do not change the project while a round runs.** The reviewers hold copies of a
      stated commit; the author's own fixes go into a tested patch in the author's
      review directory and are applied when the round is reconciled.
  - **What the outside reviewers then found on the op-amp** (2026-10-27, Gemini 4 Argon
    and Kimi K3), each now a check:
    - **A margin taken at 0 V in a class-B stage proves nothing about the load.** The
      author's "100 pF of coax raises the margin to 90 degrees" was measured with the
      push-pull in its dead band; a few volts off zero the follower oscillated at
      13 MHz.  Simulate capacitive loads in transient with the output well away from
      zero, and isolate the jacks with a resistor *after* the feedback tap (emitter
      sense resistors are inside the loop and isolate nothing).
    - **Size the resistors a misplaced scope clip loads, not just the supply limit.**
      A clip on Q3 E drew 45 mA, under the 50 mA limit, and put 0.65 W in an 0805.
      Compute every loop to ground at the real current and give each resistor a
      package that survives it (here a 1 W 2512 and a 1206).
    - **Read the side view for a terminal block's wire face.** "3.60" in the front view
      was the pin length; the pins sit 4.0 mm from the back.  EasyEDA draws the wire
      openings; fit them, not just the pin row, and set the CPL so they face the edge.
    - **A lookup on the first designator of a row is a bug.** PLACEMENT_CHECKS matched
      only "Q1" of "Q1, Q3, ..." and gave whole groups the wrong line or none.
    - **Model the rail diodes and bypass in the simulation** and take the rail voltage
      from it; a hard-coded 14.6 V beside ideal 15 V rails broke the handbook's KVL.
    - **Count pads, not pad numbers.** Four BNC posts numbered "2" collapsed to one in a
      dict keyed by number: 9 joints a board went missing from the cost.
    - **Reviewers misname themselves.** Kimi K3 signed its review "Claude"; ask the
      user which model ran before trusting a directory's name.
    - **Protection is a part count against the board's message.** On a board whose
      point is "op-amps are just transistors", a 741-style limiter (two transistors,
      two sense resistors, two diodes) made a third of the transistors not the
      op-amp.  One resistor inside the loop (330 ohm from the push-pull to OUT, the
      feedback taken after it) did the same job: a short draws 46 mA, the SOT-23s
      stay at 127 mW of 200, and it also isolates a cable.  Sweep the value for the
      smallest one with margin (270 ohm left 84 % of the rating at 25 C), keep no
      probe loop on the node it protects, and prefer the protection the student
      reads as one part.
  - **A second round before ordering** (ECP5 P31, 2026-10-07): after the fixes, a
    second brief (`DESIGN_REVIEW_PROMPT_2.md` beside the first, in the op-amp layout,
    the reviewers in new dated directories), so the
    rounds sit side by side. The brief says what changed since the first round, states
    the board's numbers and the claim "nothing blocks the order" for them to break,
    lists every tool with the command that runs it and where it writes, and restates
    this guide's rules as checks: reviewers who have only the git branch could not read the
    then-uncommitted `CLAUDE_PCB.md` (this guide's predecessor), and the lessons added since the first round are the
    new questions. Reviewers copy anything they want to change into a temporary place;
    the author's own KiCad may have the project open, so nothing in the tree is touched.
  - **Review the design yourself first, before reading theirs** (OWL round 1,
    2026-10-09). With the four reports unread, the author's own pass found the one
    fault none of them had whole: a driver standing on its sense shunt, so its supply
    minus the shunt's drop sat under its UVLO in the worst corner (Kimi had the UVLO
    "minor", without the shunt). Then read them in full and weigh each finding by its
    evidence; the ranking that came out (Kimi: ran everything, found three real bugs,
    wrote no report; Gemini: broad, patched, two findings wrong and severities
    inflated; Grok: best judgment, saw the magnet cap nobody else saw; GPT: thin) says
    a review's worth is in what it ran and re-derived, not in its length or its verdict.
  - **Rebuild after folding reviews in, and expect three passes.** Every change the
    reviews earned went through the generators and the whole build: the first board
    pass showed a capacitor moved beside a sensor had overlapped two coil courtyards and
    blocked the shared fault line's one pass, and an ESD diode placed 0.2 mm inside an
    antenna's keep-out could not be reached; the second showed the fault line still in
    pieces (the new nets shifted the routing order: the shared lines now go first); the
    third was clean. A fix that is not rebuilt is a hypothesis.
  - **Only what is written down counts** (ECP5 P32, 2026-10-07: Grok's round-2 review was lost because it answered in
    its chat window and Jason closed the windows). Put it at the top of every review brief, in bold, before the ground
    rules: "Nothing you say in the chat will be read or kept. Your review exists only if it is a file in your
    directory." Make it equally plain that creating that directory and writing into it is **required**, not a change to
    the project: "do not modify the project" must never read as "do not write anything". Give the exact path of the
    report file, and ask the reviewer to write its verdict and findings table into it first, then fill it in.
  - **Before a round, fix what this guide already asks for.** Jason (ECP5 P31):
    "If you think those things should be fixed before others do a design review, fix
    them now." A reviewer's time on a known gap is wasted; the ECP5's fiducials, layer
    markers, order-number marker and the bench input's fuse went in as build 31 the hour
    before the brief.
    - **A known gap that cannot wait for a fix goes on the brief's "already known" list.**
      CostasLink-FMC (2026-12-16) had no layer markers. The order package was already with
      a collaborator, so the board could not change that day. The brief names the gap, so
      that nobody spends a review finding it.
  - **A brief for reviewers who run on the author's own machine** (CostasLink-FMC,
    2026-12-16, `design-reviews/DESIGN_REVIEW_PROMPT.md`; Jason named that folder with a
    hyphen: use the name he gives, else `design_reviews`):
    - **Clone; don't copy.** Use `git clone --no-hardlinks <project> <dir>/project`, not rsync.
      - The clone is exactly the commit under review, and `RUN.md` records its hash.
      - `git status` in the clone shows what a run rewrote.
      - A fix becomes a `git diff` in the reviewer's `patches/`.
      - Nothing in the main tree is touched.
      - Link the git-ignored data sheets into the clone, read-only.
    - **Test the setup recipe in a scratch clone before handing it out.** A fresh clone
      of CostasLink-FMC had no `build/`, and every gate read `build/board_input.json`, which a
      generator step writes. So the recipe makes `build/` and runs that step first. Also
      set `TMPDIR` inside the reviewer's directory: the openEMS script took its scratch
      from `tempfile`, which writes in `/tmp`.
      - It failed again on a later board, in four ways no build of the author's could show: a git-ignored folder that the recipe's links needed, a pin table
        inside that folder, a table that only a simulation wrote, and two builds hanging on one `TMPDIR` (KiCad's AppImage, `guide/kicad/kicad.md`).
        Run every command of the brief in the clone, on both boards at once, to the end. (a private radar receiver board, 2026-12-23)
      - And run each build **twice, in both orders** (one stage alone, then everything). A Pico SDK linked into the clone configures once; the second `cmake`
        in the same build directory fails with "add_subdirectory not given a binary directory", since the SDK then knows itself by its real path. Give
        `PICO_SDK_PATH` the real path (`get_filename_component(... REALPATH)`). The author's single whole build in a clone had passed. (BenchPower, 2026-12-23)
    - **Describe the machine.**
      - Give each tool with its version and how to call it, and say which interpreter has
        which packages.
      - Say what is not installed (SPICE, Qucs, commercial field solvers), so that nobody
        hunts for a tool or installs one. Tell them to install nothing.
      - Give the sharing rules: nice 19, a core budget, PIDs kept in a file, stop jobs by
        PID only, a disk budget.
    - **`RUN.md` before anything else:**
      - the model and version, as the person who started it said, or "not confirmed";
      - the program that runs it;
      - the start time;
      - the commit under review.

      The misnaming lesson above, made a field.
    - **The report's skeleton first:** headings, a provisional verdict and an empty
      findings table. A session that is cut short still leaves a verdict.
    - **Order the attack by risk to the order, newest first.**
      - Put "new since the last look" first, so that a reviewer with little time reaches
        the parts that changed.
      - Number every question, and have the report answer each one by its number.
    - **Independence is everyone's rule, not just the author's.** No reviewer reads
      another's directory until its own report is written.
      The project's chat log and hand-off count too: once the first report is discussed there, a later reviewer sent to them reads its findings. Have the
      brief say up to where to read (BenchRF, 2026-12-23: the second reviewer was restarted for this).
    - **Prevent publishing problems rather than clean them up.** The brief tells the
      reviewer to cite a data sheet's page and table, and never to paste its text or
      crops; and to write paths as `~/...`.
    - **Say what each "checked" script skips.** For example, the model's rules skip DNP
      parts, and the pair-polarity script reads the model rather than the board. Then the
      "checked" table and the "only read" list are both true, which is what the rule
      on "verified" asks.
  - **Which outside reviewers, and how** (Jason asked for this to be written here, 2026-12-16, after
    CostasLink-FMC's round 1; the grading is that project's `design-reviews/EVALUATION.md`):
    - For other boards: run GPT-6.3 Astra first (on the Copilot plan), and add Kimi K3.1 Pro (through OpenRouter, below) or Grok 4.7 (Copilot) if the
      budget allows.
    - Run two at a time, and check the remaining credits before starting. `/usage` shows the plan's credits only. **The budget on GitHub's page is not
      the only limit:** GitHub has its own, undisclosed one on unpaid additional usage. Three runs stopped at $120.77 of a $500 budget with "You've reached your
      additional usage limit"; the owner pays what has accrued to go on, or upgrades.
      Work out the upgrade first: usage so far counts within the larger plan's allowance (Max: 20,000 credits for $100, Pro+: 7,000 for $39), so $61 would
      have covered the $120.77. A stopped run goes on with `copilot --resume` (three boards, 2026-12-23). When several boards'
      sessions review in the same days they spend one account: agree on a total and a cap for each run first (three boards, 2026-12-23).
    - The brief tells each reviewer to write every finding into its report as soon as it is verified.
    - **Copilot bills the makers' list prices, to the cent** (five runs recomputed from their usage files, 2026-12-23), so an API key elsewhere at list
      price saves nothing. A plan can: ChatGPT Plus or Pro with the Codex CLI for Astra (not tried yet).
    - **Run open-weight models (Kimi) through OpenRouter, not on Copilot's credits** (Jason, 2026-12-23). Many companies host them, and CostasLink-FMC's
      $85 Kimi run is $30 to $45 at the cheaper ones: four fifths of it was cached input, so compare hosts by that price.
      - Copilot's CLI stays the program, so the launcher and the sandbox stay too. Set `COPILOT_PROVIDER_BASE_URL=https://openrouter.ai/api/v1`,
        `COPILOT_PROVIDER_WIRE_API=responses`, `COPILOT_PROVIDER_MODEL_ID=kimi-k3.1-pro`, `COPILOT_PROVIDER_WIRE_MODEL=moonshotai/kimi-k3.1-pro:floor`
        (`:floor` takes the cheapest host), `COPILOT_PROVIDER_VISION=true`, and an `x-session-id` header in `COPILOT_PROVIDER_HEADERS` to stay with one
        host and its cache. Make that id random: BenchRF's first launcher put the repository's name into it, and a header goes to the provider. BenchRF's `design_reviews/start_reviewer.sh` does all this when the model's name has a slash.
      - **The key is in `~/.config/openrouter/key`, mode 600.** Pass `COPILOT_PROVIDER_API_KEY_COMMAND="cat <that file>"`, never the key itself: the reviewer's
        shell inherits the variables. The sandbox hides the file. Never print the key or put it in a repository.
      - `--max-ai-credits` counts Copilot's credits, not these: the cap is the key's own limit and the prepaid deposit. One review at a time on one deposit. A launcher that waits for the deposit to be free does not keep it free: another session's review began two minutes after one of DroneSAR's (2026-12-24), each watcher then counted both, and a $10 cap meant for one run would have stopped it at about half. If it happens, restart your own watcher with what is left of your cap from that moment, and write the change into the run's spend log.
      - Tested with Kimi K3.1 Pro on BenchRF: shell, files, search and pictures worked, writes outside its directory and the key were refused, and repeated
        input was billed at the cached rate. The whole review took 70 minutes and about $9 (53.2 M tokens in, 48.7 M of them cached) for 19
        findings, 6 of them major (2026-12-23). On EGGdy Currents, a board of 141 parts, Kimi took 22 minutes and $2.65 for 5 findings; GPT-6.3 Astra at
        max effort took 77 minutes and 2,709 Copilot credits for 36, among them all of Kimi's but the bare supply pads underneath (2026-12-24).
      - **Forbid helper agents: `--excluded-tools task`.** BenchPower's run started five and cost $16.77 (2026-12-23). Add a watcher that reads the key's usage and stops the run at a sum the owner has agreed to.
      - **What a small board costs** (Hertz to Heart, 202 parts, 2026-12-24): Kimi K3.1 Pro $5.32 in 35 minutes at high effort, and a $5 watcher
        stopped it one section short (the key's usage lags a minute or two: about $0.30 over). GPT-6.3 Astra 2,725 Copilot credits
        ($27.25) in 80 minutes at max effort: 35 findings, about 30 of them real, and all of the ones that mattered. EGGdy Currents' cost the same.
      - **A larger RF board at max effort does not finish under $10** (DroneSAR's head, 333 parts, 2026-12-24): Kimi K3.1 Pro reached the cap after 40 minutes with
        four findings written (three called major: each true in part, one led to a fifth case) and 5 of its 33 questions marked "not reached"; the write-up on a
        resume cost $0.87. The key paid $14.79 for it and another board's run together: started two minutes apart on one deposit, they cannot be told apart.
      - **Two reviewers on one copy, neither seeing the other's report, found different kinds of thing** (DroneSAR-D, 436 parts, 2026-12-25). Kimi K3.1 Pro ($3.96, 22 minutes at high effort) tabulated every pin and
        compared the board with its own interface document, which was out of date; it saw no copper fault. A fresh Claude agent (20 minutes) shrank the filled polygons and counted vias, and found two supplies hanging on too little copper.
        They agreed only on the start-up voltage. Ask in the brief for measurements on the copper, by name, and not only for tables of pins.
      - **A review of the order's files alone finishes at high effort for a few dollars** (the same board, the same day): Kimi K3.1 Pro filled all five tables
        of its brief in 28 minutes for $3.95 under a cap of $8, on a made copy that held the release, the board, JLCPCB's drawings and the data sheets.
      - **An empty account cuts a run off without a word in its report** (RabbitEars, 135 parts, 2026-12-24): Kimi's stopped with HTTP 402, three sections still "in progress".
        Resumed once with the order only to write up what it had, it finished for a twelfth of the first run's cost. Read the balance before starting, not only the cap. Astra took 64
        minutes and 2,730 credits for 52 findings, nearly all true; Kimi's 11 held one that was wrong and none that mattered and that Astra had missed.
      - **Have the corrections read too, by a fresh reader who is not told what you believe.** On that board the first review's fix had not been
        enough, and the sweep rewritten after the second had five faults, though its author's tests all passed.
        On RabbitEars the same day a fresh subagent took 11 minutes to find three faults in the reworked shell and a coil check that could not fail; every check of the author's had said ok.
  - **How round 1 was run, with GitHub Copilot CLI** (CostasLink-FMC, 2026-12-16, on the owner's Linux
    workstation; the models are paid for through a GitHub Copilot plan, so no API keys are involved):
    - **Install (Jason approved it):** Node from nodejs.org's Linux tarball, unpacked in
      `~/.local/opt/node-v<version>-linux-x64`; then that Node's `npm install -g @github/copilot`;
      then link `~/.local/bin/copilot` to the installed binary. Version 1.0.128 was used.
    - **Log in over SSH:** Jason types `! copilot login` in the session. It prints a one-time code;
      he enters it at github.com/login/device in any browser. The token stays in `~/.copilot/`.
    - **The sandbox** (`--sandbox`, bubblewrap) is set once in `~/.copilot/settings.json`, through
      `copilot config`:
      - **Name the project's real path and its `.git` in `sandbox.userPolicy.filesystem.readonlyPaths`, each on its own line.**
        Copilot (1.0.128 and 1.0.129) makes the tree that holds the working directory writable, and its `.git`. Only an entry with
        exactly that real path, behind any symlink, overrides it; a read-only parent (`~/pcbs`) does not. On BenchRF, with the
        parent listed, a test run wrote in the main tree, and with the tree listed it still wrote in `.git`. (BenchRF, 2026-12-23)
      - **List a symlinked spelling too, if the brief uses it.** A path through a symbolic link in the home directory does not exist in the
        sandbox unless that spelling is an entry as well: `~/pcbs` was listed and worked, another project's link was not, and its
        brief's setup would have failed at the first line. (a private radar board, 2026-12-23)
      - Also read-only there: the sibling boards and every tool's install: KiCad, micromamba, openEMS (whose
        `libCSXCAD.so` the em Python loads), oss-cad-suite, Xilinx, `~/.config/kicad`, and `/usr/include` for host compiles
        (without it BenchRF's firmware tests stopped at `ctype.h`).
      - The launcher checks: BenchRF's `design_reviews/start_reviewer.sh` refuses to start when an entry is missing.
      - `network.allowOutbound` false: on that workstation, AppArmor
        (`kernel.apparmor_restrict_unprivileged_userns=1`) stops `unshare --user --net`, even with
        slirp4netns, so the sandbox cannot start a network. **Copilot's own web tool is refused as well**
        ("Sandbox blocks outbound network access", in CostasLink-FMC's transcripts and again on BenchRF, 2026-12-23; this guide said
        that it worked). So put every data sheet and design guide on disk, and have the brief say that there is no network and
        ask for a list of what the reviewer would have looked up.
    - **Start each reviewer with `design-reviews/start_reviewer.sh <copilot model id> <Model-Version>
      [effort]`.** It makes `<date>_<Model-Version>/work/big/tmp` and the git-ignored `_runs/`. It
      sets `TMPDIR`, `MPLCONFIGDIR` and `OMP_NUM_THREADS=6`. Then it runs, from the reviewer's
      directory: `nohup nice -n 19 ionice -c 3 setsid copilot -p "<prompt>" --model <id>
      --reasoning-effort <effort> --sandbox --allow-all-tools --allow-all-paths --allow-all-urls
      --no-ask-user --add-dir <project> --add-dir <siblings> --share _runs/<name>.session.md
      --usage-output-file _runs/<name>.usage.json --log-dir _runs/<name>.logs`, and writes the PID
      to `_runs/<name>.pid`.
      - The prompt is short: the reviewer's name and model id, that its directory was made for
        it, that the shell has no network, to read `DESIGN_REVIEW_PROMPT.md`, to ask nobody, to
        write each finding at once, and to keep going until `REPORT.md` is complete.
      - `--allow-all-paths` is needed: Copilot's own path approval refused programs outside the
        working directory, even where the sandbox allowed them. The sandbox still refuses every
        write outside the reviewer's directory.
      - Add `--max-ai-credits <n>` to cap a run, so that one reviewer cannot spend the month.
    - **The model ids and the highest effort each accepted:** `gpt-6.3-astra` max, `kimi-k3.1-pro`
      max, `grok-4.7` xhigh, `gemini-4-carbon` high. A level a model does not support is refused at
      start: try max, then xhigh, then high.
    - **Smoke-test with a cheap model first** (Claude Haiku 5.5: 0.7 credits). It must:
      - write in its own directory, and be refused a `touch` in the main tree, in its `.git` and in a sibling board, and a file
        made with the edit tool: look for the files afterwards, since a model's "refused" is only its word;
      - clone the project;
      - run the generator, KiCad, DRC and one simulation inside the sandbox.

      Round 1's smoke test found the network and path-approval problems above, and the missing
      openEMS library.
    - **Before starting, take a snapshot** of every repository's HEAD and `git status`.
    - **Watching:** use one background loop per PID (`while kill -0 $pid; do sleep 120; done; tail
      _runs/<name>.out`), which wakes the session when that run ends. Then compare each repository
      with the snapshot.
    - **Cost:** the usage JSON's `totalNanoAiu` / 1e9 is the run's AI credits. Each run is one premium
      request. The plan's remaining budget shows as "Plan: % used, used / limit, resets" under `/usage`
      in an interactive `copilot` session, or at github.com/settings/copilot. A credit costs $0.01. The
      plan's included credits go first (7,000 a month on the plan used), then additional usage up to the
      budget set on GitHub's billing page; when both are spent, every call fails with "You have exceeded
      your monthly quota". Round 1 spent Astra 4,554, Kimi 8,544, Grok 2,275 and Carbon 1,593 credits:
      16,966, about $170, in 67 minutes; GitHub billed the 10,000 past the plan's 7,000. On GitHub's
      usage page the column "Included usage" is each model's whole use in dollars, not the included part.
      Context summaries may run on a cheaper model (Astra's on GPT-6 Luna) and are listed under it.
    - **Afterwards:**
      - Commit each reviewer's `REPORT.md`, `RUN.md`, `patches/` and small work files.
      - Leave out its clone, board copies, gerbers and anything over about 300 kB. Kimi left four
        full clones, about 900 MB.
      - Shorten paths to `~/...` and check for data sheet text before committing.
      - Grade every finding against the data sheets before fixing anything.
- **A reviewer can misname itself.**  Kimi K3, run through the Copilot SDK, called itself
  "Claude (Fable 5)" and named its folder so (motor-pid round 1; Jason confirmed the model
  the next day).  Name review folders by what was run, not by what the report says, and
  before committing a review folder move out any datasheet text or page crops it gathered
  and shorten absolute paths in its logs. (PID motor board, 2026-10-24/26)

## Acting on review findings

- **A review package says what it leaves out.** A package of text files had the order's Gerber archive and the bitstream missing, because binaries were left out
  to keep it small; the reviewer rightly reported "the release has no Gerbers and no bitstream" as a major finding. The package now carries a list of every file of
  the release with its size and hash, the archive's members by name, and "not in this copy" beside each one left out. (ECP5-white-rabbit, Kimi K3.1 Pro's second
  review, 2026-12-24)
- **A reason why a limit may be passed is itself a sum: do it.** A table of design rules let a shorted output carry 52 mA where the driver's maximum is 50,
  with the note "a short pulls the supply down first". The reviewer did the sum: the supply's switch limits at 129 mA at the least, the short draws 105. The note was
  wrong and had stood through the author's own reviews, because it read like a reason. The cure was a resistor's value. Search the rules table for every
  limit set above the data sheet's and for every "except", and compute each. (ECP5-white-rabbit, 2026-12-24)
- **A threshold row is checked at its worst corner, not at its typical value.** A converter's enable divider started it at 5.94 V typical for a 6 V input; with
  the threshold's own tolerance (5 % in the table, 8 % in the text of the same data sheet) the start moved to 6.3 or 6.5 V. The row had passed because it was
  written with the typical figure. Each row for a threshold now has three numbers: typical, latest, and the input it must start from. (ECP5-white-rabbit, 2026-12-24)
- **A finding may hold two faults: answer each sentence.** A review's finding on eight chips' rotation ended "Also: the solder-mask web between the balls is 0.09 mm". The table of answers dealt with the
  rotation and called the finding done; the web was under JLCPCB's limit, and stood for two more days in files ready to order. Give every "also" a row of its own. (BenchPower, 2026-12-26)
  - **Read the reviewer's tables and dimension lists too, not only its numbered findings.** RabbitEars' table of answers had a row for each of 52 numbered findings. Two more faults, ground copper in front of the gold contacts
    and two parts in the mouth of the host's connector, stood as single sentences in a layout census and a dimension ledger, and were found again by the author after the order. (RabbitEars, 2026-12-26)
- **After the board is whole, go once through every chip's data sheet for its demands alone: "must", "required", "do not", "no more than", "recommended", and each footnote of the ratings.** Ask of each whether the board does it, with the pin's net and
  the part's value in hand. The blocks had been drawn from the same sheets and reviewed three times; this pass still found a converter whose coil gave less ripple than its control needs, a supply that rose in 46 ms where the chip behind it allows 20, 100 nF
  where 1 uF is "required", a negative rail that nothing held at ground at switch-off, and a power switch whose sheet asks for a diode wherever its output sees a coil. (CostasLink-FMC, 2026-12-29)
- **A review finding about an RF part's placement is a change, not a bench item.** (CostasLink rev A, 2026-10-29)
  - **Rev A:** reviewers flagged the decoupling distances before the order (REVA_CHANGES 35). They were carried as "to confirm", and the bench confirmed them.
- **Redo a reviewer's sum before using its number: the doubt can be right where the number is wrong.** A reviewer saw
  that a synthesizer's data sheet does not say in which clock tick a ramp's step takes effect, and that the start
  frequencies computed to hide its boundary spurs depend on it. True. It concluded that under the other reading "no
  exact quiet start exists": its second sum had N squared where N(N - 1) belongs. Counted cycle by cycle both readings
  have exact starts, 0.65 of a turn of the spur's phase apart. The answer was neither number: both candidates in the
  documents as conditional, and a function that turns the bench's measurement into the setting whichever way the part
  counts, tested against both. Its script was in its `work/` directory, which is why the slip could be found: ask
  every reviewer to leave its scripts. (DroneSAR, Kimi K3.1 Pro's review, 2026-12-24)

## Design review through Copilot CLI

- **Which outside reviewers to run** (one board, one round, so weak evidence; `design-reviews/EVALUATION.md`).
  GPT-6.3 Astra found both faults that changed the order, at 4,554 AI credits. Kimi K3.1 Pro found one of
  them and four true minor faults no one else did, at 8,544, with severities far too high. Grok 4.7 was cheap
  (2,275) and well calibrated but missed both. Gemini 4 Carbon delivered nothing (stopped by the quota before
  writing a finding). The author's own review, which read the gates' summaries instead of running them, said
  "order as is". Run Astra first; add Kimi or Grok as the budget allows. (CostasLink-FMC, 2026-12-16)
- **Four reviewers in parallel spent a month's Copilot credits and the additional budget in 67 minutes** (16,966
  credits, about $170). Two were stopped mid-run. One month of that plan's included credits holds one Astra run (about $46). Check the remaining credits first, run two at a time, and tell each reviewer to write every finding
  into its report the moment it is verified: Astra did and kept its findings; Carbon kept only a skeleton. (CostasLink-FMC, 2026-12-16)
- **At its highest effort a reviewer spends the budget on the first question.** Kimi K3 used $14.50 on one letter of a brief of twelve and parts of two others, and its findings table was still
  empty. Put first what nobody has looked at, and keep a dollar back: resumed with "no more checks, write up what you have", it gave seven true findings for $0.40. (ECP5-white-rabbit, 2026-12-29)
- **The author's review: run every gate and read its numbers.** "Every gate met" in a handoff is a claim about
  tools that can themselves be wrong (NaN, a stale constant, a skipped pin). Each outside reviewer who found a real
  fault found it by running a script and reading its output. (CostasLink-FMC, 2026-12-16)
- **Check the leftover findings, not only the severe ones.** After the round was graded, two agents checked the
  remaining 61 findings against the tree with file and line evidence (about 340 k tokens each). That found the jack's
  diode and confirmed the self-test path's isolation (62 to 86 dB against the board's own 100 dB), which the
  first pass had left "not checked". (CostasLink-FMC, 2026-12-16)
- **Give an outside reviewer a made copy, outside the repository, not a clone.** A clone carries the author's e-mail address in its history, and the chat log and the names of
  unpublished projects go to the model's host with it. `ECP5-white-rabbit/design_reviews/make_package.py` copies the committed files, the data sheets and the build logs,
  replaces names without moving a line, and refuses to finish if one is left. Started in a folder outside every repository, Copilot's sandbox could not write to the
  project, its `.git` or a sibling (tested), with no entry added to `~/.copilot/settings.json`. The smallest `--max-ai-credits` is 30. (ECP5-white-rabbit, 2026-12-24.)
- **Tell an order's reviewer how its files are written where one has misread them, and check a claim about a Gerber in the Gerber.** Of Kimi's two
  blockers on DroneSAR-C's release one was real and one was not: it counted the 1140 pad shapes in the legend file as ink, though each follows `%LPC*%`
  (clear polarity: KiCad's subtract-soldermask takes ink away there), and it cited a layer picture that draws the pads behind the legend. It also read
  `(size 0.8 0.6)` as text 0.6 mm high; KiCad writes the height first. Both reviewers spent a finding on hashes that did not match, because names had
  been replaced in their copy: the package now lists the hashes of the copies it holds. The brief names all three. (DroneSAR-C, 2026-12-24)
