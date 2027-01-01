# Background jobs, long campaigns, scratch trees and shell traps

Running the agent's own machinery on a shared workstation.

Rules for several agents that share a computer, a tree or a design are in [`several-agents.md`](several-agents.md).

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
- **A check that is stopped for taking too long takes its children with it, and says so.** A tool gave each check a time limit through its library's
  own timeout. That stopped the shell and not the test driver which the shell had started, and the driver went on for half an hour with nobody to read
  it. The tool then failed over the stopped check's output, which comes back as bytes where text was asked for (Python's `subprocess`), and ended with
  a trace instead of "stopped after 1800 s". The command ended with a search of the log, so its exit code was 0. Now the tool lists the check's
  descendants before it stops anything, adds every process that works in the run's own folder, since an orphan has no parent to be found by, stops
  these by their numbers and says how many. An orphan made on purpose is gone in two seconds. (a private radio project, 2026-12-31)
- **Measure a time limit with the machine shared, not alone.** A check took 1,623 s when its author ran it alone, and its limit was 1,800. Beside a
  second run with four board builds it did not finish. A limit is there to catch a check that hangs, so it can be twice the longest honest run: that
  costs nothing when the check passes. (a private radio project, 2026-12-31)
- **Before a run of half an hour, run the half minute that belongs to your last edit.** One sentence went onto a page after the last quick check. A
  test of the page refused it, and the whole check, 493 planted faults and all, had to run again for one word. (a private radio project, 2026-12-31)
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
- **A job in the background never writes into the folder you work in.** A comparison of four settings edited the source with `sed`, one after another,
  and its last value replaced a decision made meanwhile. All figures of half an hour came from the wrong one, and no test noticed, because all four
  settings pass. Give each such job a copy of its own, and look twice at a result that comes out better than an hour before. (a private radio project,
  2026-12-31)
- **A scratch mirror built from symlinks writes into the repo it mirrors.** To test a shared checker against the sister
  board, an agent linked the sister repo's directories into a scratch dir and copied only tools/. The checker's default
  mode writes its report into hardware/checks/, so two test runs rewrote a file of the sister board's release (DroneChirp,
  2026-12-01). Copy, don't link, every directory a tool can write to, or run it with its outputs pointed into the
  scratch dir. Check `git status` in the other repo afterwards.
  A build step met it from the inside: it wrote its result through a link into the copy that was to stay untouched, and the bytes were the same by
  luck. Let a step write to a new file and rename it over the old name; that replaces a link and does not follow it. (a private radio project,
  2026-12-31; seen in the file dates)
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
  **Try each part of the last gate from a clean export hours before the end, one work at a time.** Six boards had builds that passed where their
  authors ran them. From an export three of the six stopped, each for another reason: a Python without the geometry library, a check that started
  itself again in a virtual environment that exists on one machine only, and a step that loads a maker's data file which the repository must not hold.
  (a private radio project, 2026-12-31)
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
  **Before a page goes back from a working copy, compare the copy's base with the real tree.** One page had been rewritten there meanwhile, and a
  plain copy would have undone that. (a private radio project, 2026-12-31)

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
- **Text for a file goes through the shell only inside a quoted here-document.** After `cat >> file <<EOF` the shell runs whatever stands between
  backquotes in the text. A log entry named two files in that way, and the shell tried to run both. Neither could be executed, so the names were only
  missing from the entry, and nothing stopped. Write `<<'EOF'`, bring in a value such as the time by another way, and read the entry once it is
  written. (a private radio project, 2026-12-31)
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
