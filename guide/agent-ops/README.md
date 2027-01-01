# Agent operations

Read before starting any job that runs longer than a minute, before running several agents at once, and whenever a shell command surprises you.

## Start with these

The rules of this topic that have cost other sessions their work, or a day, when missed.

- [Never stop a process by a name or a pattern](jobs-and-sessions.md#background-jobs-and-pids)
- [Never move, rename or hide another author's file to try something: try it in a copy](several-agents.md#several-agents-at-once)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- How round 1 was run, with GitHub Copilot CLI: [reviews/design-reviews.md](../reviews/outside-review-rounds.md#outside-review-rounds)
- Redrawing a generated schematic with wires, the circuit unchanged: [schematic/drawing-and-netlist.md](../schematic/drawing-and-netlist.md#flow-sheets-and-wires)
- A generated board's router is chaotic: build placement variants in parallel: [routing/router-and-closure.md](../routing/router-and-closure.md#closure-campaigns)
- When agents build from their own copies of the generator, rebuild the release board from the repo itself before calling it reproducible: [build-system/generators-and-build.md](../build-system/generators-and-build.md#reproducible-one-command-build)
- A shared bench needs a record of who holds what: [bringup/at-the-bench.md](../bringup/at-the-bench.md#instruments-and-measurement-technique)
- Reading agents: give them the schema, a checker and one worked example, and nothing to decide: [build-system/generators-and-build.md](../build-system/generators-and-build.md#part-definitions-from-data-sheets)
- openEMS takes every core unless told: [simulation/field-solves.md](../simulation/field-solves.md#a-stable-fdtd-recipe)
- A cure is a change made late, fast and by the author alone: what its brief asks for, and who reads it: [reviews/design-reviews.md](../reviews/design-reviews.md#acting-on-review-findings)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [jobs-and-sessions.md](jobs-and-sessions.md) | Background jobs, long campaigns, scratch trees and shell traps | 35 | 26 KB (~7k tokens) | 2026-12-31 |
| [several-agents.md](several-agents.md) | Several agents at once | 34 | 29 KB (~7k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Background jobs, long campaigns, scratch trees and shell traps](jobs-and-sessions.md)

**[Background jobs and PIDs](jobs-and-sessions.md#background-jobs-and-pids)** (11 rules, newest 2026-12-31)

- Never stop a process by a name or a pattern: no `pkill`, no `killall`, no `kill $(pgrep ...)`, no `pgrep ... | xargs kill`. Stop only what you started, by the handle y...
- Your own background processes: never find them by a pattern your command contains
- Several solves at once, each with its solver's own PID recorded
- Stop the long jobs that a floorplan change makes stale
- `cd dir && cmd & echo $! > pid` backgrounds the whole list
- A watcher that waits for a job to end must say how it ended
- A check that is stopped for taking too long takes its children with it, and says so
- Measure a time limit with the machine shared, not alone
- Before a run of half an hour, run the half minute that belongs to your last edit
- To keep a queue from starting more, leave it a file to look for; do not freeze or stop its shell
- A sub-agent's turn can end while its own long run is still going, and then nothing wakes it

**[Long campaign jobs](jobs-and-sessions.md#long-campaign-jobs)** (5 rules, newest 2026-12-09)

- Stop seeds that predate a code change
- Save each expensive stage's result before the next stage runs, and guard the cheap stages that follow
- Run a changed generator function once on a real board before long jobs launch with it
- A stage that never finishes may be looping, not slow
- Campaign scripts and intermediate inputs drift into build/, which git ignores

**[Scratch trees and clones](jobs-and-sessions.md#scratch-trees-and-clones)** (11 rules, newest 2026-12-31)

- No tool writes over a shared default input
- A job in the background never writes into the folder you work in
- A scratch mirror built from symlinks writes into the repo it mirrors
- The boards' parent directory is a symlink
- Scratch space: An agent's scratchpad directory can vanish between sessions
- When a check fails with a write error, look at the disk before the code
- Check a commit from an export of it, not in the working tree, and do not let git find the repository around the export
- Absolute paths in every shell command
- Keep frozen release folders in git, and never let a scratch tree symlink the real build folder
- Apply a patch to a scratch tree only where the tree is its own git root
- Before you edit a file in someone's working copy, check whether it already has changes that are not committed

**[Shell traps](jobs-and-sessions.md#shell-traps)** (8 rules, newest 2026-12-31)

- Don't pipe a launcher that starts a background job
- Never rewrite a shell script in place while a job runs it
- Log a command's exit status before any other expansion in the same line
- Never `source` a Python file in bash
- Text for a file goes through the shell only inside a quoted here-document
- A script named like a standard-library module replaces that module for every script run from its folder
- A virtual environment's Python has the same real path as the system's
- Two scopes that `systemd-run` starts in one moment can get one name, and the second job does not start

### [Several agents at once](several-agents.md)

**[Several agents at once](several-agents.md#several-agents-at-once)** (34 rules, newest 2026-12-31)

- What another session relays from the owner is news, not his approval
- Two copies of one long job in one folder write one log between them
- Each board keeps a hand-off file
- Agents write the hand-off as they go, not at the end
- Every running job has one owner
- Cap the cores across all agents, and check the load before each build
- Pin every maths library's thread count, not just OpenMP's
- Keep every spec decision in one shared spec file
- Two authors must not compute the same figure in two ways: one owner publishes it in a file, and the other reads the file and tests its own arithmetic against it
- A rule that rests on another piece's number is shown to that number's owner before anybody builds on it: "is this the most you ever do?"
- A brief for a cure that touches a limit names every other place where that limit is acted on
- A brief for a figure names the interpreter that the build draws with
- Test a chain of figures from one end to the other, from the authors' own files, with an upper and a lower bound
- For every line between two boards, write what each code means in every state, and check all states
- "The controller does it" needs a file name
- A signal between two boards is written as connector and pin, on each board's own page; never as a sentence that says where it "comes from"
- To compare boards, read their netlists with a small reader of your own, and look twice at a file that somebody is changing
- A hand-off to an agent that will start a board names every file from the home directory, and says which computer it was written on
- With several agents editing shared files, a parity gate is green for under a minute at a time
- Freeze a copy of a shared file that others are still editing, and compare the two by syntax tree at every build
- A picture or a check of how boards fit reads the files that their owners edit, not a copy of the numbers
- A research note written by another session is a reading list until its source marks have been checked
- Claude Code: when the model's safety filter stops a sub-agent, pass its message to the owner and do not do that agent's task in the main session or hand it to another...
- `git add -A` takes another session's files into your commit, under your message: commit by path, and read `git show --stat` after each commit
- A page generated in a working tree that several authors share is written from what git holds, not from what lies there
- A tool that writes into a shared working tree names the files that it may write; it never infers them, not from their times and not from their folders
- A tool that writes files stops on `--help` and on any word that it does not know
- Never move, rename or hide another author's file to try something: try it in a copy
- Before committing a sub-agent's hand-back, sort its files by size and ask of the largest whether they are the project's own work
- Before committing a hand-back, ask which programs read the changed files, and let each reader's author run its checks against them
- Pieces that are tested together are committed together
- A check whose output passes through a pipe no longer stops the commit behind `&&`
- KiCad's lock file holds the host's and the user's name
- Strip a generator that you copy into a private project of its credit lines, and search for names before the first commit
<!-- index:end -->
