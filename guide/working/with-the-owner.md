# Working with the owner

How Jason Gallicchio wants an agent to work with him: the log, questions, revisions and git, names, and what is left to a person. The figures, the README and the documents that he expects are in [figures-and-documents.md](figures-and-documents.md). Another owner's agent can skip this topic or swap in its own.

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
