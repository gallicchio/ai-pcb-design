# Several agents at once

What goes wrong when several sessions or sub-agents share a computer, a working tree and a design: who owns what, how figures and files pass from one to the other, and what is read before it is committed.

## Several agents at once

- **What another session relays from the owner is news, not his approval.** A sibling session passed on "write the gateware today, before 11:30 pm, and simulate
  it": the deadline was taken, and the work it described was already the task. Nothing that the rules reserve for the owner (an order, a part bought, a review
  that costs money) was started on the strength of a relay; those waited for his own prompt. (ECP5-white-rabbit, 2026-12-24)
- **Two copies of one long job in one folder write one log between them.** A simulation was to be stopped, edited and started again; the stop was refused (a
  process found by pattern may not be killed here), so the edit and the rebuild did not run, but the start did, beside the old copy. Stop a background job by
  the task id it was started under, check that none is left, and only then start the next. (ECP5-white-rabbit, 2026-12-24)
- **Each board keeps a hand-off file** (`docs/HANDOFF_ROUTING.md`), with one numbered section per agent (DroneChirp, 2026-11-26):
  - what is done;
  - what is running, with each job's PID file and its stop command;
  - the next steps in order;
  - the answers it was given and has not yet applied.
- **Agents write the hand-off as they go, not at the end.** On a 1,331-part board, layout agents ran out of context in
  30-60 minutes. Keep tool output short (head, tail, grep), wait on a job with one background wait instead of polling,
  and report only the numbers. (DroneChirp, 2026-11-26)
- **Every running job has one owner.** On a hand-off, the new agent takes over the old one's jobs, and the old one is
  told to stop if it is resumed. Helpers report to the coordinator, not to an agent that may hand off. (DroneChirp, 2026-11-26)
- **Cap the cores across all agents, and check the load before each build.** We used 12 of 32. Routing seeds, EM
  queues and FPGA seeds compete, and an FPGA build that misses timing on a loaded machine may only be starved. (DroneChirp, 2026-11-26)
  - **A limit on threads per job is not that cap: give each sub-agent a number of cores in total.** Briefs to seven
    sub-agents said "at most 4 threads for any library or tool". One started five field solves at once (20 threads), another
    ran one more, and with a neighbour's four cores the machine stood at a load of 46 on 32 cores twenty minutes after the
    briefs went out. Each agent was then given a total (8, 6, 4 and 4 cores) and told to read `uptime` before every start
    and wait above 28. Write the total into the brief, and look at `ps -eo pcpu,args --sort=-pcpu | head` yourself ten
    minutes after launching agents that can run solvers. (a private radio project, 2026-12-30)
  - **Printing the load is not heeding it.** An agent started a heavy build at a load of 52, in a command that had just
    printed that number. A wrapper that refuses to start above the limit took the place of the good intention.
    (a private radio project, 2026-12-30)
  - **Check a queue's limit against the whole budget, not only at each start.** The one-minute load lags: three solves of 4 threads started within 40
    s while it read 21 to 28, on top of two that were running, and it went to 46 on 32 cores. Count every solve of the user, allow two, and wait 60 s
    after each start. (a private radio project, 2026-12-30)
  - **A loop that waits for a quiet machine must not run the job when it gives up waiting.** And a job of three seconds does not belong in the queue
    for heavy ones. (a private radio project, 2026-12-30)
- **Pin every maths library's thread count, not just OpenMP's.** A batch of 2D solves ignored OMP_NUM_THREADS through
  NumPy's BLAS and pushed a 32-core machine to a load of 92. Set OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and
  OMP_NUM_THREADS (or threadpoolctl) in every worker. (DroneChirp, 2026-11-26)
  Set them inside the script, before the import, so that nobody has to remember: one sparse solve took 58 s and 16 minutes of processor time on 32
  threads, and 3 s on two. (a private radio project, 2026-12-30; measured with `time`)
  **A thread count in the environment does not bind KiCad: put a limit on the whole job.** With `OMP_NUM_THREADS=1` set, a build of plots, checks and
  pictures used 217 s of processor time in 40 s, more than five cores. `systemd-run --user --scope -p CPUQuota=200%` holds everything that a job starts.
  (KiCad 10.0.7; a private radio project, 2026-12-30)
- **Keep every spec decision in one shared spec file** (`docs/SIMULATION_PLAN.md` §5), pushed to both boards' repos.
  Agents cite it; a decision made only in a message gets lost at the next hand-off. (DroneChirp, 2026-11-26)
  A new section goes at once to the authors whose work it leans on, with a question for each sentence that leans: "is this what the receiver gives for
  each burst?", not "any comments?". The answer came within the hour, in numbers, and named two sentences that the other author's logic cannot do;
  otherwise a bench would have found them. (a private radio project, 2026-12-30)
- **Two authors must not compute the same figure in two ways: one owner publishes it in a file, and the other reads the file and tests its own
  arithmetic against it.** A control program's straight-line power budget and the carrier board's solved converter curve were 0.1 to 0.3 dB apart on a
  51 W source. The board's author now writes the rail's watts for each power class to a file, and the program reads it. (a private radio project,
  2026-12-30; computed)
  The same for a safe distance: two pages had 2 m and 4 m for one antenna, both "computed", one of them without a reflection from the ground. It is
  written in one place, and every test instruction points there. (a private radio project, 2026-12-30)
  **Two figures for one thing are worth a question, even when both are harmless.** Two pages gave different figures for one heat test. Asking why
  showed that [a limit protected typical parts only](../power/fuses-and-limits.md#limits-beside-limits), on two boards. (a private radio project,
  2026-12-31; computed)
  **Where two models of one case remain, one gives the figure and the other only the difference, and the page says which to go by.** Two programs gave
  40.8 and 40.9 °C for one box, because a grid of 10 mm cuts 5 mm off a wall of 445. The gains of a study are good to a tenth of a degree; its
  starting point belongs to the program whose figure is published. In another place 80 and 81 °C were both right, and a reader had to take one for a
  mistake. (a private radio project, 2026-12-31; computed)
- **A rule that rests on another piece's number is shown to that number's owner before anybody builds on it: "is this the most you ever do?"** A
  board's author cured a heat finding with "no burst longer than the longest packet, 267 ms", read from a row of the shared table. That row held the
  usual packet; the same cell named the longest, which [lasts 308 ms](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program). Only
  the author of the program that sends saw it, because the coordinating session asked whether the rule touched anything there. So each sentence of a
  hand-back about what another piece does (how long it sends, how much it draws, how fast it switches) goes to that piece's author before it goes into
  a shared page. (a private radio project, 2026-12-31)
- **A brief for a cure that touches a limit names every other place where that limit is acted on.** A board's page said that nothing is sent while a
  plate is above 60 °C. The program that reads the plate lowers its sending by steps up to 68 °C, chosen from that board's earlier figures. Neither
  author had the other's rule before them. Name the files, and ask for a table under which the other piece's steps must lie, so that a check can
  compare the two. (a private radio project, 2026-12-31)
  Cured: that program reads the other's table. At first the stricter of the two rules counted, and since a new table [the table
  alone](../firmware/stored-state-and-limits.md#limits-and-budgets-in-a-program). (a private radio project, 2026-12-31; simulated)
- **A brief for a figure names the interpreter that the build draws with.** One agent drew with the system's plotting library, where a heading fitted.
  The board's build draws with a newer one, whose letters are a little wider, and stopped with "text leaves the figure". The check was right: the
  picture in the repository would have been one that the build cannot make. Leave a few per cent of room in every line of text as well. (a private
  radio project, 2026-12-31)
- **Test a chain of figures from one end to the other, from the authors' own files, with an upper and a lower bound.** One file gave a module's power behind
  its attenuator, another the loss from in front of it. Added up, the attenuator counted twice, and an amplifier would have been driven to its limit where 4
  to 8 dB less is right. More than sixteen thousand checks passed, because the expectation used the same sum as the program. It came out only when a
  sentence for one author was compared with that author's page. Write beside each figure at which point of the cable it holds. (a private radio project, 2026-12-30;
  computed, found by reading)
  Write in the data file for which variant a number holds. That loss, 15.2 dB, was true for one of two modules, and its field did not say which; one
  row for each connector, with "amplifier behind it: yes or no", ended the question. And hold what one side gives against what the other asks: a
  program knew its own clock's error, 1.5 s, the receiver had a limit of 1 s, and nobody had put the two side by side. (a private radio project,
  2026-12-30; found by reading)
- **For every line between two boards, write what each code means in every state, and check all states.** Two boards
  by two agents shared three band-select lines. The carrier board idled them at code 7 while nothing sent; the
  amplifier board passed nothing at codes 4 to 7, in either direction, because its transmit filters also stand in the
  receive path: the hub would have been deaf. Both boards' checks passed, each against its own page. A third agent,
  writing firmware from both boards' files, found it; an hour later a fourth found that the same three lines also chose
  the driver's own receive filter, so no single code could serve both readers. Cure: three gates on the carrier
  (code = line OR NOT transmit-enable, and so on), written into the shared specification with the reason, and a check
  on the carrier over every state of grant and enable. Put a table "state x code -> what each board does" in the
  specification before the second board is drawn, and give somebody the job of reading both sides. (a private radio
  project, 2026-12-30)
  Simulated, the wrong idle code left 23 % of the packets; it is now a scenario that must fail. Then an outside reviewer filled in the whole table, 13
  states against every line of the two connectors, and held each cell against both boards' files. Of the 13 findings five meant "fails at its purpose,
  or can break a part". The pin tables were already right. Most findings sat in cells that only one side had thought about: cable out,
  burst forbidden, about to send. (a private radio project, 2026-12-30)
- **"The controller does it" needs a file name.** Four pages said that the controller, or "the program", sets the transmit level for each channel.
  That program did not exist, and it could not have followed a channel that changes every 5 ms. A table inside the radio's own firmware, a fifth
  place, already held the working answer. For each register and line that a page hands to somebody, search for the program that writes it. (a private
  radio project, 2026-12-30; found in review)
  Ask of every check, too, who makes it, and when. "Forward power within 3 dB while sending" was written for a program that does not know when a burst
  is on, and that reads a converter which samples when it is asked. If no hardware holds the reading, such a check belongs to the bench. What a
  program can do by chance: read the supply current before and after the detectors, and count only the sets in which both say "sending". (a private
  radio project, 2026-12-31; from the data sheets)
  **A number that a bench step stores protects nothing until a program reads it.** A step wrote into each board's memory how much its transistor
  takes, and no program read it yet. Name, beside the step that writes a number, what first relies on it. And let a page that states a rule say
  whether a program keeps it already, or a reader takes the rule for a protection that exists. (a private radio project, 2026-12-31; read)
  **"Stored" needs a program that stores.** Five steps of a plan wrote numbers into a memory, and a sixth relied on them, before anybody asked which
  program writes them. (a private radio project, 2026-12-31; read)
  **Ask of an option, too, whether anybody can use it.** Two options of one program act on time slots that a unit has asked for, and no tool had ever
  let a unit ask for one. Switched on, they would have done nothing, without a word. (a private radio project, 2026-12-31; found by reading)
  **When one switch feeds two plugs, ask of each plug who closes the switch.** One load switch gives 5 V to a plug for accessories and to a plug for a
  bought receiver, and the pin table named both. The program's author had thought only of the accessories, which do not exist yet, and left the switch
  open. So the other plug was dead as well, and nobody had decided that. No bench program closed the switch either. (a private radio project,
  2027-01-01; found by reading the source)
  **A pin table says what a pin is wired for. Say beside it whether today's program uses it,** or a reader takes the plug for working. That board's
  page has such a column now. The board's check reports a plug, a button or a lamp that the page does not name, and a program that begins to use a pin
  which the page calls unused. (a private radio project, 2027-01-01; the check finds all of its 68 planted faults)
- **A signal between two boards is written as connector and pin, on each board's own page; never as a sentence that says where it "comes from".** Two pages
  each believed that the other provided a frame clock. The board had it on another connector than the module's plug, and nobody had drawn the cable. Listing
  the module's eight lines against the plug's pins showed it. (a private radio project, 2026-12-30)
  Two connectors that carry the same signals in nearly the same order are the dangerous ones. Two plugs of one system agree on pins 3 to 7, and pin 1
  is 3.3 V on the one and ground on the other: write such a cable down wire by wire. (a private radio project, 2026-12-30)
- **To compare boards, read their netlists with a small reader of your own, and look twice at a file that somebody is changing.** The pages are then
  checked against the netlists, not the other way round. One apparent fault was gone five minutes later, because its author had been in the middle of
  a change. Write down the time of each file you read, and read the facts of a finding again before you report it. (a private radio project,
  2026-12-30)
- **A hand-off to an agent that will start a board names every file from the home directory, and says which
  computer it was written on.** Jason (2026-12-22): "Point to all of the relevant files on the file system, not with
  absolute paths, but with paths relative to $HOME." His home directory is kept in step between computers by a file
  sync, and the same tree sits under a different absolute path on each: `~/pcbs/<board>/...` works on all of them and
  an absolute path on one. Two more things the same hand-off taught:
  - **Say what could not be tried from the computer the hand-off was written on.** The planning session ran on a
    computer that could not reach the lab's network, and learned that only by trying an instrument's address three
    times. Check which computer you are on (`hostname`, its address) before trying a lab instrument, and write
    "not tried: no route from here" in the hand-off, so the next agent does not take it for a fault of the
    instrument.
  - **Check that every file the hand-off points to exists** with a script. Two of about forty pointers named a
    file at the top of a repository that was really under `docs/` or `bringup/`.

  (starting two bench boards for other agents, 2026-12-22)
- **With several agents editing shared files, a parity gate is green for under a minute at a time.** Arm a watcher
  that runs the release at the first green reading, and have it recheck the netlist and DRC first. Don't wait for a
  quiet hour. (DroneChirp-TXR, 2026-12-01)
- **Freeze a copy of a shared file that others are still editing, and compare the two by syntax tree at every build.** One
  board's agent went on changing a Python file of part definitions that a second board used as well. The second board
  built from a frozen copy, and each build compared the two files as syntax trees (Python's `ast`), so that comments and
  layout did not count. Three changes came in, and the check said that none touched a pin. (a private radio project,
  2026-12-30)
- **A picture or a check of how boards fit reads the files that their owners edit, not a copy of the numbers.** A build that must repeat takes the
  frozen copy of the rule above; a check of fit wants today's state. Within two hours three places on one board and the whole plan of the box had
  changed. A script with copied numbers would have drawn the old ones and reported faults that were already cured. (a private radio project,
  2026-12-30)
  A shared timetable changed between two runs of one check, and the second run stopped at a frame type that it did not know; a copy of the numbers
  would have stayed green. Pin the shared file's version, or run such checks again last. (a private radio project, 2026-12-30)
- **A research note written by another session is a reading list until its source marks have been checked.** A
  1,200-line note with every number marked "read in the data sheet", "web page" or "computed" was checked before any
  design used it: 57 of its 103 "data sheet" marks stood on sources that had not been opened, 12 statements were wrong
  at the source (a switching time of "about 200 us" where the data sheet's table says 30 to 76 us; a clock drift five
  times too large; a table said to come from a results file that did not hold it), and 5 contradicted the note itself.
  The tables copied from data sheets it had really opened were all right. The check took three data sheets, one
  fetched source file and the repository's own scripts, under half an hour. Before a design leans on another session's
  note: list the numbers the design will use, open the cited table for each, recompute what is marked computed, and
  write the result beside the note (`<NOTE>_REVIEW.md`, with a verdict in its first line and a pointer to it at the top
  of the note). (a private radio project, 2026-12-30)
- **Claude Code: when the model's safety filter stops a sub-agent, pass its message to the owner and do not do that
  agent's task in the main session or hand it to another agent.** The stop arrives as a task notification that says so
  in as many words ("Don't do the agent's work yourself: safeguards cover this conversation too"). Two research
  sub-agents were stopped the same morning. What worked: the message went to the owner unchanged; the plan
  got a section saying which questions were left unanswered and that their absence is not an answer; the work that did
  not depend on them went on; and when the owner later asked for the whole design, it was built on what the chosen
  parts and published standards already fix, with the stopped surveys still marked as not done. Write the rule into
  the repository's `AGENTS.md`, or a later session will meet the gap and fill it. (a private radio project, 2026-12-30)
- **`git add -A` takes another session's files into your commit, under your message: commit by path, and read
  `git show --stat` after each commit.** Two research notes that a second session had written in the same clone (2,200
  lines) went into a commit whose message spoke only of an antenna check. They had had neither the repository's privacy
  scan nor any review, and the owner had pushed the commit before it was noticed, 40 minutes later. The scan, run then,
  was clean. `git commit -m "..." -- <paths>` commits only the paths named, whatever else is staged or untracked;
  `git status --short` before and `git show --stat HEAD` after show a stranger's file at once. The safety net is a
  repository check that scans every file git would take, not only the files you wrote. (a private radio project,
  2026-12-30)
  **`git commit -- <paths>` takes the files from the working tree, not from the index.** That is right while only you write those files. Where an export of
  the index was tested and other authors go on writing, it commits text that no test saw: read `git diff --cached --name-only`, see that every name is
  yours, and commit the index with a plain `git commit`. (git's own page on `--only`, which naming paths implies; a private radio project, 2026-12-30)
  **Authors who copy their work into the shared tree themselves write only where nobody else has changed the file, and leave a list of plain paths.**
  With four authors' files side by side, adding a folder would have taken a half-finished page. Staging by the lists, and comparing what stays
  unstaged with what is expected, kept them apart. (a private radio project, 2026-12-31)
- **A page generated in a working tree that several authors share is written from what git holds, not from what lies there.** A tool that gathers
  every board's files also reads the unfinished ones, and the committed page then cites files and figures that the repository does not have.
  - A flag that took only files known to git was not enough and was gone within the hour: a filter on names does not see a tracked file that its
    author has changed since the commit.
  - **What holds:** export the index into a temporary folder (`git write-tree`, then `git archive`), run the gathering tools there in the order in
    which they feed each other, and copy back only the pages that a list in the script names (the next rule says why), never over hand edits that are
    not added yet. A `--check` says whether the pages in the index are what the tools write from it.
  - Its first run found a row of the cost page that had been stale for hours: a board's outline was committed, and the page still said "not known".
  (a private radio project, 2026-12-30)
  Pictures too say which state of the files they show. "What git holds" is one state; "the working tree" is as many as there are authors. (a private
  radio project, 2026-12-30)
- **A tool that writes into a shared working tree names the files that it may write; it never infers them, not from their times and not from their
  folders.** The script of the rule above had a second version for ten minutes. It took for "the tools' outputs" every file in the export that was
  newer than the start of the run. But `git archive` of a tree, not of a commit, gives every file the present time, so nearly the whole export
  counted. One run put committed versions over about forty newer, uncommitted figures of five authors, and brought back four files that authors had
  deleted. It was noticed at once, because the script printed what it had written and the list was absurd. Within three minutes the four files were
  deleted again and each author had the exact list of figures to draw again.
  - **The cure:** a list in the script, ten files long. Any other file that a tool writes is reported and stays in the export.
  - It never creates a file that the working tree lacks, unless that file is on the list.
  - The first run after any change to such a script is the mode that changes nothing (`--check`), and somebody reads the full list of what it would
    write, not the last two lines.
  - File times mean nothing after an export, a checkout or a copy.
  (a private radio project, 2026-12-30)
- **A tool that writes files stops on `--help` and on any word that it does not know.** Three scripts read their options with `"--check" in sys.argv`. An
  author ran one with `--help` to learn its options; it ran in full and rewrote a shared page from unfinished files. Four lines at the top of `main()`
  cure it: print the description, exit 0 for help and 2 for an unknown word. (a private radio project, 2026-12-30)
  The author of that lesson wrote it down, and six hours later a second session, which it had not reached, did the same to another board's build script:
  a whole build began in the shared tree, outside its memory limit. **To learn what a script takes, read its `main()` or its last twenty lines; do not
  run it.** And put the guard into every script when it is found missing in one, or, where a build record holds the script's own hash, with that
  script's next build. (a private radio project, 2026-12-31)
  A third time within a day, on another board: `--check` was guessed for a script that knows only `--fresh`, and 13 tracked files changed in a tree
  that another agent was reading. List what has been written since (`find -newermt`), put the files back byte for byte, compare them with the
  repository, and tell every reader. **A "check" can write as well:** one script's `--check` put new hashes into its result file without making the
  pictures anew. (a private radio project, 2026-12-31)
- **Never move, rename or hide another author's file to try something: try it in a copy.** To run a tool against "the committed state", a coordinating
  session moved two authors' generated files of the same name into one scratch folder with a single `mv`, its errors sent to `/dev/null`. GNU `mv`
  will not overwrite a file that it has just created, so only one had moved, and nothing said so. Moving "it" back into the second author's folder
  then overwrote that author's file with the first one's. Both were restored within three minutes, one of them by its author's script in a scratch
  copy of the folder, and both authors were told.
  - The copy is a `git archive` of the index, or a copy of the folder.
  - Never send the errors of a command that moves or deletes to `/dev/null`.
  - Two files of one name never go into one folder.
  (a private radio project, 2026-12-30)
- **Before committing a sub-agent's hand-back, sort its files by size and ask of the largest whether they are the
  project's own work.** One hand-back of 144 files held 46,925 lines of numbers that a script had read off a maker's
  curves: the maker's data in another format, which that project's notice keeps out of the repository. `git show --stat`
  sorted by lines showed it, after the commit and before any push; the commit was amended, the file ignored, and the
  build told to make it again from the data sheet. A fitted model of one's own may stay. (a private radio project,
  2026-12-30)
- **Before committing a hand-back, ask which programs read the changed files, and let each reader's author run its checks against them.** A board came
  back from its layout with every row of its table of levels new. The program that reads the table passed all its tests of behaviour, and failed
  thirteen checks of the one test that holds the numbers typed on its page to the files. Its author, asked at once, had the answer in ten minutes, and
  the main branch stayed green. (a private radio project, 2026-12-31)
  Whoever changes a table runs its readers first. Two levels 0.1 dB apart were both right, and made another program refuse good boards, because it
  adds each board's own corrections and wants the result to rise. State the least step and the largest correction in the file, so that both sides can
  compare. (a private radio project, 2026-12-31; tests of three programs in a copy)
  **The same before a shared reader returns something else.** A decoder raised an error for a number that it did not know. The cure gave such a number
  a name, and all tests of the decoder's own project passed. The program that had asked for the cure catches that error on purpose and counts it: six
  of its criteria failed. Catching the error one level higher helped the other users and changed nothing for that one. It was found by running that
  program's whole check, some 20 minutes, before the hand-over. (Python 3.14; a private radio project, 2026-12-31)
  **When a neighbour's table changes, list your own published rows before and after, all of them.** One of six moved; the five others are bound by the
  supply and not by that table. The list tells the other pages which sentence to change, and which not. (a private radio project, 2026-12-31;
  computed)
- **Pieces that are tested together are committed together.** Three hand-backs came within an hour: a board with a new table, a library with a
  function that reads it, and a program that calls the function. Each author's check passed on a copy of its own. The first alone would have put a
  state into the main branch in which the third one's check fails. Stage everything that has arrived, run the whole check on the index, and let its
  failures say which pieces belong to one commit. (a private radio project, 2026-12-31)
- **A check whose output passes through a pipe no longer stops the commit behind `&&`.**
  `check.py | tail -1 && git commit ...` committed while the check reported one problem, because `&&` saw `tail`'s exit
  status. Run the check on a line of its own and test its status, or set `pipefail`. (a private radio project,
  2026-12-30; the problem was another agent's transient file and was not in the commit)
- **KiCad's lock file holds the host's and the user's name.** While a sub-agent has a board open, `~name.kicad_pro.lck`
  lies untracked beside it, and a privacy scan that reads every file git would take reports it. Ignore `*.lck` from the
  first commit. (KiCad 10.0.7, 2026-12-30)
- **Strip a generator that you copy into a private project of its credit lines, and search for names before the first commit.** The copied file
  brought its own along, and `grep` found them. (a private radio project, 2026-12-30)
  A check for words that must not stand on a board (user, host, the repository's author) looks them up when it runs; they are not written into the
  check. (a private radio project, 2026-12-30)
