# Maintaining this knowledge base

For any agent or person about to add or change something here. `AGENTS.md` is how to *read*
the repository; this page is how to *change* it.

## What a rule is worth

Every rule records something that happened: a request the owner had to make, or a fault that
a fab, a preview, a reviewer, a check, a simulation or the bench found. That evidence is why
a rule deserves attention. It is not a reason to obey a rule that has stopped being true.

- A more capable agent, a newer tool or better information may beat what is written here. Then
  do the better thing, and **change the rule in the same session**, saying what changed and why.
- Do not leave behind a rule you knowingly did not follow. Either it was right and you should
  have followed it, or it was wrong and the next reader should not meet it.

## When to record a lesson

At once, in the session that taught it, not at the end of the board.

Record:
- a request from the owner that would apply to the next board as well;
- a fault that a rule or a check would have caught earlier;
- a tool's behaviour that cost time and will cost it again;
- a rule here that turned out wrong, out of date or unclear;
- a tool or workflow that worked and that the next board could reuse (`tools/README.md`).

Do not record: one-off choices about one board's content, status, or the story of what was
done. Those belong in the board's own repository.

## Where it goes

1. **Search first.** `grep -rn -i "<a word from the rule>" guide/`, or read the topic's
   `README.md`: it lists every rule's opening words.
2. **If a rule already says it, sharpen that rule** and add the new citation. Do not write a
   second rule.
3. **If it contradicts a rule, rewrite the old rule in place** and say what changed and when.
   Git keeps the old text. Never leave two rules that disagree, and never append an "update:"
   paragraph under a rule that is now wrong.
4. **Otherwise add it under the heading it belongs to**, in the topic a reader would be in
   when they need it (the table in `guide/README.md`). Choose by what the reader is doing, not
   by which board taught it: a silkscreen clearance learned on an RF board goes to
   `guide/silkscreen/`.
5. **If it spans two topics, write it once** and add a one-line pointer under "Rules filed
   elsewhere" in the other topic's `README.md`.
6. **If you cannot place it in a minute, or you are in the middle of something,** put it in
   `INBOX.md`. The inbox is capped; file its entries at the next pause, and never start a new
   board with entries in it.

There are no "lessons from board X" sections. The file this repository replaced grew 32 of
them in two months, one of 117 KB: nobody choosing a rule for the job in hand reads a diary.
The board and the date go in the rule's citation.

## How to write a rule

```markdown
- **Count pads, not pad numbers.** Four BNC posts numbered "2" collapsed to one in a dict
  keyed by number, and 9 joints a board went missing from the cost (op-amp, review round 1,
  2026-10-27). `mfg/cost.py` now counts pad objects.
```

- **A bold lead that is the rule**, as an instruction or a plain statement of fact. The
  indexes are built from the leads, so a lead must make sense with nothing around it.
- **The reason is required**: the failure it prevents, with the real numbers (mm, mA, dB, °C,
  part codes). A rule without its reason is dropped the first time it is inconvenient.
- **The citation is required**: the board and the date (`(GPiBridge, 2026-11-21)`), or the
  book or application note. When the owner asked for it, quote the owner's words.
- **Say how it is checked**: the script that now fails the build, or how to check it by eye.
  A rule that a script enforces is worth more than one that has to be remembered.
- **Say how well it is known.** Measured on the bench, found by a fab, seen in a preview,
  found in review, simulated, or "from the literature, not yet tried on a board". Do not write
  an estimate as a measurement.
- **Name the version when the fact belongs to a tool or a vendor**: "KiCad 10.0.6", "openEMS
  0.37", "JLCPCB's order form as of 2026-12". It is how a later reader knows when to retire it.
- **Not tied to one LLM.** Write "the agent". When a lesson is true of one harness or CLI
  only, name it in the lead ("Claude Code's Bash tool runs each command as `bash -c`...").
- Plain English, short sentences, numbers with units, sub-bullets for lists of cases. Name
  tools and files as they are in the board's repository, so a reader can find them.

## Keeping it small enough to read

The repository is useful only while a first-time reader can find what matters without
reading everything. `scripts/check.py` enforces the budgets; the judgment is yours.

- **`AGENTS.md` stays a page of routing** (12 KB). A new rule almost never belongs there.
- **Each topic's "Start with these" list holds at most ten rules.** Adding one means deciding
  which one leaves.
- **A rule file over its budget (48 KB) is split by heading** into two files of the same
  topic. Move whole headings, fix the links, rebuild the indexes.
- **Prune.** When a tool changes, a part is discontinued, or a check now makes a rule
  impossible to break, delete the rule or fold it into one line saying what replaced it.
- **Promote.** When a board proves a rule that was only "from the literature", rewrite it
  with the board's numbers and citation.
- **Merge.** Two rules that a reader would always need together become one.

## After any change

```sh
python3 scripts/build_index.py     # the indexes are made from the rule files
python3 scripts/check.py           # privacy, links, budgets, indexes, structure
git add -A && git commit -m "routing: a tie to a generator's via needs its own via (DroneChirp)"
```

Commit messages name the topic and the rule in a few words, with the board. Push when the
owner has said this session may push.

Once per clone, turn on the hook that runs the check before every commit:

```sh
git config core.hooksPath .githooks
```

## Privacy: this repository is public

Lessons from private boards belong here too. A lesson is about physics, parts and tools, and
almost never needs the private detail it was learned beside.

**Never write here:**
- a path that names a home directory (`/home/<name>/...`), where the owner keeps things, a host
  name or a machine's name (`~/.local/...` for where a tool is installed is fine when the rule
  needs it; say whose machine);
- the name, user name or e-mail address of anyone but the owner (Jason Gallicchio, who is
  named as the author and quoted throughout);
- family or personal details, who pays for what, accounts, privately negotiated prices;
- credentials of any kind;
- what a non-public board is for, who it is for, or how it works, beyond what the rule needs.

**Writing a lesson from a private board:** state the rule, its reason and its numbers, and
cite the board by a neutral description and the date: "(a private RF front end, 2027-02)". If
the lesson cannot be understood without the private part, put the public part here and the
rest in the private overlay.

**The private overlay** is a separate, private git repository cloned into `private/`, which
this repository ignores. It holds the deny list (`private/denylist.txt`: words and patterns
that must never appear in the public tree, each with its reason), notes that cannot be
published, the index of private boards, and the audit trail of the migration from
`CLAUDE_PCB.md`. An agent that has it reads `private/README.md` after `AGENTS.md`.
- Never copy text from `private/` into the public tree.
- When a private board teaches a lesson, add the words that would identify it to the deny
  list **before** writing the public rule.
- When a board becomes public, move its notes into the public tree and take its words off the
  deny list.

**The scan.** `scripts/check.py` fails on home-directory paths, e-mail addresses, private
network addresses, credentials and every term on the deny list. Without the overlay only the
pattern scan runs, and the check says so. A line that legitimately needs to show such a
pattern (a rule about home-directory paths, say) carries the comment `privacy-ok`.

**If something private is committed:** stop and tell the owner before pushing. Once pushed,
it has to be treated as published: removing it means rewriting history, and a credential
has to be revoked, not just deleted.

## The other pages

- **`tools/README.md`** points at the best copy of each proven tool. When a board improves a
  tool, move the pointer and say what improved. When a tool has no public home, copy it
  under `tools/` with its tests.
- **`boards/README.md`** has one entry per board. Update a board's status and its "best
  example of" line when they change. `boards/history.md` is the old file's own table and
  status notes, kept as they were.
- **`LEGACY.md`** maps the sections of the old `CLAUDE_PCB.md` to their new places. Board
  repositories cite the old section numbers; leave the map alone.

## Changing the structure itself

You may reorganise this repository: topics, files, this page. The test is whether a
first-time reader reaches what they need sooner. Keep four things: one entry page that routes
by stage; indexes generated from the rules' own words; a passing `scripts/check.py`; and a
line in `LEGACY.md` for anything that moved.
