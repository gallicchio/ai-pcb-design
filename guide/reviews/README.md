# Design reviews

Read before calling a design finished, and before setting up a round of reviews by other models.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Trace every path by hand before an order](design-reviews.md#authors-own-review)
- [The author's review: run every gate and read its numbers](design-reviews.md#design-review-through-copilot-cli)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Do it for every path that carries a frequency where a millimetre matters: [simulation/circuit-and-system.md](../simulation/circuit-and-system.md#simulate-the-circuit-the-copper-makes)
- A bias tee's RF bypass belongs at the RF choke's cold end, judged with its mounting inductance; a capacitor at a power choke's cold end can make things worse: [rf/parts-filters-and-links.md](../rf/parts-filters-and-links.md#matching-rf-parts-and-test-ports)
- Ask of every protection what it reads when its own supply is gone, and count the switches between a fault and the harm: [power/fuses-and-limits.md](../power/fuses-and-limits.md#fail-safe-enables-and-cut-offs)
- Run a new check on the old board first: it must find the known fault with the known number: [verification/planted-faults.md](../verification/planted-faults.md#faults-planted-on-purpose)
- After a small change let the router keep every line that is still allowed, and lift only what the change touches: [routing/router-and-closure.md](../routing/router-and-closure.md#maze-router-and-rip-up)
- A limit that protects a part is computed for the worst part that is still good, and the figure says which part it is for: [power/fuses-and-limits.md](../power/fuses-and-limits.md#limits-beside-limits)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [design-reviews.md](design-reviews.md) | Design reviews | 26 | 21 KB (~5k tokens) | 2026-12-31 |
| [outside-review-rounds.md](outside-review-rounds.md) | Outside review rounds | 6 | 34 KB (~8k tokens) | 2026-12-28 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Design reviews](design-reviews.md)

**[Author's own review](design-reviews.md#authors-own-review)** (8 rules, newest 2026-12-31)

- Read the last revision's bring-up log against every new block
- Self-critical review: End with the most likely causes of a dead-on-arrival board and what mitigates each (Lorenz P3: "If I got these back and told you t
- Trace every path by hand before an order
- A figure in a review comes from the data, not from memory
- Give the author's review two fresh readers for the tables
- When the sheets are drawn, read each block against the data sheet's figure, rendered and looked at, not only its text
- Have a second agent read the finished netlist against the data sheets before any copper is laid, and give it the sheets and not your conclusions
- Give a fresh agent the commit, the standard's text and leave to break the code: it finds what the author's tests cannot see

**[Acting on review findings](design-reviews.md#acting-on-review-findings)** (11 rules, newest 2026-12-31)

- A review package says what it leaves out
- A reason why a limit may be passed is itself a sum: do it
- When a figure stands above an absolute maximum, decide: change the design, or write who accepts it, how often and for how long
- A threshold row is checked at its worst corner, not at its typical value
- A finding may hold two faults: answer each sentence
- A cure is a change made late, fast and by the author alone: compare the whole board with the one before it, and have the changes read by somebody who made none of them
- Say what a cure does not cure: run it over the whole range, not only where the fault was found
- After curing a fault, make again everything that was made with it, from a search and not from memory
- After the board is whole, go once through every chip's data sheet for its demands alone: "must", "required", "do not", "no more than", "recommended", and each footnote...
- A review finding about an RF part's placement is a change, not a bench item
- Redo a reviewer's sum before using its number: the doubt can be right where the number is wrong

**[Design review through Copilot CLI](design-reviews.md#design-review-through-copilot-cli)** (7 rules, newest 2026-12-29)

- Which outside reviewers to run
- Four reviewers in parallel spent a month's Copilot credits and the additional budget in 67 minutes
- At its highest effort a reviewer spends the budget on the first question
- The author's review: run every gate and read its numbers
- Check the leftover findings, not only the severe ones
- Give an outside reviewer a made copy, outside the repository, not a clone
- Tell an order's reviewer how its files are written where one has misread them, and check a claim about a Gerber in the Gerber

### [Outside review rounds](outside-review-rounds.md)

**[Outside review rounds](outside-review-rounds.md#outside-review-rounds)** (6 rules, newest 2026-12-28)

- Before the order, give one fresh reader the questions above the board: is this the right architecture, will it work with what it must join, could it pass its standard,...
- An audit by fresh agents, one topic each, told to trust no number and to rederive it from the data sheets and the copper with their own scripts, finds what the builder...
- Before ordering a board that follows a published design, hold a review from first principles: one agent designs from the requirements alone, one lists what was taken o...
- Give the order's files to a reviewer of their own, with the release folder and the data sheets and nothing of the design's history
- Outside reviews: When the board is ready, write a brief for other LLMs and keep everything about the reviews under one `design_reviews/` directory
- A reviewer can misname itself
<!-- index:end -->
