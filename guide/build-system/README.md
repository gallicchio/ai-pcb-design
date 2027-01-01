# Build system

Read when setting up a board's repository and generators, and whenever a number or a file is about to exist in two places.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [All paths are relative](generators-and-build.md#reproducible-one-command-build)
- [One place for every parameter and every computed passive](generators-and-build.md#one-source-of-truth-per-fact)
- [Number the probe points by name, never by the order they were drawn](generators-and-build.md#one-source-of-truth-per-fact)
- [Never replace a string you have not proved non-empty](siblings-and-documents.md#scripted-edits-and-renames)
- [A fix found on one board goes to every board that copies the part, the same day](siblings-and-documents.md#sibling-boards-and-revisions)
- [Add a check script to both boards' release gates](siblings-and-documents.md#sibling-boards-and-revisions)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- A picture beside every place a bring-up step names: [bringup/bring-up-plans.md](../bringup/bring-up-plans.md#bring-up-plans-and-documents)
- Every footprint against the part that will stand on it, and none passed over: [verification/gates.md](../verification/gates.md#checks-no-board-ships-without)
- pcbnew from a script: [kicad/kicad.md](../kicad/kicad.md#pcbnew-from-a-script)
- Run every electrical rule on every pin in every power state, and name the states: [verification/pin-audit-and-circuit-rules.md](../verification/pin-audit-and-circuit-rules.md#electrical-rules-on-a-circuit-model)
- A repository is written for two readers, a student and an AI assistant: [working/figures-and-documents.md](../working/figures-and-documents.md#documents-for-a-student-and-an-assistant)
- Give each piece of work one file of numbers, and let one tool write the page of numbers from all of them: [working/figures-and-documents.md](../working/figures-and-documents.md#documents-for-a-student-and-an-assistant)
- A page generated in a working tree that several authors share is written from what git holds, not from what lies there: [agent-ops/several-agents.md](../agent-ops/several-agents.md#several-agents-at-once)
- A tool that writes into a shared working tree names the files that it may write; it never infers them: [agent-ops/several-agents.md](../agent-ops/several-agents.md#several-agents-at-once)
- A safety figure that was derived is computed again when its inputs are solved: [planning/before-the-schematic.md](../planning/before-the-schematic.md#budgets-estimates-and-prices)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [generators-and-build.md](generators-and-build.md) | Generators, sources of truth and the build | 54 | 43 KB (~11k tokens) | 2026-12-31 |
| [siblings-and-documents.md](siblings-and-documents.md) | Sibling boards, scripted edits and generated documents | 34 | 21 KB (~5k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Generators, sources of truth and the build](generators-and-build.md)

**[Reproducible one-command build](generators-and-build.md#reproducible-one-command-build)** (17 rules, newest 2026-12-31)

- Every generator is a step of the one build command: `grep` the build script for each script in `gen/`
- One command makes everything
- Give every generated file that goes into the repository a largest size, in the program that writes it
- Reproducible from a fresh clone
- All paths are relative
- A stage refuses an input whose own check failed
- Let the build keep a digest of every file that each step read and wrote, and give it a command that only compares
- A stage that reads another stage's output must make it if it is missing
- "Laid by the same generator code" does not mean "the same copper" as a board that went through reworks
- With git worktrees, what git ignores goes stale in the main checkout
- After merging parallel branches, look for table entries defined twice, and rebuild
- When agents build from their own copies of the generator, rebuild the release board from the repo itself before calling it reproducible
- Moving a jack moves what was behind it
- The pcb stage reads the tiles' JSON written by the sch stage
- The settings a shipped board was built with are the generator's defaults, or they are in a tracked file
- After a change in a generator, compare the output with the last commit, form by form, without the identities
- A file the generators read is made by the build, not by a tool somebody ran once

**[One source of truth per fact](generators-and-build.md#one-source-of-truth-per-fact)** (12 rules, newest 2026-12-31)

- One source of truth per fact
- One place for every parameter and every computed passive
- Number the probe points by name, never by the order they were drawn
- One budget file has many readers
- A result that rests on another board's number, its page and its tests read that board's file; none of them keeps a copy
- A table's key is a name and not the value it stands for: a field of its own says what each entry gives
- Keep the old board's block beside the new one
- Loads declared outside the PCB follow the budget too
- A simulation run "just to check" can overwrite the output the documents cite
- A table the board's Python and the schematic's Python share must import nothing
- A `try: ... except Exception` does not catch SystemExit
- A committed copy of another committed file gets corrected, and the next build puts the error back: let the step that writes the copy stop when somebody edited it

**[The circuit as a model, the schematic as a view](generators-and-build.md#the-circuit-as-a-model-the-schematic-as-a-view)** (2 rules, newest 2026-12-30)

- Make the circuit a typed model before anything is drawn
- Declare every loose end, with who will take it

**[Part definitions from data sheets](generators-and-build.md#part-definitions-from-data-sheets)** (4 rules, newest 2026-11-25)

- A part definition is a transcription with a line cited for every value, checked by program
- A definition is for one orderable part number
- When two tables of one data sheet disagree, record both with their lines
- Reading agents: give them the schema, a checker and one worked example, and nothing to decide

**[Generator structure and hygiene](generators-and-build.md#generator-structure-and-hygiene)** (13 rules, newest 2026-12-30)

- Choose the sheet and the board's place on it before the first route, and write page, origin and title block from one generator constant
- Every tool must ask the file where its board is
- A cache keyed on a file's size and mtime must also record what its numbers mean
- A pad table keyed by pad number loses pads
- One hand-laid geometry per circuit kind, reused with an offset
- A tile's local net names share a namespace with its helpers'
- Run the stage that consumes your edit
- Pass every width: A ground stub that defaults to "the tile's first wire" took a 1 mm motor rail's width on two tiles and shorted the pads beside it
- Write the final expression, not a placeholder
- A generator that checks itself against the thermal model catches a stale layout
- Match a footprint by more than a word in its name
- A pass vendored from another board: check each of its functions is called
- A consumer's fallback hides a producer's missing key

**[Determinism](generators-and-build.md#determinism)** (6 rules, newest 2026-12-31)

- Gerber and drill files carry the time they were plotted
- Hash every UUID the generator writes
- KiCad gives new items random UUIDs, so a script that picks among items by UUID (e.g. the first DRC marker's item) is not repeatable: a rerun of the same step on the sa...
- Check that a generator change touched only what it meant to by comparing boards as sets of items, not by line diff
- A clean-up that runs only under a one-off flag must run at every build
- A committed generated file must come out the same on every run

### [Sibling boards, scripted edits and generated documents](siblings-and-documents.md)

**[Sibling boards and revisions](siblings-and-documents.md#sibling-boards-and-revisions)** (17 rules, newest 2026-12-26)

- A second board from the same pipeline
- When one board's script reuses another's, assert which folder each shared module came from
- Two boards that share a release script share its scratch files
- With both seeds set KiCad may still write the same items in another order
- Board IDs: To tell variants apart in one firmware image, look first for a resistor that both boards already have in the same place, and fit i
- A board's placement record is not a shared file, even if its code is generic
- The next revision's netlist beside the released one, from the same generator
- Draw a part added late at the END of its sheet
- Variants of one instrument keep one harness
- A fix found on one board goes to every board that copies the part, the same day
- A new footprint goes into a folder of its own, not into the previous revision's
- After changing a generator that an older revision shares, rebuild the older revision in a copy and compare
- Classify every common file
- Add a check script to both boards' release gates
- Number every cross-board change
- Where code must differ only in numbers,
- Make every shared step say which board it tested

**[Scripted edits and renames](siblings-and-documents.md#scripted-edits-and-renames)** (5 rules, newest 2026-12-30)

- Never replace a string you have not proved non-empty
- Rename with a tokenizer, not a regular expression
- A document can hold two numberings
- Rename the file with its references
- After a scripted edit of a generator, list its definitions

**[Generated documents](siblings-and-documents.md#generated-documents)** (12 rules, newest 2026-12-31)

- Generated documents: From the source of truth, generate: - the pinout (ASCII art), a bring-up handbook and the end-user guide (GPSDO P29); - PDFs and P
- Look at the output
- Every page fits what is on it: sized to it, centred, filling it
- Bound every scripted edit of a hand-written document by the thing it replaces
- A document-claims check must collapse whitespace before matching
- Block diagrams are generated, annotated and pedagogical
- Give each tile its own picture in its handbook entry
- Generate the README's tables and the handbooks from one source
- An assembly drawing is plotted from Fab, silkscreen and outline, without the drawing sheet
- Numbers written into prose get a script that computes each one and looks for its words in the page
- A corrected dimension also lives in the parts list: let the last step of the build search every written file for retired numbers
- Check each connector's sentence in the documents against the model
<!-- index:end -->
