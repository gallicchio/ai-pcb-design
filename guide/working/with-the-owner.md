# Working with the owner

How Jason Gallicchio wants an agent to work with him: the log, questions, revisions and git, the documents he expects, and what is left to a person. Another owner's agent can skip this topic or swap in its own.

## Log, questions and decisions

- **Log everything.** Each prompt goes verbatim, with minor typos fixed, into the
  project's `CLAUDE_CODE_CHAT.md`, followed by your response. Head each response with the
  real time range of the work. Put decision tables **in the response**, not only in a
  README. Responses show the renders as they were then, so the next prompt makes sense;
  include images only when they changed (Lorenz P7, P8).
  - The log lives with its board: `CLAUDE_CODE_CHAT.md` at the top of the board's own
    repository or, in a repository that holds several boards (as OpticsPCBs did), in the
    board's directory, never at the shared top level. A conversation belongs to its board. CostasLink's first response was written to the top level and
    had to be moved into the board's log (Jason, 2026-10-10: "They are specific to the
    project or the board, not OpticsPCBs as a whole").
- **Questions.** Ask in the chat and in a temporary `QUESTIONS.md`; he answers in
  `ANSWERS.md`. Both are gitignored. Check them when you can (ECP5 P1).
- **"Go all night".** Keep going, log progress in the chat as you go, and write findings
  down before a session or the power could die (GPSDO r28). Do not stop to ask what you
  can decide; record the decision and why.
- **Be opinionated.** Recommend, with the trade-off stated; do not survey options you
  will not pursue (GPSDO P14).
  - **Every question put to the owner carries a recommendation, the yes-or-no ones too.** A report ended with two
    numbered decisions: one with "my recommendation is ...", one a bare "should I ...?". The answer was "Yes, I'll take
    your recommendations", which settles the first and leaves the second to be read either way. The agent took the
    narrow reading, said so in its reply, and gave the missing recommendation then: a round trip that one more
    sentence would have saved. (a private radio project, 2026-12-30)
- **A figure from an agent's hand-back goes to the owner as "by its author's account" until a second pair of eyes has read it.** A coordinating
  session told the owner that a new limit "sits exactly on the longest packet", from the hand-back alone, and had to take it back twenty minutes
  later. Name the check that is still open in the same sentence. (a private radio project, 2026-12-31)
  **A reader's report is read before it is passed on.** Check a sample of it against the files before one of its sentences goes into a page or into
  the next author's brief. Of four faults that one reader of a project's pages named all held, but one of them, 300 against 350 us, was two true
  statements, and the page now gives the sharper one. (a private radio project, 2026-12-31)
- **Work a remedy out before you recommend it, or call it a guess.** Asked whether a link's error correction was enough, the agent named a code over
  whole packets. Twenty lines of arithmetic, minutes later, showed two things that the sentence had not: where half of the packets are lost no code of
  that cost helps, and a block of eight packets makes a command wait 320 ms. The advice had to be corrected in the same conversation. Put a remedy to
  the owner with its table and with what it costs in time. (a private radio project, 2026-12-31; computed)
- **Every request is a lesson.** When Jason asks for something on one board it goes into
  this guide at once, as a rule with its reason, so he never asks for it again on the
  next board (ECP5 P26: "Put this requirement and lessons on how to do it in
  CLAUDE_PCB.md. Do that for all such requests and lessons").

**Log every prompt, including the short and procedural ones** (DroneChirp-TXR, 2026-11-25)

- A one-line instruction ("wait until 14:00", "keep going") changes what happens next. It goes in CLAUDE_CODE_CHAT.md
  like any other prompt. One was missed here and recovered from the transcript two days later. (DroneChirp-TXR, 2026-11-25)
- **When a project starts from earlier work in the same session,** log the prompts that led to it as a prologue above
  Prompt 1, with pointers to where their answers live. (DroneChirp-TXR, 2026-11-25)
- **Check the log against the transcript** now and then: each typed message should match a logged prompt. (DroneChirp-TXR, 2026-11-25)
- **One conversation that plans several boards is kept whole in a `shared/` directory that is byte for byte the same in
  each board's repository.** Jason (2026-12-23, three holiday boards planned together and then designed in parallel):
  "Where do we log this 'high level for 3 boards' stuff, and where do the logs for the individual board start? I'll
  let you decide". What was decided:
  - `shared/CHAT.md` holds the planning conversation, prompts and responses, numbered S1, S2 and so on. `shared/`
    also holds what the boards have in common (the family plan, research they share) and `check_shared.py`, which
    fails when the copies differ.
  - Only the coordinating session, started in the parent directory, writes to `shared/`, in one repository, and
    copies it to the others at once. A board's own session never edits it.
  - Each board's `CLAUDE_CODE_CHAT.md` opens with a pointer to `shared/CHAT.md` and starts at Prompt 1, the first
    prompt typed in that board's own session. A later prompt that concerns all the boards goes to the coordinating
    session and into `shared/CHAT.md`.
  - The day before, two bench boards had the planning prompts quoted as a prologue in each board's log, with the
    answers in a private directory. That still suits a plan that cannot be published. When every board is public,
    one shared file keeps the answers with the prompts.

  (three holiday boards, 2026-12-23; a convention chosen at the start, not yet tested by a hand-off)
- **In a repository that will be public, a prompt that names a private project is logged with the name replaced,
  and the owner is told.** "Verbatim" and "nothing private in a public tree" met when a prompt gave the path of a
  private board as a source of lessons. Both words of the path were on the private overlay's deny list: read
  `private/denylist.txt` whenever a prompt names a project you have not seen in a public place. The log got "[a private project]" in the path's place, the response called it "the private board
  you pointed to", and the real path went into the agent's own private notes for the next session. Nothing had
  been pushed, so the owner could still choose otherwise. (DroneSAR, 2026-12-23)
  - **The same holds in a private repository whose rule is "no names": a prompt that gives a git remote's address
    carries the account name.** One was logged verbatim and committed before the rule was remembered. The address
    was replaced by a note in brackets, the unpushed commit amended, and `git log --all -S<name>` showed that no
    reachable commit held it. Run that search on a private repository before each hand-off, for every word its
    notice forbids. (a private radio project, 2026-12-30)

## Figures that outlive the conversation

- **Every image and infographic shown to the user goes in the repo**, under docs/ (build/ and scratch are ignored or
  temporary), with a README naming each file. Give the user the path. Publish decision pages as a self-contained HTML
  that opens from disk (data inlined), plus a PNG of each chart. DroneChirp-TXR: tools/decision_page.py,
  tools/placement_crop.py. (DroneChirp-TXR, 2026-11-22)

**Figures must outlive the conversation** (DroneChirp-TXR, 2026-11-24)

- **Name what is compared, not when.** "Today's designer" against "the new generator" means nothing a year later.
  Name each technique by what it does, its file and its date: "flat-band design (sim/onebit_spectra.py, 2026-11-22)"
  against "filter-weighted design (sim/pattern_gen.py, 2026-11-24)". (DroneChirp-TXR, 2026-11-24)
- **Put the conditions in the title:** board revision, filter, rate, period, models. (DroneChirp-TXR, 2026-11-24)
- **Define the metric on the figure,** not only in the README. (DroneChirp-TXR, 2026-11-24)
- **The same names go into the data files' keys** ("old"/"new" in a JSON is as bad as in a legend), so a figure
  redrawn from them later still says which is which. (DroneChirp-TXR, 2026-11-24)
- **Check the rendered PNG for clipped titles and notes** before sending it (DroneChirp-TXR, 2026-11-24), and let the
  script look first. A save helper can ask the renderer for every text's box, refuse a figure whose text leaves the
  canvas, and name any two labels that overlap: `text_faults` and `save` in DroneChirp-ECP5's `tutorial/style.py`
  refused the heated-zone slide three times running for labels off its right edge (2026-12-28). It does not see a
  label lying on a curve or beside a tick label, so the look is still owed: that evening's budget chart had group
  names over its tick labels and passed the check.
  Look again after every change of words: a longer label leaves the figure, covers a trace or meets its neighbour. Longer names put in the old places
  made 205 faults in seven pictures. (a private radio project, 2026-12-31; counted by the pictures' own script)
  **Let the script refuse a name that lies on a line.** matplotlib gives both in pixels: `text.get_window_extent()`, and the line's points through
  `get_transform()`; mind steps and arrows. Such a test named faults in 8 of 13 pictures at their first drawing. Names that reached out of their panel
  it did not know until somebody had looked. For boxes and arrows some 15 lines ask the same: each text in its box, no line through a text; and let
  the legend say which end of an arrow waits. (a private radio project, 2026-12-31)
- **Write the page the collaborators need while you wait on them** (same day). The order waited on collaborators
  for the detector inputs and trigger outputs, with nothing sent to them. One page fixes that: each circuit as
  fitted, with numbers from the data sheets; the part swaps that change it without a new layout (bridging a
  divider, high impedance, AC coupling, 47 ohm source termination for an input that does not terminate the cable);
  and the questions whose answers decide the order. Writing it found three stale lines in the plan. (CostasLink-FMC, 2026-12-10)
- **In a figure, mark the choice that the text states.** A grey band stood at the largest usable level, and the text named the middle of the range. A fresh
  reader saw it at once; two authors' looks had not. (a private radio project, 2026-12-30)
  Never copy a caption from the text of a plan. One said "levels in dBm, out and in" under a chart of gain in dB of the receive path alone. Read each
  caption beside its picture once, at the end, axis by axis. (a private radio project, 2026-12-30)
  **Draw first, look, then write: a caption written before its picture is a debt.** A front page described a redrawn diagram before it was redrawn;
  committed at that moment, the two would have disagreed. And read a rule at its source before you name a threshold in a label: a survey took a line
  at 10 % for a program's limit, which was 16 of 64. (a private radio project, 2026-12-31)
- **A limit line is in the units of the curve that it crosses: compute it in the script from the goal.** "49 dB down is enough" was the wanted
  distance between a harmonic and the signal, drawn over curves that show what a filter lets through. The signal loses 2 dB on the same way, so the
  line belonged at 51, and one filter that seemed to touch it missed the goal. The table beside the figure had been right all along: let the script
  check that both name the same offenders. (a private radio project, 2026-12-31; computed, found by a second fresh reader)
- **Say what the thing is, then its letter, wherever it is named: "the 16 W amplifier board (board B)".** In every paragraph, table row, title and
  label, and not once at the top, because a reader comes in by a search, a link or a picture. The owner skimmed the front page of a project and could
  not tell what its tables were about; each name was right, and every check had passed. (a private radio project, 2026-12-31)
  - **In a figure name a part by what it does, and put its reference into the foot line.** "U203 114 K" tells a reader nothing; "0.5 W amplifier +114
    K" is the result itself. A cable's label names both of its ends.
  - **A label must not point outside the picture.** "Not used in this test" asks: which test?
  - **Keep the words in one table that pictures, pages and checks all read, and let the tool refuse a bare letter,** with a planted one in its
    self-test. A rule that is only written down is forgotten with the next label. Whether a label is understood no check can say; a reader who has not
    seen the project can.
- **A figure must be readable with its caption covered: ask of your own whether you could name every trace.** Two plots had passed "no text leaves the
  figure" and their authors' looks, and the owner could not read them. (a private radio project, 2026-12-31)
  - **The title says what to take from the plot,** and names the board in words. The solver's details go to a foot line; a title that names the axes
    repeats the axes.
  - **A result in a title is a promise: name its subject, and hold it to its row.** "0.5 dB to spare" was true of a transistor and not of its board,
    which has 0.1; "26 W of heat" was one part's, and the board's is 42. Three of 18 titles. (a private radio project, 2026-12-31; computed)
  - **Bars and legend stand in the order of the quantity that the figure is about, and the script asserts it.** One plot listed its curves as the
    program defines them, while the bars lay by length. Where curves cross, say at which x the order is read.
  - **Label each trace at its end, in every panel, with an arrow to a marked point where the place could be mistaken.** One plot wrote each name over
    the point where its curve crosses 10 %, which is where the neighbour still stands at 100 %. One legend between two panels is seen from neither.
  - **Curves that lie on each other get one label that says so.** Two labels, or a legend of four colours, make a reader look for a line that is not
    there.
  - **A curve is named by what it is** ("filter for 300 to 415 MHz") and not by its code, an axis by its quantity and not only its unit.
  - **Then lay the caption beside the picture and compare.** A reader who did both had a finding on 21 of 30 pictures: a wrong number, a curve that
    ended 1 ms before the time in its caption, four names for one amplifier, an empty place that everybody would have taken for another one. (a
    private radio project, 2026-12-31)
- **A picture that explains takes its numbers from the file that publishes them, and a check says without drawing whether it still shows today's.** An
  overview had six numbers typed in. Rewritten to read them by key, it needed a row for "19 dB or more weaker to the rear", and the row said something
  else: 18.6 to 26.7 dB, and only straight back; the strongest direction of the rear half is 2.4 to 6.9 dB down. The label had come from the memory of
  a rounded sentence, and 18.6 is not "19 or more". (a private radio project, 2026-12-31; computed)
  Then look at it more than once. Five such drawings for a tutorial had passed "no text leaves the figure", and in four of them labels lay on each
  other, on a curve or on an axis. Where two labels must share a region, give each a row of its own and a white ground. (a private radio project,
  2026-12-31)
- **Design a picture for the width at which it is shown, and look at a copy of that size before you accept it.** A sheet 2400 pixels wide on a page
  900 wide is scaled by 3/8: a name needs 50 pixels to be read there at 19, small print 30 for 11. (a private radio project, 2026-12-31)
  A picture too tall for the page is not read either. Cut out the two frames that carry the thought and print them again, found by their numbers and
  not by millimetres. (a private radio project, 2026-12-31)

## Revisions, git and licences

- **Rev A until ordered.** It stays "rev A" until Jason pays a fab. Then:
  - lock it: a git tag, a `<board>-revA.zip` of the project and `mfg/release/`, and
    SHA-256 sums;
  - start `REVB_CHANGES.md`, applied all at once (Lorenz P2, GPSDO P37, P42).
- **Before a first order, say what rev A is worth if it misses: Jason sets the quantity from that.** His words
  (2026-12-22, on a bench switch matrix): "If we're sure we'll get back a useful thing, even if it's not optimal, I'm
  happy to do 3 or even maybe 5 in revA. If I'm probably never going to use these once we are quickly forced to do a
  revB, I'd only go with 2." So:
  - design rev A to stay useful when a figure falls short (a loss that calibration corrects; a board that still
    serves beside its rev B because the connectors and commands did not change; a self-test that says which
    functions work);
  - before the order, write one page: each way the board can fall short, what it is still good for, the evidence,
    and the price of 2, 3 and 5. Recommend a number.

  (planning a bench switch matrix, 2026-12-22; a request, not yet carried through an order)
- **Git: in a board's own repository, commit often and push at milestones** (Jason,
  2026-12-22, making CostasLink-FMC's and DroneChirp's practice the default; before that,
  Halloween board, 2026-10-07: "Commit as you go. You are the only one on this repo, so use
  git"). A board's own `CLAUDE.md` or `AGENTS.md` may say otherwise, and it wins: GPiBridge
  asks for neither unless asked, and on ECP5-2ADC-2DAC Jason pushes. Most of these repositories
  are public, so a push publishes: check for private paths and names first. In a repository
  shared with other projects (OpticsPCBs), do not commit or push unless he asks, and never
  commit another project's files.
- **Ask which boards were really made before writing anything that protects the old revision.** "The nine boards were ordered" stood in a project's documents,
  so a rev B grew an archive, driver profiles and warnings for nine rev A boards; two had been made, and only one of those had been tested. Ask it with the
  first question of a new revision: which boards exist, how many, which are tested. (Jason, 2026-12-30: "Only AMOD-A and AMOD-P were manufactured."
  "All of the others don't need any older version supported.")
- **Work goes into `main`; do not park it on a side branch to wait for an answer.** (Jason, 2026-12-26:
  "Any other branch will almost certainly go unnoticed and ignored and will diverge from main, which is
  the only branch I look at.") Two sessions had each put a proved correction of a solder-mask fault on a
  branch and left the faulty release on `main`, the only place he looks. If the choice is his to
  make, put the version you recommend on `main`, say at the top of the hand-off what the other choice is and how to
  go back, and ask. A branch is for an hour's work in a work tree, merged the same day. Merging is not
  pushing and not ordering: those still wait for his word.
- **Open source by default, permissive** (GPS adapters P2, 2026-10-08: "This is going to be
  an open source project with permissive license"). A new repository gets `LICENSE`
  (CERN-OHL-P-2.0 for the hardware, MIT for the scripts, the third-party notes) and
  `LICENSE-HARDWARE.txt` in its first commit, as GPiBridge has; the schematic's title
  block and the board's back say which.
- Licence: CERN-OHL-P-2.0 for hardware, MIT for software (LICENSE and LICENSE-HARDWARE.txt), unless Jason says
  otherwise. (Jason, DroneChirp, 2026-11-26)
- **Snapshot before a rebuild when nothing is committed.** Rev B rewrote the outline, the placement and four schematic
  sheets of a project no one had put in git. A tarball of the sources and the board (archive/, git-ignored) is the
  floor. (DroneChirp-TXR rev B, 2026-11-23)

## Naming boards and tiles

- **Give a new board a new name.**  AMOD-2 became PhMOD; the new passive board took AMOD-P2, not the freed AMOD-2,
  because the commits, the tutorial and the chat log mean the physics board by the old name. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
- **Give a family of boards one letter each, and name a tile by its letter and a number, in lower case.**  Jason
  (AMOD-and-RFMOD Prompt 19): "If we can have a nice, well justified single-letter designator for each board, it would make
  everything much more clear", and "D11, Q11, C11, etc look like a reference designators for diodes, transistors, and
  capacitors.  d11, q11, and c11 don't look like obvious electronics or PCB things."  The letter is the initial of what
  the board is about; board names keep their capitals, ports are capitals, titles mixed case. (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **A rename must never move a name onto something else.**  Keep every letter on its board and retire, never reuse, the
  names that go: then a reference missed in the update points at nothing instead of at the wrong tile.  Reassigning A
  from the active board to the passive one, or renumbering a board with gaps, would have turned every stale "A4" or "R5"
  into a silent error.  Avoid letters that already mean something on the boards (s11 is a reflection coefficient) and
  letters that read as digits (i, l, o). (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **Short codes collide as soon as pages are read together: give the codes of a page a form that no other page uses.** In one project the same letter
  and number stood for a filter's band and nearly for a board, another pair for a review's finding and an antenna, a third for a bit of a port and a
  board. Nobody who wrote one page saw it. A script that explains the boards' names in the text put an antenna's name behind a finding, and that
  showed it. Now a finding is written with a hyphen and a bit as "bit 1". A plain word can collide as well: "cell" was a circuit, the area of a
  network and a part of a battery on one page, and a reader who knew nothing of the project put that first among 79 findings. (a private radio
  project, 2026-12-31)
  Where letters already name boards and rows, number the steps of a plan with digits only. (a private radio project, 2026-12-31)

## README as a showcase

- **Content:** (Jason, DroneChirp, 2026-11-26)
  - 3D renders of the board (top and bottom) and of its enclosure, if it has one;
  - a short motivation;
  - a specs table: target, simulated (with the tool and file it came from), and measured (TBD until bring-up);
  - a gallery of the interesting schematic, PCB, simulated-spectrum and 3D-EM figures, each with a 1-3 sentence
    caption written for someone in the field who might dig in or get in touch.
- **A front page opens with one sheet that shows every part alone under its name.** Each part fills its tile, with the name in large type, one line of
  plain words and a scale bar of its own. It is the key to every table and label that uses a short name, so it stands before the first of them: on one
  page the pictures of the boards came two thirds down, after every table that named them. Nothing refers to a thing by its position ("the third
  figure") or by "this". The first screen also says what was reached, with one or two numbers, and how to read the page in a hurry. (a private radio
  project, 2026-12-31; from the owner's reading and a reader test)
- **A table of 47 rows is not read; seven small ones are.** Group the numbers by the question that a reader asks (how far, how strong, how fast, from
  which battery, at what price), and give each group its common conditions once above it; four rows had repeated one paragraph of conditions, up to 94
  words each. Explain a word before the table uses it. The short words of the front page are held to the long row that they shorten by a check. (a
  private radio project, 2026-12-31; found by a reader test)
- **Credit and contact:** "Designed by Jason Gallicchio and Claude", linking CLAUDE_CODE_CHAT.md, and his contact
  line at the very bottom. (Jason, DroneChirp, 2026-11-26)
- **Upkeep:** keep a script (`tools/readme_figures.py`) that regenerates the renders from the current board, and
  refresh them at every release. Keep every number sourced, and say plainly what is still open. (Jason, DroneChirp, 2026-11-26)
  **Let a check ask whether the pictures are of the present board:** the render script writes the board file's hash (without its `uuid`s) beside the pictures, and the
  README's number check compares. Without it a README showed yesterday's board for a day: a limit on the silkscreen that had just been found wrong and corrected, and
  the old revision's name on the back. (CostasLink-FMC, 2026-12-29)
- **A picture that shows what the thing does needs a scene, not only KiCad's render of the bare board.** Blender, run by a script from the
  design files, with the printed parts, the light and the motion from the simulation (EGGdy Currents, 2026-12-24, `tools/render_scene.py`). What cost time:
  - KiCad's `pcb render` shows the copper pink through a white mask, whatever the stack-up's colours. Paint the board yourself from its copper,
    mask and silkscreen layers.
  - A board cut out of a panel can lie off its A4 page, and a PDF plot of it is then cropped without a word. Plot a copy with `(paper "A2")`.
  - A part whose STEP model has no colours comes out white in the `glb` and looks missing. Give such parts a colour.
  - Debian's Blender 5.0.1 is built without a denoiser, and `use_denoising` then does nothing and says nothing. Dozens of small lamps (LEDs) stay
    grainy at any patience: work out their glow on the board as a picture, use it as emission, and keep the lamps off the board by light linking.
  - Say under the picture that it is rendered, and what in it is simulated and what was chosen for the view.
  - **Let the firmware's simulator set the scene.** BenchRF's README prints four commands; its `tools/render_board.py` sends the same four to the simulated board, takes the
    lights' colours from what it drives them with, and makes the copper glow between the switches it closes. The script says so when the README no longer shows
    those commands. The picture then cannot claim what the firmware does not do. (BenchRF, 2026-12-24)
  - A light made bright comes out white. An emission of 1.5 to 2.5 on a black, dull surface keeps its colour under Blender's AgX; at 18 all of them were white. (BenchRF, 2026-12-24)
- **A tutorial teaches the technique first; the board gives it numbers and a destination.** A README's "how it works" had grown simulated
  results, margins and audit findings into every step. The owner, preparing a talk for physicists who had not built radio electronics: "Maybe
  less in the way of detailed simulated results, and more in the way of tutorial educational explanations for people learning about these
  techniques for the first time. This PCB can serve there mostly to give those tutorials specific numbers and a specific destination."
  (Jason, DroneChirp-ECP5, 2026-12-28)
  - Each step became "the idea", written for someone who has never met it, and "on this board", with the slide and the numbers.
  - The margins, the assumed values and the audit's findings moved to one linked page (`docs/TUTORIAL_NOTES.md`). The script that holds the
    README's sentences against the pictures' numbers reads that page too, so a moved sentence stays checked.
  - He also asked for "animations and explanations of the basic processes that the PCB implements, from concept to what's happening with
    bits and over the air". One animation teaches one process, from its simplest case, one thing added at a time, with a caption that says
    in words what was added. `tutorial/anim.py` there draws frames with the stills' own style and models, refuses text that leaves the
    slide, and writes a GIF for the README, an MP4 for a talk, a still of the last frame, and a sheet of six frames to look at.
  - Then give it to a fresh reader with every picture, and ask for five lists: numbers that disagree, wrong physics, terms used before
    they are explained, pointers to the wrong section, faults you can see in the pictures. Six minutes of one agent on 26 clips and 37
    slides found some 50 points. They included an animation that contradicted the slide under it, a limit with its bandwidth counted
    twice, and "nothing steady oscillates that fast" in a talk for radio astronomers. Check each point at its source before changing
    anything: a few were not faults. (CostasLink-FMC, 2026-12-28)
  - **And give the README, alone, to a reader from the audience's own field who must say back how the thing works, marking each guess.** The guesses are the page's holes.
    A quantum physicist's reading found the first one in the first minute: the page said "whoever answers fast enough must be there", which two accomplices with
    ordinary messages disprove, and never said that this is what the photon is for. It had passed every reader of the tutorials, because they had read the
    tutorials. (CostasLink-FMC, 2026-12-29)
  - **The first picture stands in the first section.** The owner asked for more pictures near the top of a tutorial whose first one came after 119
    lines and two sections of formulas. A law that a paragraph explains gets its drawing beside that paragraph. (a private radio project, 2026-12-31)
- **A field solve of the board's own copper makes the best film of what a signal is, once it is drawn as a voltage.** For people who had never met a wave on a
  circuit board: 24 mm of a 5.8 GHz receiver from above, the wave running through filter, amplifier and balun into the mixer, one part after another, with one sentence
  each. The solver's field jumps wherever the ground under a pad is opened, and a newcomer reads that as a fault of the board. Multiply it by the distance to the
  ground, fitted for each opening so that the voltage has no step. Store the field small (one complex amplitude per point; every frame is made from it: 130 kB).
  **And films from several folders that go into one folder for the talk need one name each:** a second `echo` was about to write over the first tutorial's film.
  The script that lists the slides now refuses a name used twice. (DroneSAR, `tutorial/anim_board.py` walk_in, 2026-12-28)
- **Let the program that saves a film pace its captions and refuse a text that leaves the picture.** A fresh reader could not finish the captions of eleven films. The saver now counts the words, holds each caption for its words
  at 3.5 a second, and stops on any text that crosses the edge; nobody has to remember either. Then look at a sheet of frames all the same: a label lying on a curve passes both. (DroneSAR, `tutorial/draw.py`, 2026-12-28)
- **The schematic in a README: a page a picture, small enough for git.** GitHub shows a README's PNG at once and a ten-page PDF only page by page. `pdftoppm -r 150` on KiCad's PDF, then 96 colours with PIL's
  `quantize` and no dither: about 220 kB a page, 1 mm text readable, 2.3 MB for ten pages up to 866 mm wide. With 32 colours thin green wires turn grey. If `.gitignore` names such
  pictures, the README's links work here and are dead on GitHub: `git ls-files` every linked file. (a private radar receiver board, 2026-12-29)
- **Check each README number against its source, not against your own notes.** Three of mine were wrong (CostasLink-FMC, 2026-11-26):
  - threshold steps "under 1 mV" (the DAC's step is 1.2 mV over 5 V);
  - "10 dB of gain to spare" claimed for both chains, where only the transmitter's was documented;
  - an older power figure left in the design notes.
  - **Then let a script hold them:** a table of sentence (a pattern), true value and the file it comes from, run at every build, with each number
    planted one too high. BenchPower's `tools/readme_check.py` has 26. **Before correcting a count, run the thing it counts:** "12 steps run on the simulated
    board" was right although 15 are written, for 3 need a hand-held meter. (BenchPower, 2026-12-29)
  - **Ask of each headline load whether the firmware allows it.** "110 C with three supplies at 60 W and 5 V at 8 A" was 248 W by a budget that stops
    at 228: a sound bound, but the page has to call it one. (BenchPower, 2026-12-29)
  - **When a text is finished, look up each of its claims again, not only its numbers.** Of about 25 in one board's document
    six were wrong or too strong: a delay "of microseconds" that the filter's own resistor and capacitor make 1 ms, a
    reference's accuracy taken from another version's table, "no stock anywhere" (seen for one part at one shop), an
    intercept point, an isolation figure, and an efficiency without a source. (a private radio project, 2026-12-30)
  - **Take a result from the published number, not from a hand-off's prose.** A decision table said "now 3 to 6 s" for a case in two of three
    timetables; the number published for all three was 3 to 22 s, and the first stood in a shared page for some minutes. Name the number's key beside
    the sentence. (a private radio project, 2026-12-30)
  - **The summary on the first screen is the part that no generator wrote.** When a parts list changed, the price in a front page's tables followed,
    and the four typed lines above them kept the old one. A script now refuses a number on the first screen that no row of the page's tables holds. It
    found a second one at once: 0.3 where the row has 0.32. (a private radio project, 2026-12-31)
    The same for prices: a check now wants every price outside the generated tables to be one of the tool's own sums, and it first plants a stale
    price and looks whether that is found. Leave counts of parts out of the set that it compares with. A board has 425 pieces, so "US$ 425" would have
    passed. (a private radio project, 2026-12-31)
  - **A summary of a list goes stale first: let it link and not count.** A page that summed up the test lists still counted five measurements, named a
    step after which a board may be connected that is not the one on the board's page, and said "on every channel" where 86 of 125 is right. (a
    private radio project, 2026-12-31; read)
- **A 3D model that stands in for the ordered part must match it on all four sides, not only in pins and shell.** A Molex USB-A body reached 1.2 mm
  further back than the Connfly part and hid the print "5V 2A" in every picture, though on the board it stands clear. Hold print against the maker's
  drawing, and cut the stand-in to it. (BenchPower, `tools/render3d/scene.py`, 2026-12-29)

## Documents for a student and an assistant

- **A repository is written for two readers: a student, and an AI assistant that the student points at it to ask questions at every level,**
  from first principles to price, manufacture and use. The owner's request, for a project that is written up as a
  tutorial and a complete worked example (a private radio project, 2026-12-30). The assistant may read the text and not
  the pictures, may open one page and not its neighbours, and repeats a sentence in the tone in which it finds it. So:
  - **Every document opens with three things:** its status (which of its figures are measured, simulated, computed or
    assumed), who it is for, and a short list "Questions this page answers".
  - **An index page maps questions to pages,** and a glossary explains each term in one place.
  - **A figure never carries a fact alone.** One or two sentences under it say what it shows and give the numbers to take
    from it.
  - **A schematic page has its blocks described in words, and the circuit also exists as text:** the netlist, or the
    model it is drawn from.
  - **Facts stand in tables, with units and a named source,** and each number has one home that the other pages link to.
  - **Each board's page has sections for** its cost (1, 10 and 100 pieces, with the date of the prices), how it is made and
    tested, how it is used, and what is not known.
  - **Say plainly what does not exist yet.** "The board switches in 2 us", of a board that nobody has built, comes back to
    a student as a fact.
  - **Check it with a script, and plant faults in the script.** One that asks each page for a status line, its list of
    questions, a sentence of at least 60 characters under each picture, links that lead somewhere, a line in the index,
    and a board's page for its sections on cost, making, use and what is not known, found 35 faults in 15 pages on its
    first run. Writing the missing sentence under one picture showed that the picture was two revisions old: a block
    diagram with two amplifiers where the schematic had one. The script's own first planted fault was missed (a caption
    removed: the next paragraph counted as the caption). (a private radio project, 2026-12-30)
  - **Then let a fresh assistant be the reader.** One sub-agent with no context answered 35 of a student's questions
    from the repository alone, naming the page for each answer, and listed where pages disagree. In seven minutes: 31
    answered, 37 disagreements, 8 sentences bolder than the work allowed, two pointers to pages nobody had written,
    24 words used without explanation. Most disagreements were an older value of the shared specification living on in
    a page that had quoted it. The worst was between two true pages: one computed 54 km of range from the power, another
    limited a cell to 30 km by timing, and an assistant reading only the first would have told a student 54 km. Cures
    that held: the generator of the range figure applies every limit and writes the one table; the page checker got a
    list of outdated wordings of shared values (allowed where the paragraph says "the first plan" or "was") and tests
    pages and paths named in code marks, which a link check does not see. (a private radio project, 2026-12-30)
  - **Ask the questions again after the cures.** A later reader without context got 44 of them, answered all, six only in part, and listed 28 places
    where two pages disagree: a page of numbers older than its newest source, six sentences that still called a program "not built" days after it was.
    Each page had been true on its own date, so no check had seen any. Its answers are kept as a page, and a check holds every number in them to the
    row that they cite. (a private radio project, 2026-12-31)
  - **And let one read the front page as a person who skims:** once from top to bottom, then each picture with its caption covered, writing down every
    name, code and reference that it cannot resolve where it stands. One such reader (an AI agent, not a person) had 79 findings, each with a line
    number and a proposed wording: names used 50 lines before they are explained, captions that leave out one curve or the picture's bad news, and one
    piece's state told in four ways ("designed", "specified and not built", "being built", and as a test result). The page was rewritten against the
    list in one pass. (a private radio project, 2026-12-31)
  - **Define what a column means, not only its name.** A parts list had a column "not fitted" holding the names of
    further, empty places for the same part; the cost tool of another author read any entry there as "this line is not
    fitted" and dropped four lines and ten pieces. The reader test found it by counting. (the same project)
- **Let one tool write the cost tables from the boards' own files.** Fix in the shared specification which files every
  board's folder holds (a parts list with fixed columns, a cost file, an outline file with connectors and heights), and
  one roll-up reads them all: parts of each board at 1, 10 and 100, its five dearest lines, each unit, a system. Its first
  run showed what no page had said: the hub's sum left out its three radio modules, and the mast antenna's two bare
  boards cost twenty times its parts at the one public price that was read. Print beside every sum what is not in it;
  "nothing known to be missing" was the tool's first wording and was wrong within a minute. (a private radio project,
  2026-12-30)
  Ask for each field in a form that the tool can add up. Six boards published the price of their bare board: three as a pair of numbers, three as null with
  the price in a sentence, because the specification had asked for a range from two makers and only one price could be read. Say what to write then: the same
  number twice, and a note. (a private radio project, 2026-12-30)
  A board's list can hold a part for each of two candidates, and a sum must take one. A system's cost counted the bought module at the dearer
  candidate's price and also the attenuator that only the cheaper one needs, US$ 25 too many. Leave the other's parts out by part number, with the
  reason beside them. (a private radio project, 2026-12-30)
- **Give each piece of work one file of numbers, and let one tool write the page of numbers from all of them.** Each author keeps a JSON file: key,
  value or low and high, unit, conditions, a status from a fixed list (measured, simulated, computed, data sheet, decided, assumed, price), the source
  file, the page. The tool refuses a row whose source or page does not exist, and its self-test plants 15 kinds of fault and must see each. The first
  day found:
  - a headline of 1,312 channels that was one mode's allowed list, where the total is 1,319;
  - a row that put a 30 km path beyond the horizon, when only the longer range that the power alone would give was beyond it;
  - the word "assumed" on the receiver's sensitivity at the antenna jack, which the status column forced, and which led to the finding that no data
    sheet gives the bare radio chip's noise figure.
  (a private radio project, 2026-12-30)
  **A published row is read alone.** "From the ratio above" was right in the script and wrong on the page that shows one row. The tool now refuses
  such words, other rows' names, and a board's letter without what the board is; the rows of the day before would have failed at 43 places. (a private
  radio project, 2026-12-31)
  **A page that others cite by key shows the key.** Pages sent their reader to a row by its key, and the page of rows did not print the keys, which
  stood only in the file behind it. One more column cured it. (a private radio project, 2026-12-31)
- **A page of reasons says more than its sources on the first draft: give every row the place where it is shown, and open that place for every row
  before the commit.** A page on why each choice was made had a dozen statements or more corrected in this way. One compared the design with two chips
  whose data sheets nobody had read. One explained a board's size by a guess, when the documented reason was the largest board that makers offer. One
  wrote "30 km across" for "30 km from the hub". (a private radio project, 2026-12-30)
  Test the reasons, not only the design. One row was to say "wide, therefore wide-band"; a second solve at a quarter of the width showed that width helped
  only at the band's edges. One extra coarse run a reason is cheap. (a private radio project, 2026-12-30; simulated)
  A changed input tests a reason for nothing. A level was explained by "22 dB between the antennas"; the isolation became 27 dB, and the level did not
  move by 0.1 dB, because the amplifier in between is at its limit in both cases. The sentence had been wrong all along. (a private radio project,
  2026-12-30; computed)
- **In a page on use, mark every step designed, simulated or not built, and look each claim up again before the
  commit.** Seven claims of about 40 in a first draft did not match the boards' pages: where a key is stored, a fuse's
  cut-off, the power classes, two row numbers, a section number, a boot note. (a private radio project, 2026-12-30)
- **A limit or a piece of history quoted from memory costs half a minute to read at its source.** A fetch agent given
  the address and three exact questions returned a regulation's table rows, a standard's sentences and a patent's
  wording; the pages then cite paragraph and date where they had said "remembered". One remembered reason was not in
  the standard as stated, and the page now quotes what the standard does say. (a private radio project, 2026-12-30)
  A program's constants too, also when you wrote it an hour ago. Of five in the first draft of one page three were wrong: 5 for 6 ppm, 2 s for 20 ms,
  ten minutes for an hour. (a private radio project, 2026-12-30)

## Tasks left to a person

- **Minimise what Jason must do beyond uploading the JLCPCB order,** even at some extra
  cost (Halloween board, 2026-10-07). Every extra step lowers the odds that a deadline
  project is finished, most of all steps that depend on each other: printing, ordering,
  gluing magnets.
  - Prefer what JLCPCB makes and fits: PCB parts instead of printed ones, connectors
    instead of wiring, break-away tabs instead of separate orders, SMT standoffs
    instead of stick-on feet.
  - What remains goes on one list, and one print plate with no supports.
  - Count the steps in the plan, and say which depend on which.

**Keep a list of what only a person can fetch** (DroneChirp-TXR, 2026-11-24)

- Some sources refuse automated fetches (403s, bot checks), some time out, some sit behind a sales contact, and some
  facts live only with another team. Each project keeps `docs/TO_FETCH.md` for these. (DroneChirp-TXR, 2026-11-24)
- **Add an item the moment a fetch fails** or a fact needs a person. Give it a link, what to look for, what it unblocks,
  and where to put the file: papers in `docs/papers/`, vendor files in `datasheets/`. (DroneChirp-TXR, 2026-11-24)
- **Mark the items that block work now,** so a short session at a real computer goes to them first. (DroneChirp-TXR, 2026-11-24)
- When an item comes back, read it, redo what depended on it, record what it says in the document that uses it and in
  CLAUDE_CODE_CHAT.md, and delete it from the list. The list holds only what is still outstanding (2026-11-25). (DroneChirp-TXR)
