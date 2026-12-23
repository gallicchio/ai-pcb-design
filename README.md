# ai-pcb-design

How an AI coding agent designs, checks, orders and brings up a printed circuit board: what
went right and wrong on a couple of dozen agent-designed boards, organised so that an agent
reads only what its current step needs.

It is written for any capable coding agent (Claude, GPT, Gemini, Kimi, Grok and whatever
comes next) and for the people who work with them. **Agents start at [AGENTS.md](AGENTS.md).**

## What is in it

| | |
|---|---|
| [AGENTS.md](AGENTS.md) | The one page every agent reads first: how to use the rest, which topics to read at each stage of a board, and the few checks no board ships without. |
| [guide/](guide/README.md) | The rules, by topic: planning, parts, schematic, placement, routing, silkscreen, mechanical, verification, reviews, manufacturing, firmware, bring-up, and the specialities (RF, fast digital, analog, power). Each topic opens with an index of every rule's first words. |
| [tools/](tools/README.md) | A catalog of scripts that worked on real boards, with a pointer to the best copy of each, and the few tools that live here. |
| [boards/](boards/README.md) | The boards the lessons came from: what each is, how far it got, and what it is the best example of. |
| [MAINTAINING.md](MAINTAINING.md) | How to add or change a lesson, how the repository stays small enough to read, and the privacy rules. |
| [LEGACY.md](LEGACY.md) | Where each section of the old single file, `CLAUDE_PCB.md`, went. |

## Using it for a board

Clone it beside your board repositories, then put this in the board's `AGENTS.md` (or
`CLAUDE.md`, `GEMINI.md`, or whatever your agent reads):

```markdown
## PCB design lessons

Before any PCB work, read `../ai-pcb-design/AGENTS.md`
(https://github.com/gallicchio/ai-pcb-design) and follow its route for the stage you are at.
When this board teaches a lesson that the next board would need, record it there, as its
`MAINTAINING.md` says, in the same session.
```

## How to take what it says

Every rule records something that happened on a real board: a request the owner had to make,
or a fault that a fab, a reviewer, a check or the bench found. Each gives its reason, its
evidence and the date, so a reader can judge it. None of it is a mandate. An agent that can
do better, or that has newer information, should do better, and then change the rule so the
next agent starts from there.

The same goes for the tools: the catalog says what worked and how well it is proven. Nobody
is obliged to use them.

## How it stays readable

The file this replaces grew to 720 KB in a few months, most of it appended. Here:

- an agent reads one entry page and then only the topics its stage needs;
- every topic's index is generated from the rules' own first words, so it cannot drift;
- pages have size budgets, and `scripts/check.py` fails when one is exceeded;
- a lesson is filed under its topic and merged with the rule it sharpens, never appended to
  a diary; a rule that has stopped being true is rewritten or deleted;
- every rule carries its board and date, and version-bound facts name the version.

## Where it came from

Jason Gallicchio's boards, designed with coding agents from mid-2026: see
[boards/](boards/README.md). Until December 2026 the lessons lived in one file,
`CLAUDE_PCB.md`, a snapshot of which was published in
[GPiBridge](https://github.com/gallicchio/GPiBridge). Wei Liu's
[pcb-design-skills](https://github.com/liuweiseu/pcb-design-skills) packages a November 2026
snapshot of that file as an installable plugin of skills; this repository is the continuation
of the original, as plain Markdown that needs no installation.

## Licence

MIT: see [LICENSE](LICENSE). Use it, change it, and send back what your boards teach you.
