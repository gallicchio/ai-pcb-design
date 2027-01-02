# Working with the owner

Read `with-the-owner.md` at the start of any board for Jason Gallicchio: what he expects in the log, the questions file, commits and the hand-offs. Read `figures-and-documents.md` before you draw a figure or write a README or a page. An agent working for someone else can skim it as one owner's standing requests.

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Renders of parts with no 3D model: [kicad/footprints-and-3d-models.md](../kicad/footprints-and-3d-models.md#footprints-net-ties-and-3d-models)
- Datasheets go in `datasheets/`, gitignored for copyright: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#data-sheets)
- When a part's real price or lead time moves the board's cost by a large factor, stop and ask,: [planning/before-the-schematic.md](../planning/before-the-schematic.md#budgets-estimates-and-prices)
- A 3D model for a part the library lacks: start from the nearest library model and change it to the drawing: [kicad/footprints-and-3d-models.md](../kicad/footprints-and-3d-models.md#footprints-net-ties-and-3d-models)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [figures-and-documents.md](figures-and-documents.md) | Figures, the README and documents for readers | 32 | 33 KB (~8k tokens) | 2027-01-01 |
| [with-the-owner.md](with-the-owner.md) | Working with the owner | 29 | 15 KB (~4k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Figures, the README and documents for readers](figures-and-documents.md)

**[Figures that outlive the conversation](figures-and-documents.md#figures-that-outlive-the-conversation)** (13 rules, newest 2026-12-31)

- Every image and infographic shown to the user goes in the repo
- Name what is compared, not when
- Put the conditions in the title
- Define the metric on the figure,
- The same names go into the data files' keys
- Check the rendered PNG for clipped titles and notes
- Write the page the collaborators need while you wait on them
- In a figure, mark the choice that the text states
- A limit line is in the units of the curve that it crosses: compute it in the script from the goal
- Say what the thing is, then its letter, wherever it is named: "the 16 W amplifier board (board B)"
- A figure must be readable with its caption covered: ask of your own whether you could name every trace
- A picture that explains takes its numbers from the file that publishes them, and a check says without drawing whether it still shows today's
- Design a picture for the width at which it is shown, and look at a copy of that size before you accept it

**[README as a showcase](figures-and-documents.md#readme-as-a-showcase)** (12 rules, newest 2026-12-31)

- Content: (Jason, DroneChirp, 2026-11-26) - 3D renders of the board (top and bottom) and of its enclosure, if it has one; - a short motivati
- A front page opens with one sheet that shows every part alone under its name
- A table of 47 rows is not read; seven small ones are
- Credit and contact: "Designed by Jason Gallicchio and Claude", linking CLAUDE_CODE_CHAT.md, and his contact line at the very bottom
- Upkeep: keep a script (`tools/readme_figures.py`) that regenerates the renders from the current board, and refresh them at every release
- A picture that shows what the thing does needs a scene, not only KiCad's render of the bare board
- A tutorial teaches the technique first; the board gives it numbers and a destination
- A field solve of the board's own copper makes the best film of what a signal is, once it is drawn as a voltage
- Let the program that saves a film pace its captions and refuse a text that leaves the picture
- The schematic in a README: a page a picture, small enough for git
- Check each README number against its source, not against your own notes
- A 3D model that stands in for the ordered part must match it on all four sides, not only in pins and shell

**[Documents for a student and an assistant](figures-and-documents.md#documents-for-a-student-and-an-assistant)** (7 rules, newest 2027-01-01)

- A repository is written for two readers: a student, and an AI assistant that the student points at it to ask questions at every level,
- Let one tool write the cost tables from the boards' own files
- Give each piece of work one file of numbers, and let one tool write the page of numbers from all of them
- A page of reasons says more than its sources on the first draft: give every row the place where it is shown, and open that place for every row before the commit
- In a page on use, mark every step designed, simulated or not built, and look each claim up again before the commit
- Read the pages once as the person who holds the thing: what do I plug in, what do I press or type, what do I see?
- A limit or a piece of history quoted from memory costs half a minute to read at its source

### [Working with the owner](with-the-owner.md)

**[Log, questions and decisions](with-the-owner.md#log-questions-and-decisions)** (12 rules, newest 2026-12-31)

- Log everything: Each prompt goes verbatim, with minor typos fixed, into the project's `CLAUDE_CODE_CHAT.md`, followed by your response
- Questions: Ask in the chat and in a temporary `QUESTIONS.md`; he answers in `ANSWERS.md`
- "Go all night": Keep going, log progress in the chat as you go, and write findings down before a session or the power could die (GPSDO r28)
- Be opinionated: Recommend, with the trade-off stated; do not survey options you will not pursue (GPSDO P14)
- A figure from an agent's hand-back goes to the owner as "by its author's account" until a second pair of eyes has read it
- Work a remedy out before you recommend it, or call it a guess
- Every request is a lesson
- A one-line instruction ("wait until 14:00", "keep going") changes what happens next
- When a project starts from earlier work in the same session,
- Check the log against the transcript
- One conversation that plans several boards is kept whole in a `shared/` directory that is byte for byte the same in each board's repository
- In a repository that will be public, a prompt that names a private project is logged with the name replaced, and the owner is told

**[Revisions, git and licences](with-the-owner.md#revisions-git-and-licences)** (8 rules, newest 2026-12-30)

- Rev A until ordered
- Before a first order, say what rev A is worth if it misses: Jason sets the quantity from that
- Git: in a board's own repository, commit often and push at milestones
- Ask which boards were really made before writing anything that protects the old revision
- Work goes into `main`; do not park it on a side branch to wait for an answer
- Open source by default, permissive
- Licence: CERN-OHL-P-2.0 for hardware, MIT for software (LICENSE and LICENSE-HARDWARE.txt), unless Jason says otherwise
- Snapshot before a rebuild when nothing is committed

**[Naming boards and tiles](with-the-owner.md#naming-boards-and-tiles)** (4 rules, newest 2026-12-31)

- Give a new board a new name
- Give a family of boards one letter each, and name a tile by its letter and a number, in lower case
- A rename must never move a name onto something else
- Short codes collide as soon as pages are read together: give the codes of a page a form that no other page uses

**[Tasks left to a person](with-the-owner.md#tasks-left-to-a-person)** (5 rules, newest 2026-11-25)

- Minimise what Jason must do beyond uploading the JLCPCB order,
- Some sources refuse automated fetches (403s, bot checks), some time out, some sit behind a sales contact, and some facts live only with another team
- Add an item the moment a fetch fails
- Mark the items that block work now,
- When an item comes back, read it, redo what depended on it, record what it says in the document that uses it and in CLAUDE_CODE_CH
<!-- index:end -->
