# Design reviews

The author's own review, acting on what a review finds, and reviews through Copilot CLI. The rounds of review by other LLMs are in [`outside-review-rounds.md`](outside-review-rounds.md).

## Author's own review

- **Read the last revision's bring-up log against every new block.** Rev A of CostasLink measured that switching its modulator off and on pushes the transmit LO by 7 to 16 ppb, and its notes
  said to mute a slot by a zero baseband instead. Two revisions later one new gate tied that modulator's disable to the transmit/receive switch, so that every slot would have done it, with no
  way round. All gates passed: no gate knows what the bench found. List each measured fault with the pin or the net it hangs on, and look for that pin in the new netlist. (CostasLink-FMC, 2026-12-26)
- **Self-critical review.** End with the most likely causes of a dead-on-arrival board
  and what mitigates each (Lorenz P3: "If I got these back and told you they didn't
  work, what would be the most likely cause?").
- **Trace every path by hand before an order** (CostasLink, Prompt 32; `docs/PATHS.md` is the pattern):
  hop by hop from each jack or pin through every series and shunt part to the next IC pin, with the DC on
  the node, the level, the coupling, and a second table of every port's impedance, operating range and
  absolute maximum against what the circuit presents.  A netlist walker (`tools/path_walk.py`) supplies
  the hops so nothing is from memory.  Walking the paths this way is what found the ADC filters drawn
  capacitor-first and the balun with no blocks (Prompt 31), which five reviewers reading the sheets had
  missed.
  **Give the walk to a reader who has the netlist, the board, the interface and the data sheets, and none of the
  design's history, and ask two things more of it: every state of every switch, with what stands on each throw and
  what that part may dissipate; and every level at each stage's minimum and maximum, not only its typical.** On
  DroneSAR-C such a reader (60 paths, 487 pins of 52 parts, 40 minutes) found no wiring error after three reviewers
  and every gate, and five things none of them had: a switch state no rule named, a power table that was one
  typical amplifier's, a level that leaves its window when three parts are at their minimums together, two jacks
  with no path to ground for DC, and two parts whose data sheets were in another board's folder. None changed the
  board; one became a term in the controller's logic and four became rules of the interface and the bring-up.
  (DroneSAR-C `design_reviews/2026-12-24_Claude-Fable_paths/`, 2026-12-24; computed from data sheets, nothing built)

Two days of gates had passed a board with five faults in the one part of it no gate looked at: the circuit between
the demodulator and the comparators, and between the connector and the modulator. All five were found by reading the
routed board against the schematic, net by net. (CostasLink-FMC, 2026-11-26)

- **A figure in a review comes from the data, not from memory.** Three in the first draft were wrong (a share, a
  distance, a count); each took one script to get right. (CostasLink-FMC, 2026-11-26)
- **Give the author's review two fresh readers for the tables.** The model that designed the board wrote the brief and
  answered it, and passed an enable that holds itself on. Two sub-agents of the same model, given only the netlist, the
  placed board, the data sheets and one table each to fill (every power pin and every state; every pair, connector and
  pad 1), and told not to read the author's notes, found two receivers that would probably have been dead, two supply faults and an exchanged bit order in
  about 25 minutes. The task was a table to complete, not "look for problems". (a private radar receiver board, 2026-12-23) Again on Hertz to
  Heart (2026-12-24): in under 14 minutes each, two such readers disproved the author's "no firmware can short the bridge" (4 us at a reset),
  found the 24 empty pours, and a buck with more output capacitance than its data sheet allows. On EGGdy Currents (2026-12-24) a third reader
  took the firmware against the data sheets, compiled it unchanged on the host, and found that a rule the author's own test "proved"
  (no fade under 300 ms) was broken on every fade: the test measured the limit the code used, not the rule. Give them copies in a scratch
  directory, so that they cannot read the repository by accident.
- **When the sheets are drawn, read each block against the data sheet's figure, rendered and looked at, not only its text.** Three faults came out of a circuit that had passed every rule and 45 planted ones; two of
  them had passed a reading of the text and showed at a glance in the maker's drawing (where a timing resistor goes, on which side of a series resistor a pull-up stands). Write down for each block which figure it was held
  against, and which parts were only looked up in a listing. (DroneSAR-D, 2026-12-25, by two readers: each passed over a fault that the other found)
- **Have a second agent read the finished netlist against the data sheets before any copper is laid, and give it the
  sheets and not your conclusions.** On a 129-part radio that had passed its author's own checks with no error, the review
  found no wrong pin but eight things to act on, among them: no dead time between a power amplifier (0.8 us to fall silent) and the
  switches that then join the receiver (0.2 us); no DC block between amplifiers and filters whose sheets say nothing of DC;
  a bias resistor taken from the wrong frequency row; a claim that a host's reset silences the transmitter, when the arming
  bit lives in the module. Three of the eight added parts, which after routing would have meant starting the copper again. (RabbitEars, 2026-12-23.)
  **Do it again when the board is laid out, for every board, with a reader who had no part in it.** Two boards that had passed every gate and dozens
  of planted faults were read that way before an order. Each reading brought four or five things to change, one of them a wrong circuit. Two were the
  same on both boards (heat holes open under solder paste, no fiducials): faults of the shared method, which no gate had been asked about. (a private
  radio project, 2026-12-31)

- **Give a fresh agent the commit, the standard's text and leave to break the code: it finds what the author's tests cannot see.** The same day that an IRIG-B encoder
  and decoder had passed five tests and a whole-design simulation, a reviewer that had seen none of the work checked the calendar over 95 million seconds with a model
  of its own (no error), then planted faults: several passed every test (a tens digit's carry, a stamp's lowest two bits). It named ten defects, nine of them outside the
  arithmetic: in what the PC's program concludes, in a claim about a delay, in tests that proved less than they said. All ten held up. (ECP5-white-rabbit, 2026-12-24)

## Acting on review findings

- **A review package says what it leaves out.** A package of text files had the order's Gerber archive and the bitstream missing, because binaries were left out
  to keep it small; the reviewer rightly reported "the release has no Gerbers and no bitstream" as a major finding. The package now carries a list of every file of
  the release with its size and hash, the archive's members by name, and "not in this copy" beside each one left out. (ECP5-white-rabbit, Kimi K3.1 Pro's second
  review, 2026-12-24)
- **A reason why a limit may be passed is itself a sum: do it.** A table of design rules let a shorted output carry 52 mA where the driver's maximum is 50,
  with the note "a short pulls the supply down first". The reviewer did the sum: the supply's switch limits at 129 mA at the least, the short draws 105. The note was
  wrong and had stood through the author's own reviews, because it read like a reason. The cure was a resistor's value. Search the rules table for every
  limit set above the data sheet's and for every "except", and compute each. (ECP5-white-rabbit, 2026-12-24)
- **When a figure stands above an absolute maximum, decide: change the design, or write who accepts it, how often and for how long.** "130 V of 120,
  for 0.8 us" stood on a board's page after its first review, and read like a cure. The maker's sheet says that this limit is the breakdown voltage of
  the open switch and names no time above it (TS8541L, page 30), and each new try into a loose connector is another pulse. Nobody had accepted the
  risk, and the page's list of what is not known did not have it. The cure was a line in a table of levels, 1.8 dB less at one frequency. (a private
  radio project, 2026-12-31; computed, found by a third reader)
- **A threshold row is checked at its worst corner, not at its typical value.** A converter's enable divider started it at 5.94 V typical for a 6 V input; with
  the threshold's own tolerance (5 % in the table, 8 % in the text of the same data sheet) the start moved to 6.3 or 6.5 V. The row had passed because it was
  written with the typical figure. Each row for a threshold now has three numbers: typical, latest, and the input it must start from. (ECP5-white-rabbit, 2026-12-24)
  The part that the threshold protects has a worst corner as well: [the worst one that is still
  good](../power/fuses-and-limits.md#limits-beside-limits). (a private radio project, 2026-12-31; computed)
- **A finding may hold two faults: answer each sentence.** A review's finding on eight chips' rotation ended "Also: the solder-mask web between the balls is 0.09 mm". The table of answers dealt with the
  rotation and called the finding done; the web was under JLCPCB's limit, and stood for two more days in files ready to order. Give every "also" a row of its own. (BenchPower, 2026-12-26)
  - **Read the reviewer's tables and dimension lists too, not only its numbered findings.** RabbitEars' table of answers had a row for each of 52 numbered findings. Two more faults, ground copper in front of the gold contacts
    and two parts in the mouth of the host's connector, stood as single sentences in a layout census and a dimension ledger, and were found again by the author after the order. (RabbitEars, 2026-12-26)
- **A cure is a change made late, fast and by the author alone: compare the whole board with the one before it, and have the changes read by somebody
  who made none of them.** Twelve cures of one review had moved eleven old parts and changed the tracks of 82 of 277 nets, because a router ran again.
  All twelve were sound. Beside them the second reader found a converter that had lost the direct way to its input capacitor, a new fuse too near to a
  screw, too little solder under two chips whose holes had been masked, and a worst-case sum that left out a term. None of it was in the list of
  cures. (a private radio project, 2026-12-31; found by a second reader)
  - A script of 40 lines lists what differs, part by part and net by net: places, turns, nets, tracks, vias, lands.
  - **The brief for a cure asks for three things:** a table of the findings with what became of each, every value that moved in a file which another
    program reads, old and new, and the order of commits that follows. One moved value, an amplifier's pad 31.6 K above its thermometer and no longer
    28.1, was compiled into a program's heat limit. (a private radio project, 2026-12-31)
    Let a script write that table of moved values. It showed that a new fault line stood in the circuit and on the page and not in the pin file that
    the control program reads, and that the file still held a time of 6 ms which the page had corrected to 70 to 121. A check now holds every
    connected pin of the controller against that file. (a private radio project, 2026-12-31; computed)
  - **Ask for a second fresh reader after the cures, for pictures and pages too.** Of 71 points on one board's pictures 64 were cured in one round.
    The next reader found 16 more, half of them in the new titles, and one caption that no longer fitted its redrawn picture. The heaviest, a limit
    line 2 dB off, had been there all the time. (a private radio project, 2026-12-31)
- **Say what a cure does not cure: run it over the whole range, not only where the fault was found.** A correction to a program that chooses the speed
  of a radio link was announced as the end of its going to and fro. Run over thirteen distances, it lowers the losses at five of them and ends the
  changes only at the one border where the power of the two modes differs most. One distance had looked like a proof. (a private radio project,
  2026-12-31; simulated)
  **A cure closes the case that was shown: ask which other line can bring the same state about.** Of five heavy findings in one program three were
  cured at the root. A number given out twice had been cured for a power cut, while another line set the same counter back on purpose [at each change
  of the key](../firmware/stored-state-and-limits.md#power-cuts-and-stored-state). (a private radio project, 2026-12-31; simulated by a third reader)
- **After curing a fault, make again everything that was made with it, from a search and not from memory.** The list of what had been published on one
  fault said "no figure", and one figure showed it for a day more. To tell a wrong picture from an old one, the logic of that day was taken out of the
  repository and run again: it gave the old picture to the pixel. (a private radio project, 2026-12-31; simulated)
  **Then search every page for the words that say that the cure has not come yet.** A board's cures were staged with its own page, the front page and
  the index, and two sentences on another page still said "in work". No check can know. Search for "in work", "not yet in" and "is curing" beside the
  piece's name before the gate starts, as you search for its old figures. (a private radio project, 2026-12-31)
  **When one wrong assumption is found, ask the same day who else made it.** A typical current in the place of the largest was found in one board's
  heat. It stood in that board's fuse, its copper's currents and its change of supply as well, and in the heat rule of a second board, where no test
  had seen it. Give such a number one home, and let the others read it. (a private radio project, 2026-12-31; computed)
  **An old figure hides in words, too.** "A third of the time" and "it is being cured" do not turn up in a search for numbers. Search for the words
  around the figure as well. (a private radio project, 2026-12-31; thirteen pages gone through)
  **Keep a list of the places that say "not yet" from the day on which they are written.** When a program catches up, every such sentence is wrong at
  once, and none of them has a number to search for. A test plan had a stopgap in several places, and it went quickly because its author had named
  them all on the first day. Without a list, search for "not built", "is to" and "does not yet", and search the scripts as well as the pages: one such
  sentence stood in a generated list, and a cure on the page alone would have lived until the next build. (a private radio project, 2026-12-31; read)
  **Search for the old behaviour, too, and not only for the part's name.** Pages said of a unit that it "only listens" in two states: with one switch
  open, and on a weak supply. By the circuit it is deaf in the first, because the switch takes the supply from the receivers as well, and started on
  the second its program ends at once. A search for the switch finds the first sentence. A search for "listen" finds both. (a private radio project,
  2027-01-01; found by a fresh reader, read in the netlist)
- **After the board is whole, go once through every chip's data sheet for its demands alone: "must", "required", "do not", "no more than", "recommended", and each footnote of the ratings.** Ask of each whether the board does it, with the pin's net and
  the part's value in hand. The blocks had been drawn from the same sheets and reviewed three times; this pass still found a converter whose coil gave less ripple than its control needs, a supply that rose in 46 ms where the chip behind it allows 20, 100 nF
  where 1 uF is "required", a negative rail that nothing held at ground at switch-off, and a power switch whose sheet asks for a diode wherever its output sees a coil. (CostasLink-FMC, 2026-12-29)
- **A review finding about an RF part's placement is a change, not a bench item.** (CostasLink rev A, 2026-10-29)
  - **Rev A:** reviewers flagged the decoupling distances before the order (REVA_CHANGES 35). They were carried as "to confirm", and the bench confirmed them.
- **Redo a reviewer's sum before using its number: the doubt can be right where the number is wrong.** A reviewer saw
  that a synthesizer's data sheet does not say in which clock tick a ramp's step takes effect, and that the start
  frequencies computed to hide its boundary spurs depend on it. True. It concluded that under the other reading "no
  exact quiet start exists": its second sum had N squared where N(N - 1) belongs. Counted cycle by cycle both readings
  have exact starts, 0.65 of a turn of the spur's phase apart. The answer was neither number: both candidates in the
  documents as conditional, and a function that turns the bench's measurement into the setting whichever way the part
  counts, tested against both. Its script was in its `work/` directory, which is why the slip could be found: ask
  every reviewer to leave its scripts. (DroneSAR, Kimi K3.1 Pro's review, 2026-12-24)

## Design review through Copilot CLI

- **Which outside reviewers to run** (one board, one round, so weak evidence; `design-reviews/EVALUATION.md`).
  GPT-6.3 Astra found both faults that changed the order, at 4,554 AI credits. Kimi K3.1 Pro found one of
  them and four true minor faults no one else did, at 8,544, with severities far too high. Grok 4.7 was cheap
  (2,275) and well calibrated but missed both. Gemini 4 Carbon delivered nothing (stopped by the quota before
  writing a finding). The author's own review, which read the gates' summaries instead of running them, said
  "order as is". Run Astra first; add Kimi or Grok as the budget allows. (CostasLink-FMC, 2026-12-16)
- **Four reviewers in parallel spent a month's Copilot credits and the additional budget in 67 minutes** (16,966
  credits, about $170). Two were stopped mid-run. One month of that plan's included credits holds one Astra run (about $46). Check the remaining credits first, run two at a time, and tell each reviewer to write every finding
  into its report the moment it is verified: Astra did and kept its findings; Carbon kept only a skeleton. (CostasLink-FMC, 2026-12-16)
- **At its highest effort a reviewer spends the budget on the first question.** Kimi K3 used $14.50 on one letter of a brief of twelve and parts of two others, and its findings table was still
  empty. Put first what nobody has looked at, and keep a dollar back: resumed with "no more checks, write up what you have", it gave seven true findings for $0.40. (ECP5-white-rabbit, 2026-12-29)
- **The author's review: run every gate and read its numbers.** "Every gate met" in a handoff is a claim about
  tools that can themselves be wrong (NaN, a stale constant, a skipped pin). Each outside reviewer who found a real
  fault found it by running a script and reading its output. (CostasLink-FMC, 2026-12-16)
- **Check the leftover findings, not only the severe ones.** After the round was graded, two agents checked the
  remaining 61 findings against the tree with file and line evidence (about 340 k tokens each). That found the jack's
  diode and confirmed the self-test path's isolation (62 to 86 dB against the board's own 100 dB), which the
  first pass had left "not checked". (CostasLink-FMC, 2026-12-16)
- **Give an outside reviewer a made copy, outside the repository, not a clone.** A clone carries the author's e-mail address in its history, and the chat log and the names of
  unpublished projects go to the model's host with it. `ECP5-white-rabbit/design_reviews/make_package.py` copies the committed files, the data sheets and the build logs,
  replaces names without moving a line, and refuses to finish if one is left. Started in a folder outside every repository, Copilot's sandbox could not write to the
  project, its `.git` or a sibling (tested), with no entry added to `~/.copilot/settings.json`. The smallest `--max-ai-credits` is 30. (ECP5-white-rabbit, 2026-12-24.)
- **Tell an order's reviewer how its files are written where one has misread them, and check a claim about a Gerber in the Gerber.** Of Kimi's two
  blockers on DroneSAR-C's release one was real and one was not: it counted the 1140 pad shapes in the legend file as ink, though each follows `%LPC*%`
  (clear polarity: KiCad's subtract-soldermask takes ink away there), and it cited a layer picture that draws the pads behind the legend. It also read
  `(size 0.8 0.6)` as text 0.6 mm high; KiCad writes the height first. Both reviewers spent a finding on hashes that did not match, because names had
  been replaced in their copy: the package now lists the hashes of the copies it holds. The brief names all three. (DroneSAR-C, 2026-12-24)
