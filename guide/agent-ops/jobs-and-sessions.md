# Background jobs, long campaigns and several agents

Running the agent's own machinery on a shared workstation.

## Background jobs and PIDs

- **Never stop a process by a name or a pattern: no `pkill`, no `killall`, no
  `kill $(pgrep ...)`, no `pgrep ... | xargs kill`. Stop only what you started, by the handle
  you took when you started it** (Jason, 2026-12-24: it "comes up with Claude agents all the
  time"). The workstation is shared: about twenty agent sessions at a time run the same
  interpreters, the same solvers and often the same script names from other clones, and a
  pattern cannot tell yours from theirs. Nor from yourself: Claude Code's Bash tool runs each
  command as `bash -c '<the whole command>'`, so the pattern is in the command line of the very
  shell that runs it.
  - **What it has cost.** A reviewing sub-agent stopped a script of its own with `pkill -f` and
    its interpreter's path. One field solve died in each of three sessions' queues, up to half
    an hour into its run, and nobody knew why until the sub-agent's transcript was read
    (BenchRF, 2026-12-24). A command that meant to stop four solves killed its own shell
    instead, exit 144 (CostasLink-FMC, 2026-11-25), and so did one on GPiBridge rev B
    (2026-11-21).
  - **How often.** In two weeks of one workstation's transcripts (to 2026-12-24: the sessions
    and sub-agents of 21 projects, about 78,000 Bash commands) 138 commands stopped processes
    by a name or by a search of the process table: one in 560, in 11 of the 21 projects, seven
    weeks after the rule below was written (counted with the hook named here, each form read).
    In one board's session and its sub-agents it was 30 of about 3,750, the main session's
    among them: 12 named the board's own path or its scratch folder, 18 a script by a relative
    path or by its interpreter, which another clone could have been running as well, and one
    of those is known to have hit other sessions (BenchRF). A rule that has to be remembered is
    not enough for this one.
  - **The handle,** in this order:
    1. Start anything long with the Bash tool's own background runner, and stop it with
       TaskStop and the task's id.
    2. Give whatever might hang its own end, `timeout 600 python3 x.py`: then there is nothing
       to stop.
    3. A job that must outlive the command: `python3 run.py > run.log 2>&1 & echo $! > run.pid`,
       later `kill "$(cat run.pid)"`. The next rule has the traps of `$!`. A tool that starts
       children gets a stop command of its own, which reads the PID file it wrote
       (BenchRF, `sim/field/run.py stop`).
    4. "No old copy may be running" before a start is the same mistake
       (`pkill -f run.py; python3 run.py &`). Look at your own PID file instead.
  - **When the handle is lost,** look in one command and stop in the next. `pgrep -af '<words>'`
    lists candidates and kills nothing. For each: `readlink /proc/PID/cwd` (is it under this
    repository?) and `ps -o pid,ppid,lstart,args -p PID` (did it start when you started it?).
    Then `kill PID`, the number, for those that are yours. An anchored pattern proves nothing:
    another session's clone runs the same command line. If you cannot tell whose it is, leave
    it and say so. A stray process costs a core; a wrong kill costs another session's hours.
  - **Sub-agents read no guide.** Put this sentence into every brief: "Stop only processes you
    started, by their PID or task id; never `pkill`, `killall` or `kill $(pgrep ...)`: the
    machine is shared."
  - **Checked by** [`tools/claude_hooks/no_kill_by_pattern.py`](../../tools/claude_hooks/no_kill_by_pattern.py),
    a Claude Code PreToolUse hook: it refuses such a Bash command before it runs and tells the
    agent what to do instead. Switched on in the user's `~/.claude/settings.json` it holds in
    every session and, unlike this page, inside sub-agents. Tested with Claude Code 2.1.358 on
    2026-12-24: a session's `pkill` and its sub-agent's were both refused, and each said why. It
    follows a number from the search to the kill, through variables, `for` and `read`, so it
    passes what holds a handle: `kill 12345`, `kill "$(cat run.pid)"`, `kill -0`,
    `pkill -P PID`, a loop over numbers you hold that looks at each before it stops it, and the
    children, group or session of a known process (`pgrep -P PID`, `ps -o pid= -g PGID`). It
    refuses a walk through the whole table even when each process is tested on the way
    (`for p in $(pgrep ...); do [ ... ] && kill $p; done`): it cannot judge the test, so look in
    one command and stop in the next. It is a check, not a fence: a kill inside a script file
    passes. On the owner's workstation it has been on since 2026-12-24.
  - **A hook that refuses is tried on everything that was really run, before anyone depends on
    it.** The first version passed its own 93 cases and all 3,700 commands of the session that
    wrote it. Two weeks of every session's commands, read through it afterwards, showed 20
    careful ones it would have refused: kills of numbers the session held, each looked at first,
    or of a known process's group, because a `ps | grep` stood in the same command. Reading for
    those showed five ways past it as well: `pkill -HUP` and `-STOP` taken for `-P`, a `-s 5`
    inside a quoted pattern taken for a session, `pkill -P 1`, `ps` with no `grep` after it, and
    a variable given a harmless value after the search. A wrong refusal teaches agents to go
    round the hook, and a wrong pass is the incident again (BenchRF, 2026-12-24; 141 cases now).
  - **A hook's command must not fail when its script is missing.** `python3 FILE` exits with 2
    for a file that is not there, and exit 2 from a PreToolUse hook means "refuse": with the
    plain command in the user's settings, every shell command of every session is refused on a
    computer where this repository is not cloned, or while it is being moved (tried with a
    missing file: `echo hello` was refused). Write
    `f="$HOME/.../no_kill_by_pattern.py"; [ -f "$f" ] && python3 "$f" || true`, and pipe a
    sample of the hook's input through the very string in the settings file, with the file there
    and with it gone, before any session depends on it.
- **Your own background processes: never find them by a pattern your command contains**
  (Jason, 2026-11-04: "a recurring problem"). The Bash tool runs each command as
  `bash -c '<the whole command>'`, so `pgrep -f X`, `pkill -f X` and `ps aux | grep X`
  match the shell running them. A waiter `while pgrep -f "night.py gaps"` matched itself and
  sat out its whole timeout an hour after the test had ended; `pgrep -f ... | tail -1`
  returned a pipeline helper, so the waiter on it returned at once; `pkill -f X` kills its
  own shell and anything else sharing X. The rules:
  1. **Take the PID at launch:** a simple background command with its output to a file,
     `python3 run.py > run.log 2>&1 & echo $! > run.pid`. `$!` of a pipeline is its last
     command (`... | grep > log &` gives grep's) and of `cd d && python3 run.py &` a
     subshell (both tested 2026-11-04), so neither pipe a long run nor background a list.
     `setsid CMD & echo $!` has the same trap: when the calling shell leads its own process
     group, setsid forks, `$!` is setsid's pid (gone at once) and the job runs under another
     (DroneChirp-ECP5, 2026-12-01: a "finished" gate run was still going, a second one shared
     its tree, and the netlist read back with 446 differences). Run it through the tool's own
     background runner, or read the real group from `ps -o pid,pgid,args` and record that.
  2. **If you must search, to look and never to stop, anchor the pattern** to the program's own command line, which a
     shell's (`/bin/bash -c ...`) cannot match: `pgrep -f '^python3 night.py gaps'`, then
     `ps -o pid,lstart,args -p <pids>` before trusting it. Not the bracket trick
     (`[n]ight.py`): it fails when the plain name appears elsewhere in the same command.
  3. **Wait on a verified PID** (`tail --pid=<pid> -f /dev/null`, or `while kill -0 <pid>`),
     never on a `pgrep` loop.
  4. **Stopping:** the rule above.
- **Several solves at once, each with its solver's own PID recorded.** A backgrounded `nohup ... &` inside a `&&`
  chain takes the whole chain with it, and `$!` is then the wrapper shell; find the solver by `ps --ppid`, never by
  name. (CostasLink-FMC, 2026-11-26)
- **Stop the long jobs that a floorplan change makes stale.** A router run takes 30-60 minutes. When the outline or
  the placement changes under it, stop it (by its task, never by a pattern match) and start again. (DroneChirp-TXR, 2026-11-22)
- **`cd dir && cmd & echo $! > pid` backgrounds the whole list.** `$!` is then the subshell, and the pid file is
  written before the cd. Write `cd dir; cmd & echo $! > pid`. (meteor-passive-radar, 2026-12-15)
- **A watcher that waits for a job to end must say how it ended.** One that only waited for three routing loops to exit
  reported "finished" when all three had crashed on a wrong folder name, and the agent announced a success it had to take back a
  minute later. Wait for the job's own success line or its exit, and print which of the two it was.
  (RabbitEars, 2026-12-24.)
  After starting long jobs, look whether they are alive, not only whether results exist: two had been dead for 40 minutes. Write down their process
  numbers and ask for them at every look. (a private radio project, 2026-12-30)
- **To keep a queue from starting more, leave it a file to look for; do not freeze or stop its shell.** `kill -STOP` on a queue script, meant to spare
  the three solves under it, made the agent harness report the background task as failed (exit code 147) and end all three, 6 minutes of work each. A
  queue that looks for a "hold" file before each start has no such side effect. (Claude Code's Bash tool; a private radio project, 2026-12-30)
- **A sub-agent's turn can end while its own long run is still going, and then nothing wakes it.** Seen twice in one afternoon: a check of 85 minutes, and a
  set of field solves. The brief says: wait for your run in the foreground, with a loop that sleeps and looks, and hand back only when it has ended. The
  coordinating session looks for agents that are "completed" with files still owed. (Claude Code; a private radio project, 2026-12-30)
  A list of work ends the same way. Two agents closed their turn with "next: item 2, not begun", and nothing ran until somebody wrote to them. The
  brief for several items says "hand back each item and go on with the next without waiting", and the message that accepts a hand-back says what comes
  next. (a private radio project, 2026-12-30)

## Long campaign jobs

- **Stop seeds that predate a code change.** Compare first passes only against builds of the same code. (DroneChirp, 2026-11-26)
- **Save each expensive stage's result before the next stage runs, and guard the cheap stages that follow.** On the
  ECP5, three seeds' 80-minute negotiations were lost when a newly enabled repair step raised an exception. Write the
  board to disk after each long stage, and make every later attempt restore its rips and carry on if it fails. (DroneChirp, 2026-11-26)
- **Run a changed generator function once on a real board before long jobs launch with it** (DroneChirp-TXR RC3,
  2026-12-09). A post-route widening step was given wider steps (1.2 and 1.6 mm) than the router's largest width class
  (1.0 mm). It parsed and nothing ran it until the widening stage, 80 minutes into each closure rework. One rework
  crashed there, and four more that had launched with the same code had to be stopped and run again. Call the
  changed function on a finished board (a few seconds) before any long job copies the code. Check every new value
  against the tables it indexes.
- **A stage that never finishes may be looping, not slow.** The ECP5 router's sweep tested a loose end at one radius and
  trimmed it at a slightly larger one, so it put the track back and found it loose again, forever. Before raising a
  time limit, test the stage on a few hundred small random boards for repeated states, and use one tolerance for both
  the test and the action. (DroneChirp, 2026-11-26)
- **Campaign scripts and intermediate inputs drift into build/, which git ignores.** On both DroneChirp boards, the
  placement files, frozen netlists, rework launchers and post-pass scripts that made the release-candidate copper all
  lived under build/. Before a release, move everything the final board depends on into tracked directories, and
  write the exact recipe (lineage, env knobs, seeds, post-passes in order, input md5s) into the layout notes. (DroneChirp, 2026-11-26)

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

## Scratch trees and clones

- **No tool writes over a shared default input.** A setup helper copied its board over the file every EM model read by
  default (RC1's board copy), and for 40 minutes any other agent's model would have used the wrong board. (DroneChirp, 2026-11-26)
  - Give each tool and run its own working copy.
  - Make shared inputs read-only, and record their md5 in the run log.
  - Key caches on the input's size and mtime, or on a hash, never on "cache newer than input". `shutil.copy2`
    preserves mtimes and defeats that test.
  - **A sibling board's tool is not read-only because its job is.** A parts search run from another board's folder wrote `jlc_cache.json` there,
    beside the script. Copy the script into your own `build/` first, and give such tools a cache path that follows the caller. (a private radio
    project, 2026-12-30)
- **A scratch mirror built from symlinks writes into the repo it mirrors.** To test a shared checker against the sister
  board, an agent linked the sister repo's directories into a scratch dir and copied only tools/. The checker's default
  mode writes its report into hardware/checks/, so two test runs rewrote a file of the sister board's release (DroneChirp,
  2026-12-01). Copy, don't link, every directory a tool can write to, or run it with its outputs pointed into the
  scratch dir. Check `git status` in the other repo afterwards.
- **The boards' parent directory is a symlink**, and `find` does not follow a
  symlink given as its starting point: `find ~/boards -name fit_pdf.py` found nothing
  and the op-amp board nearly got a second, divergent fitter.  Search with `find -L` or a
  trailing slash (`find ~/boards/ ...`), and grep the tools a lesson names before
  writing one.
- **Scratch space.** An agent's scratchpad directory can vanish between sessions. Keep
  build scratch inside the project's gitignored `build/`.
  Give every agent a folder of its own in it: two agents with one folder wrote over each other's build script.
  (a private radio project, 2026-12-30)
- **When a check fails with a write error, look at the disk before the code.** A firmware's whole check "failed" in a scratch copy because the compiler could
  not write its temporary files: the system's temporary folder was a memory disk with a quota for each user, and full. Trial copies and `TMPDIR` belong
  under the project's ignored `build/`. (GCC 15.2, tmpfs with `usrquota`; a private radio project, 2026-12-30)
  Other people's work fills that disk as well. Every command of one session failed for a minute while the temporary volume held 48 GB, 3 of them its
  own. (a private radio project, 2026-12-30)
- **Check a commit from an export of it, not in the working tree, and do not let git find the repository around the export.** A program whose check was green
  in the tree stopped at its first line when started from the commit: nine data files, a library and a script had not been committed with it. An export that
  lies inside a repository has a trap of its own: a tool in it that asks git for the top folder gets the real one, and tests the working tree after all.
  `GIT_CEILING_DIRECTORIES`, set to the export's parent, stops that search. (a private radio project, 2026-12-30; the trap was found by thinking, not by a failure)
  A check of more than an hour runs on the commit and not before it, once a short one has shown in minutes that the files are whole: to hold the
  staged files for 50 to 70 minutes holds every other commit. A failure is then a new commit that says so, and the message says which of the two
  checks was run. Two hand-backs of one work within the hour share one long check, on the later commit. (a private radio project, 2026-12-30)
- **Absolute paths in every shell command** (CostasLink, 2026-10-09).  The tool shell's working
  directory can be reset between commands; one batch wrote four datasheet PDFs at the repository root.
  Use absolute paths, and check `git status` at the repository root before calling a response done.
- **Keep frozen release folders in git, and never let a scratch tree symlink the real build folder.** On DroneChirp RC3
  a test ran an older generator, one that ignores the output-folder override, in a scratch tree whose build/ linked
  to the real one. It overwrote the frozen schematic set's library and dropped a footprint, so the next layout launch
  died at load. The folder wasn't in git; three identical run copies were what restored it.
- **Apply a patch to a scratch tree only where the tree is its own git root.** `git apply` run inside a subfolder
  of another repository applies paths relative to that repository's root, and it silently skips any path outside
  the current folder. It prints nothing and exits 0. On DroneChirp (2026-12-18), an identity check's scratch copy
  of the ECP5 sat inside the pod's repo, so the patch went nowhere, and the "patched" run would have been the
  unpatched code. Run `git init` in the scratch tree first, or use `patch -p1`. Then compare the files' md5s with
  the patch author's before trusting any run.

- **Before you edit a file in someone's working copy, check whether it already has changes that are not
  committed.** `git status --short`, file by file, before the first edit: afterwards their lines and yours
  look alike, and `git commit -- README.md` takes both. A one-paragraph note to op-amp-pcb's README also
  published four lines of the owner's, which linked to files that were not on GitHub (2026-12-22). To commit
  only your lines, apply your edit to `git show HEAD:<file>` in the index and leave the working file alone.
  Afterwards compare the commit's line count with what you wrote: that is how this one was caught.

## Shell traps

- **Don't pipe a launcher that starts a background job** (DroneChirp-TXR, 2026-12-10). `launch.sh ... | tail -3` never
  returned: the `( setsid nohup ./run.sh & )` subshell kept the pipe open for the whole run, and a loop of launches
  stalled after the first. Send a launcher's output to a file and wait for its PID file instead.
- **Never rewrite a shell script in place while a job runs it** (DroneChirp-TXR, 2026-12-10). Bash reads a script as it
  goes and keeps a byte offset into the file. Text inserted above that offset makes the running shell resume in the middle
  of a line once its current loop ends. A finish rehearsal was running tools/rc3/finish.sh when a new step was added to it
  in place. Write the new version to a temporary file and `mv` it over the old one: the running shell keeps the old inode
  (`/proc/PID/fd/255` shows it as "(deleted)"). If a file was already edited in place, first put the old bytes back into
  the same inode (compare them with `git show HEAD:...`), then install the new version by rename.
  `dash` does the same in larger portions, so it can look safe for hours. It had read a script of 2329 bytes to its end when the file was rewritten
  with 2709; after its last line it would have run the new file's last 380 bytes, among them the lines that start every solve again.
  `/proc/PID/fdinfo/10` showed `pos: 2329`. Cured without stopping anything: the open file cut back to 2329 bytes, and the new version put in under
  the same name by `mv`. (a private radio project, 2026-12-30; dash)
- **Log a command's exit status before any other expansion in the same line.** In `echo "$(date) done exit $?"`,
  the `$(date)` runs first, so `$?` is date's status, always 0. On DroneChirp RC3 a crashed Monte Carlo step logged
  "exit 0" this way. Its table row nearly passed on half its evidence. Capture `x=$?` right after the command, then
  log `$x`. A table should still check its inputs (no traceback, output newer than the run) and not trust the log.
- **Never `source` a Python file in bash.**  Its first line, `import atexit, glob, os`, runs ImageMagick's `import`,
  which waits for a mouse click to grab the screen: the shell hangs until it is killed. (AMOD and RF-MOD, 2026-10-28)
- **A script named like a standard-library module replaces that module for every script run from its folder.**
  Python puts the folder of the script it is running first on its search path. An `array.py` beside the antenna solvers
  was imported in place of Python's own `array` by something inside the solver's imports, and its report printed in
  the middle of every solve's log; with a less forgiving name the import would have failed, or worse, half worked. The
  file had been there for over an hour, written by another agent. Check it in the gate: no `*.py` in the repository may have a stem in
  `sys.stdlib_module_names` (Python 3.10 and later). (a private radio project, 2026-12-30)
  **A project's own folders can clash in the same way:** a tool that had the file name of a shared
  module in another folder hid that module from every script beside it, and a check for the standard library's names does
  not see that. Never give a tool the name of a module that it needs. (a private radio project, 2026-12-30)
  Twice more since: `import route` loaded the plan in place of the router, and a script with the name of a module that it imports imported itself.
  Load such a file by its path (`importlib.util.spec_from_file_location`), or rename it. (a private radio project, 2026-12-30)
- **A virtual environment's Python has the same real path as the system's.** A script that restarts itself inside the environment needs a flag to know
  that it is there, not a comparison of paths. (a private radio project, 2026-12-30)
- **Two scopes that `systemd-run` starts in one moment can get one name, and the second job does not start.** Read the first line of its log. (`systemd-run
  --scope`; a private radio project, 2026-12-30)
