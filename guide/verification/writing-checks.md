# Writing checks that can fail

## Checks that can fail

- **When a check leaves out "the part's own nets", ask those separately.** BenchPower's check for copper under the USB-C sockets' steel shells exempted the sockets' own nets, and said "ok" through seven reviews
  over 2.1 mm2 of each port's power, up to 20 V, under mask alone. The one kind of copper that always runs there is the socket's own. (BenchPower, 2026-12-26; BenchRF asked)
- **Exempt by size or by role, never by reference letter** (ECP5-white-rabbit, 2026-12-24). The check that every pad
  carrying amperes hangs on its pour skipped references that start with R or C, to leave out feedback dividers. The
  5 V converter's 3.2 A shunt is an R: its pad stood outside the pour (the pour's own part list had left resistors out
  for the same reason) and was joined by 4 mm of 0.3 mm router track, through three clean runs. The check now counts a
  resistor's pad over 0.9 mm as in the current's way. Two tables that exempt the same thing for the same reason pass
  the same fault together.
- **A check that picks its objects by a size prints how many it took: the ones that matter may lie just outside.** A tenting check took "plated holes under
  0.32 mm" for vias; the 36 heat holes under an amplifier are 0.33 mm. It then said that the maker's notes named a part "without open holes", and the wrong
  cure was to delete the name from the notes. When a check and a statement disagree, count the objects before you change either. (a private radio project, 2026-12-30)
  The same for a table that a script reads: one row of an impedance table, written over two lines, was no row to its checker, which then said "ok" of the other three. Compare how many it read with how many there are. (ECP5-white-rabbit, 2026-12-31)

- **Read the list of exceptions as a list of suspects, and fail on an entry that nothing needs.** Three faults of one board stood in a check's exemptions, each with a reason that had once been true: thermistors "at
  the power amplifier" that stood at the converter 40 mm away, a pull-up on the wrong supply, arrays drawn as single parts. And 9 of 27 entries of its distance check excused nothing; one of those numbers had since gone
  to another part. For a part whose place is its purpose, check the distance to what it serves. (CostasLink-FMC `tools/pin_distance.py`, 2026-12-29)
  A build step accepts known warnings only by name and number: exactly one for each footprint not yet drawn, so that a 24th warning fails the build.
  (a private radio project, 2026-12-30)
  **Bind an exception to the sentence that needs it, not to the paragraph.** A checker of pages lets a page name a file that does not exist if the
  words "not written" stand near. A table's row had named a file without its folder for a day, and passed because the same row said of something else
  that it was "not written". When that thing was written and the words went, the fault appeared where nobody had touched anything. (a private radio
  project, 2026-12-31)
- **Compare two descriptions of one thing in both directions.** Every hole of a board's outline file was on the board, and the board had one hole
  more: a box made from that file would have lacked the ninth screw. Plant one hole missing on either side. (a private radio project, 2026-12-30)
- **A check must not take its frame from where the generator took its own.** Strips under a cage's walls were laid from the middle of one row of the connector's contacts; the check used the same row, and called
  them clear. The connector's two rows stand 0.4 mm apart, so both were 0.2 mm off, and a via and three pours were still in the true strips. Measure from something the generator did not use (here the cage's own
  holes) and print the two side by side once. (ECP5-white-rabbit, 2026-12-26)
  KiCad's Gerber files count from the page's corner, and the drill files from a place that a switch decides. Set both zeros yourself, read both back,
  and compare one known hole with the plan first. A test for copper in a bare strip had passed because it looked beside the board, and a planted piece
  was "found" only because it was planted in the test's own coordinates. (KiCad 10.0.7; a private radio project, 2026-12-30)
  **Draw the point that you print.** A pair of coordinates was printed with its two numbers exchanged, and the check passed, because it made the same
  exchange and the place lay near the diagonal (85 and 82 mm). A line drawn to that point in the map showed it at once. (numpy arrays indexed x first;
  a private radio project, 2026-12-31)
- **A test does not take its limit from the constant that it checks, nor its input from the register that it tests.** One closed "all but the least
  allowed" channels, counted from the program's own constant, and passed with a wrong constant too; the number now stands written out, with its
  reason. A bench placed its bursts by the receiver's own window register, whose reset value had been copied from a simulation (100 to 500 us) and not
  from the page of the specification (50 to 450 us). Every test passed, and the fault was found while writing the sentence that explains the value:
  write down for each limit which page it comes from. A drawing whose parts are placed by numbers from a file agrees with that file for ever: place
  them by a few of the numbers, measure between the drawn things, and compare with the others. (a private radio project, 2026-12-30)
- **Measure the width and the gap of every controlled-impedance line on the finished board against the stack-up's own table; design rules only know a minimum.** A reviewer narrowed all 50 ohm lines of a 5.8 GHz board from
  0.32 to 0.20 mm (62 ohm) and the generator, KiCad's rule check and the release all passed. The generator now reads the tracks back from the board file, looks their width up in the field solver's
  table, and fails when a net has more than 1.6 mm off 50 ohm; short necks at the parts' pads are printed. Proved on the narrowed copy (3 faults) and on the real one (none).
  (RabbitEars `gen/board.py`, Kimi K3.1 Pro's second review, 2026-12-24)
  - **A number that a check assumes is a number that it does not check.** That check looked the width up in the table's rows for a 0.25 mm gap, written into its code. The pour stood at 0.20 mm,
    the check passed, and JLCPCB's engineers found it after the order was paid. It now reads the pour's own clearance, and the release measures the gap on the copper
    (`tools/impedance/check_impedance_table.py`). When a check is written, list what it takes for granted, and read each from the board. (RabbitEars, 2026-12-25)
- **A check that skips itself when its tool is missing has never run on that machine**
  (GPiBridge, 2026-11-15). `sigrok_check.py` said "skipped (no sigrok-cli)" and passed on the
  bench PC; installed, sigrok 0.6 named the VCD's channels `gpib.DIO1` where 0.5 said `DIO1`,
  and 0 of 12 recordings decoded. Install every tool a check wants on the bench PC before bench
  day, make "skipped" a loud line in the build's summary, and write files that do not depend on
  one version's naming (no `$scope` in a VCD meant for sigrok).
  **What a check needs from outside the repository it takes from a named environment variable, says in one line what that is, and ends as "NOT RUN"
  when it is not there.** The build may still pass; the gate lists every "NOT RUN", and everything that it lent to its export. (a private radio
  project, 2026-12-31)
  **A step that cannot run must not look like one that passed.** Give "cannot run here" an exit code of its own, list such steps at the end of the
  build and in a file, and let later steps read the committed results. Prove it in an export that lacks those files. (a private radio project,
  2026-12-31)
- **Where an input has two states, run both before the second one arrives.** A tool drew one board's parts itself while that board had no 3D model,
  and left them to the model otherwise; names elsewhere in the pictures asked for those parts. Every run had been without a model. On the day that one
  came the tool stopped with `StopIteration` and named nothing. Now a part that a name or a check asks for exists in both states, drawn or not; a
  missing one stops the tool with its name and the list of those that there are; and the self-test turns each input's state round and plans every
  picture again, which the old tool fails. (a private radio project, 2026-12-30)
  A sentence too: text that says what a thing is drawn from is computed from the state that it describes, and tested in both. The self-test takes each
  board's model away and compares the words. (a private radio project, 2026-12-31)
- **A check that passes because of what ran before it proves nothing** (GPiBridge `bare`): "a setting
  survives a reboot" passed only because the capture before it had started core 1. Put each check
  where it depends on nothing earlier in the step, or run it first.
  So did "it has joined", asked of a radio by a number that it still held from before: always true, and a wrong limit passed. A planted fault that
  nobody saw showed it. (a private radio project, 2026-12-30; simulated)
- **When a check skips a fault class because a later step mends it, prove that on the finished board** (same board,
  2026-12-16). (DroneChirp-TXR RC3)
  - The planned-board DRC check skipped co-located holes because the router's tidy merged duplicate vias.
  - Then a fix stopped tidy from touching planned copper, which stopped the merging too. 26 stacked via pairs, two
    drill hits each, reached the finished board unreported.
  - For every skipped class, keep a check on the finished board that the class is really gone, and revisit the skip
    whenever the mending step changes.
  - When one skip turns out false, audit every other skip in the same check that rests on the same premise. The
    same check also skipped same-net vias 0.001-0.10 mm apart on the same "tidy merges them" premise. Three
    near-co-located pairs then got through a later plan.
- **A check that passes over an item must name it and fail, or carry one written reason for it.** "What I could not check" is the list where the fault is. Two checks compared
  every footprint with JLCPCB's drawing of its part. One left out a part without a code and said nothing; the other printed "? cannot fetch footprint" and exited 0. The one part they
  both missed had its pads turned by 90 degrees. (ECP5-white-rabbit, 2026-12-26)
  - Start from everything on the board and take away what was compared; never start from what can be compared. What is left over must be empty: 827 placed = 820 + 2 + 4 + 1, each group with its witness.
  - In a review of a check, read every `continue`, `except` and "?" first, and ask what comes out of the program when it is taken.
  - An excuse is for one name, gives its reason, and fails when it matches nothing any more. (`tools/lands/check_lands.py` does all three.)
- **Every check rev A had asked whether things were connected and correctly sized; none asked what they did together.** (CostasLink rev A, 2026-10-29)
  - **What passed it:** DRC, ERC, the net and detour checks, the field-solved launches, the gerber parser and five reviews.
  - **The rule:** a check that simulates the circuit as laid out is the only one that sees a stub, a ground return or a shared rail.
- **A tool that walks copper takes its layers from the stack's own file, and a net it cannot walk is an error.**
  The latency tool named the six-layer board's inner layers. On eight, a track on In5 joined no via in its walk, the
  net came out as 0 mm and was left out of "the longest": 13 of 16 transmit legs. For two days the eight-layer
  board's turnaround was reported as 1.26 to 1.37 ns; it is 1.44. I told Jason eight layers had bought 0.18 ns; it
  was 0.09. (CostasLink-FMC, 2026-11-27)
  - After a change of stack, grep every tool for layer names.
  - A length of 0 on a net that has copper is a failure of the tool. Count such nets and exit non-zero.
  - Two gates printed the same line's length side by side, 81 mm and 92 mm, in one report. **When two tools measure
    one thing, compare them once.**
- **A new gate's limit set so that today's board passes is a gate that has measured nothing.** The gate for nets
  with no chip pin found a loop filter's capacitor 7 mm from its resistor; I set its limit at 8 mm with a reason, and
  an hour later that capacitor's node was the one net no rip-up could join. When a new check's first finding is
  inconvenient, fix the finding. (CostasLink-FMC, 2026-11-27)
  **A comparison needs its limit before its result.** "The three grids agree" had no number to be held against. Take the limit from what the design
  feels, there the shift that the parts' tolerance causes, and say on the page when it was set. (a private radio project, 2026-12-31; computed)
- **When a check is loosened for one kind of object, loosen it for that kind only.** A limit on how much of a pad must be open in the mask went from
  50 to 40 % for all 1,250 pads, because 13 heat lands needed it. Split, the limit for the others could go up to 90 %. (a private radio project,
  2026-12-31; found by a second reader)
  **A check that knows one way of making a thing must be taught the second.** Holes in heat lands were covered by strips of mask, and the check of the
  plotted files, which counted holes in open lands, called every cured land a fault. It asks for both now: no opening within 0.085 mm of a hole's
  wall, and at least 40 % of the land open. It also called a jack's two shield tabs an open net. The jack's metal case joins them, so that net is
  named in the check and in the maker's notes, or the bare board fails its electrical test. (a private radio project, 2026-12-31; checked on the
  plotted files)
  **When a check fails after an honest correction, separate the wish from the need.** With the largest current put in, "in regulation throughout"
  failed by 0.16 V, and "every part gets what its sheet asks" still held. Keep both in the result, and say which one is missed and by how much. An
  exception belongs to a named place, never to the general limit. (a private radio project, 2026-12-31; computed)
- **A release script that prints each gate's last lines hides every line before them.** The rail-resistance tool
  printed "UNREACHED" for 27 supply pins, four whole rails among them, and only the last rail's line fell in the
  eight lines the release run showed. A gate reports its own verdict on its last line and exits non-zero; the
  release run shows that, not a tail. (CostasLink-FMC, 2026-11-27)
  A gate of a quarter of an hour kept the last six lines of a failed check, and none of them named the test. The failure did not come back in five
  repeats, so its output was gone for good. **Write a failed check's whole output to a file, and print its lines that begin with FAIL before the last
  ones.** (a private radio project, 2026-12-31)
- **A tool that walks copper needs every way two things can be joined, and a count of what it could not reach.**
  Found missing, one after another, in two tools that had "worked" for weeks: a via standing in a pad with no track
  between them; a pin drawn as two pads (a regulator's output and its tab: the source was on one and the copper on
  the other); a track running through a pad without ending in it; two track ends a few hundredths apart inside each
  other's round caps; and **KiCad's custom-shaped pads, whose `(size)` is the anchor's and not the copper's** (a
  QFN's chamfered corner pins: 0.19 mm in the file for a 0.25 x 0.83 mm pad; take the primitives' polygon). (CostasLink-FMC, 2026-11-27)
  A **router** has the same fault: one that keeps clear of a custom pad's `(size)` runs a track over its corner (BenchRF, 2026-12-23).
- **When a tool fails to reach something DRC says is joined, make it say where the island ends** (its nodes' box and
  the nearest reached copper). Each of the five gaps above took one run to see that way and none by reading code. (CostasLink-FMC, 2026-11-27)
- **Every gate's exit status is part of the gate.** The DRC wrapper printed its counts and returned 0 whatever it
  found; the release's gates passed a board with a DRC error on it. A wrapper that summarises a tool must fail
  when the tool found a failure, and the summary of the gates must be read from exit statuses, not from the eye.
  See also "A release script that prints each gate's last lines hides every line before them", which asks the same
  of each gate's last line. (CostasLink-FMC, 2026-11-27)
  A file that holds only functions says so when it is started: run by mistake as a check, one did nothing and returned 0. (a private radio project,
  2026-12-30)
- **Turn each of the last board's bench findings into a gate on the routed copper, not a line in the notes**
  (CostasLink-FMC rev B, 2026-12-02). Rev A's list of changes said a reference clock 0.14 mm from a drive-ladder net
  put sidebands on the carrier. Rev B's notes counted that row as applied. The routed board still ran its reference
  2.6 mm alongside a transmit baseband net, 0.25 mm away on an inner layer, because nothing measured it. Rev A's
  "the 5 V current through one 0.25 mm via" was likewise covered only by a resistance gate, and the board fed its
  12 V (852 mA) through 2.6 mm of 0.15 mm track. What caught both, once written:
  - a check of named net classes' spacing on the routed board (`tools/ref_clear.py`). A layer cost that keeps the
    references off the baseband's inner layers did not meet it: the next route ran them 0.34 mm from the
    baseband's short pieces on the outer layers instead. What met it was a halo: while the router searches for a
    reference net, the baseband's tracks and vias stand 0.5 mm wider, for that net alone (`gen/routing.py _halo`);
  - each part's current from the circuit model carried along its own copper and judged per track and via
    (`tools/rail_drop.py`, IPC-2221), with a post-route step that widens what is over where room allows.

  Go through the previous revision's list row by row, and for each row name the file and line where it is met
  (CostasLink-FMC `docs/REVA_ROWS.md`). A plan that says "each row is applied" and cites 13 of 92 has not been
  checked.
- **A check that compares numbers must fail on NaN, and on a part outside its model.** CostasLink-FMC's
  `sim/thermal.py` kept the board's old 120 mm length after the board grew to 168 mm. Nine of its sixteen parts
  (the PA, the driver, both LNAs, the modulator, three regulators, both bucks) fell off the grid: their slices
  were empty, their temperatures NaN, and `NaN > limit` is false, so the gate passed them for days. Corrected, the
  PA's lead was 93 C at 2 m/s against its 85 C rating. Take every size from the board file, never a constant;
  reject non-finite results and any part outside the model; list what was modeled and what was not. (CostasLink-FMC design review round 1, 2026-12-16)
  Python's `min()` over a list that holds a NaN depends on the order of the list: a curve got a curl at its end that looked like physics. (a private radio
  project, 2026-12-30; seen in the figure)
- **A search that returns the first point of its own window has found nothing: let it stop there, before any results are compared.** A script compared
  the edge of a filter on three solver grids and reported "0.0 % apart". It had searched only above 1600 MHz, each curve had passed the mark below
  that, near 1500, and so it returned its first point three times. A caption then gave the edge as 1625 MHz. Test that the point before the
  crossing lies on the other side of the mark, and distrust an agreement that is too good. No script found it; a reader did, who held the number
  against the curve with the caption covered. (a private radio project, 2026-12-31; found in a reader test)
  The library had hidden it: `numpy.interp` gives the first value for whatever lies before its range. The three edges are 1508, 1495 and 1510 MHz. One
  number, the same to the last digit from three different computations, was the sign. Start the search from the side where the answer cannot be yet,
  and plant a wrong window as a fault. (a private radio project, 2026-12-31; computed)
- **A count the notes promise must be counted again on the routed board, by the release gate.** The notes said
  the PA's paddle got nine vias on 12-08. A later route ran a 0.5 mm supply track on In4 through the paddle, and
  the via tool, which only adds vias where every layer is clear, kept two. Nothing failed. Check the routed board
  for each thermal and RF via count the design relies on, and reserve a hot part's via field before routing (as
  the layer markers' spot, above). (CostasLink-FMC design review round 1, 2026-12-16)
- **A current path the model does not carry is a path no gate checks.** The DC jack's reverse-polarity diode (an
  SS34, up to 2.5 A for the card and two mast feeds) sat on bare pads with 0.2 mm tracks, though the generator's
  heavy-net table asked 1.2 and 1.0 mm. The router had not used those widths, and the current gate saw nothing,
  because the model feeds the bus from the FMC's eFuse alone and gives the jack's path a fraction of a mA. Found by
  an agent checking a reviewer's note on two 0.4 mm necks. For every second source (a jack, a battery, a bias
  tee), give the model its worst-case current, and make the gate compare each heavy net's laid width against its
  table entry, not only the model's current. (CostasLink-FMC design review round 1, 2026-12-16)
- **A check that measures nothing must fail, not pass.** launch_check's gerber mode passed for days while measuring
  nothing: it globbed *.gbr where KiCad wrote Protel extensions, and a missing board height put its samples 55 mm off
  the board. Every check should print what it measured (files read, points sampled) and fail on zero. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  A before/after comparison too: on DroneChirp RC3 a repair step's skew check read zero pairs in a test tree, took that as "no change", and did the wrong repair.
  A check that is called without its files is the same fault. A gate ran a freshness check without naming any: "0 result files are of today's files and
  pass", exit 0, for hours. No argument now means the two files that it exists for. Its author found it when asked which files the gate needs. (a private
  radio project, 2026-12-30)
- **Net names come in two forms,** plain (`CLK_Q2P`) and hierarchical (`/clock/CLK_Q2P`). Twice in one night, a
  comparison between the two silently matched nothing: a crosstalk check returned an empty result, and an EM model
  left its main line unconnected. Normalise net names in one helper, and make every lookup fail loudly on zero
  matches. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **"Every jack can reach every jack" does not check a switch matrix: compare every throw with the firmware's table.** Two trunk lines swapped at one
  switch left all 32 routes possible, each through the other's throw, and the path walk passed it. Walking the board file and holding each of
  the 208 throws and 104 control lines against the table the firmware is built with caught it. Plant such a swap in a copy of the board before
  believing the check. (BenchRF, `tools/path_walk.py`, 2026-12-23)
- **A step that only prints its numbers is not a check.** The build printed four placements' clock rates, three of them under the
  clock needed, and ended with "every check passed". Give each step a condition and an exit code; print the numbers as
  well. (a private radar receiver board, 2026-12-23)
- **An input that floats only in some states passes every netlist check.** 24 expander inputs hung on USB-C CC lines that have a pull-up only while the port offers
  something. An emulated board that asks at every moment who drives each input found them; 100 k to ground on each (BenchPower, 2026-12-23).
- **Processes that share a cache file must write it whole or not at all:** to a name of their own, then `os.replace`. Twice in one day a reader met half a file
  and a test failed that had nothing wrong with it (BenchPower, 2026-12-23).
- **Before two variants of one test run side by side, give each its own build files, and check that the two builds differ.** DroneSAR's driver test runs twice, the second time with the
  models reading their data sheets the other way. Both compiled to one `cosim.vvp`; run after each other that was right, and from the evening the test script began to run them
  together either could have simulated the other's build and still said "all ok". Found by reading, before it had been run so. Now each has its own name, and the two files and the two printouts were compared.
  (DroneSAR, 2026-12-26)
- **A check that needs the board in another form exports it itself, every time.** RabbitEars' test of live copper against its metal shell read a JSON of the copper that a field solve had made from a frozen copy of
  the board, with 26 more vias and another gate than the board that was ordered. It said "0 faults" of the wrong board. Nothing was wrong on the right one, but nobody had looked. Now one small function exports the present
  board and returns it (2 s), and a check that is pointed at another copy prints which. (RabbitEars `tools/copper_now.py`, 2026-12-26)
- **A release is stale when its scripts have changed, not only when its board has.** The folder kept the board file's sha256 and nothing else, so the check said that the release was of this
  board for a day and a half, while its notes and its Gerber zip lacked the request for tabbed assembly rails that the script had been given seven hours after they were made. Keep two sums: the board's, and one over every
  script and table that turns it into the order's files. A changed comment then asks for a needless new release, which costs a minute. (DroneSAR's `tools/release_age.py`, proved with a changed script and a changed board, 2026-12-26)
- **A step that installs a checked copy refuses when the sources have changed since the copy was made.** CostasLink-FMC's gates run on a copy of the project, and `--install` brings the copy's
  board back. Called right after an edit, it installed the copy from before the edit, over the new board, and reported "1 gate not met, known": the old board's result. It was noticed only by the
  log's time. Now the copy carries one hash over the sources, and the install compares it. (`tools/trial_checks.py`, 2026-12-26)
- **`hasattr(x, "Name") else False` round a tool's API turns a check off without a word when the name changes.** KiCad 10's Python has `PCB_SHAPE.IsSolidFill`, not `IsFilled`; a guard of this
  kind made a label placer blind to 216 filled marks, and nobody can say since when. Let the missing name raise. (CostasLink-FMC, KiCad 10, 2026-12-26)
- **A table of names inside a check is itself checked: a key that matches nothing fails.** A release script held the highest
  voltage of each supply as a dictionary keyed by net name, with 5.25 V for anything not listed, and its 9 V rail was written
  "V9" where the net is "9V0". From the day it was written the 9 V rail's capacitors were tested against 5.25 V, and a 10 uF
  16 V part on 9 V, under the script's own rule of 1.9 times, passed. It was found only when a new rail was added beside it. Every key of such
  a table must be the name of something that exists, and every rail must have a row: the default belongs to no rail.
  (DroneSAR-C, `head/mfg/make_release.py`, 2026-12-24)
- **A solder-mask check measures two distances, and the second one against every piece of copper, pours included.** On a released board
  the narrowest strip of mask between two openings was 0.12 mm, which is good, and a check of that alone would have passed. The distance from each opening to the nearest
  copper of another net was 0.025 mm at 296 ball openings of a 0.8 mm pitch grid, to the ground pour, where the fabricator asks 0.09 mm: the footprint opened the mask 0.075 mm round
  each land and the pour had filled in between the balls. KiCad's DRC says nothing about it while the project's `solder_mask_to_copper_clearance` is 0, which is its default. Set it to the
  fabricator's 0.09 mm: on ECP5-white-rabbit, with the same footprint, DRC then named 47 of 175 places, so it is a first line and not the measurement. **KiCad 10 behaved as if it measured from the pad and not from its opening:** on a board whose openings are 0.03 mm larger than the pads, a via 0.081 mm
  from an opening in the plots was not named at 0.09 or 0.10, only at 0.115 (RabbitEars, 2026-12-29). Measure on the plotted layers, since that is where the pour is, and let the release refuse on it.
  An opening equal to the land leaves 0.10 mm and changes no copper. The margin alone does not tell: a 256-ball part with the same margin, 0.32 mm lands and no pour
  on that face measured 0.115 mm, and the fabricator's X-ray pictures of its first revision show no bridge (ECP5-2ADC-2DAC); the same
  footprint with tracks laid closer to its lands measured 0.062 mm, 137 places under the limit, in a release that had passed DRC (DroneSAR-D, 2026-12-26).
  A via in the pad of a fine-pitch part is a second way there: its 0.4 mm pad reached past the pin's own land, 0.081 mm from the next pin's opening, found only after the order (RabbitEars, 2026-12-26). The rule itself is in
  [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#jlcpcb-capabilities-and-limits).
  (DroneChirp-ECP5, `tools/mask_dams.py`, proved with four planted faults, 2026-12-26; found before any order)

- **Start a simulated board as a person does: cold, and at once. Make its readings as late and as few as the chip's.** A walking magnet's test let the
  board rest for 60 s before each walk, and so never showed that a child would wait 70 s for the coils' pulse limit after plugging in, and 92 s
  between walks. The same board handed the firmware one perfect current reading per tick. With readings a tick old, or a few samples long, the
  firmware called good coils shorted and never used them again. The compiled program on an emulated chip showed both; the host's tests now check the wait itself, and mix each
  reading with the one before. (HappyBFieldDay, 2026-12-24; simulated and emulated, not measured)
  Start the whole core as well, and let it wait: every bench had loaded the time first, so none saw that a sequencer followed slots, numbered from
  zero, before any time had been loaded. The bench that lets the core wait for the frame line showed it at once. (Verilator 5.053; a private radio
  project, 2026-12-30; simulated)
  **Let its supplies rise, and let a neighbour's line come late, or never.** A simulated board that showed good readings from the first moment hid
  whether a program waits. Now its supplies rise, and every scenario asks at its end whether a permission ever came before the neighbour's line said
  "ready". "Late" and "never" are two tests: a bench had held that line low for up to 0.9 ms at random moments, and nobody had asked what 130 ms after
  power-on do, or a line that never rises. Both came out right, but until then that was read and not tested. (a private radio project, 2026-12-31;
  simulated)

- **Judge each land of a pad number by itself.** A socket's four shell legs, an edge jack's legs on two faces and an exposed pad cut into windows are one number each. A mask test that took the
  sum of the lands' openings passed a leg that was covered, because its brothers were open. Take the worst land, ask both faces, and plant one covered leg of several. (BenchRF, 2026-12-26; true of BenchPower's
  copy too)
- **Ask of every gate what it skipped, before what it found.** One evening on one pair of boards: a check that "nothing but ground lies near a screw hole" had asked tracks, vias and outer pours, and the 3.3 V plane inside stood 0.21 mm
  from the wall of all four; "0.20 mm from every via" was measured on the inner layers, and outside 13 stood at 0.175; a heat model failed its own limit and nobody knew, because no build ran it. Write into the check's last line how
  many things of each kind it asked, and let the build run every script that can fail. (DroneSAR, 2026-12-26)
  Where a zero is quoted, say what was accepted to reach it. A summary said "0 faults"; the report held 54 entries of severity "error", all of one
  kind that the build accepts by name and place. Read the tool's own report before repeating a count from a summary, and carry the accepted kind and
  number along with the zero. (a private radio project, 2026-12-30)
- **The distance to an empty shape is NaN, and NaN compares false both ways.** `distance(hole, copper - pads) >= 0.2` failed a good board as soon as a tile of the pour lay wholly inside a pad; written the other way round it would have passed
  a bad one. Say what an empty rest means before asking its distance. (DroneSAR-D, `tools/plotted.py`, 2026-12-26)
- **Judge the file that is sent with a reader that shares nothing with its writer.** The head's placement file was checked by the functions that had written it. The second board's judge, which lays the assembler's drawings on the plotted pads,
  found nothing wrong in it and saw all 948 planted turns and shifts, cathodes included: a sister board's tool is a second opinion that already exists. (DroneSAR, 2026-12-26)
  Prove that reader with planted faults, and look into its first red result too. One for gerbers honoured "clear" polarity for filled regions and not
  for flashes, so mask openings cut out of the silkscreen were read as ink: 4 false findings. It now finds twelve planted faults (a cut line, a
  bridge, a 0.2 mm neck, a missing via) and nothing on the board itself. (KiCad 10.0.7, `--subtract-soldermask`; a private radio project, 2026-12-30)
  A reader that goes by a pattern has to skip the header: `%FSLAX46Y46*%` looks like a point at 46, 46. (a private radio project, 2026-12-30)
- **Walk the gates again when the design is thought finished, and on the plotted files.** Eight reviews had come and been answered, and the last ones said to order BenchRF. The walk through `gates.md` found
  no fiducial (one review had named it and was answered with the fab's rails), loose pour under the title block, 5 V bare under the USB shell, 3.3 V 0.2 mm from the wall of all seven screw holes, and shell legs that nobody was asked to solder; a sister
  board's session found the lights' moisture level. None was a fault of the circuit, and none is what a reader of schematics looks for. (BenchRF, 2026-12-26)
- **A check that finds its parts by a list of names must stop at a name it does not know.** The ink under upright SMA jacks went by two footprint names; the next revision gave two jacks a
  slimmer footprint, and they were passed over with "ok" while four lines ran bare under their bases. Match by the start of the name or by the part, and fail on any part of that kind that is
  neither on the list nor on a list of exceptions with a reason. (CostasLink-FMC rev C `tools/shell_ink.py`, 2026-12-26, found in review)
- **A rule that one board's check learned belongs in the model that its sister boards share, and it stops at a part it does not know.** The RF head's check held each linear regulator's output
  capacitance to its sheet. The digitizer of the same set, made later from the same model, had not inherited the rule, and one regulator had 10.8 uF where 10 are allowed. The table of limits now stands in the shared
  model, for every regulator of both boards; one without an entry is an error, "no range given" with its reason is an entry. **Take a hand-kept figure from the model too:** the table of loads for the neck
  check lacked a quarter of the power amplifier's current; it now fails when it asks for less than the circuit's own sum. (DroneSAR, 2026-12-26)
- **One command runs every gate, and fails on a check that nobody runs.** Two boards had 37 checks in as many commands; one had been failing unseen, and one had never been asked of the board it was written for.
  The runner holds a table: board, gate number, question, command. It lists the check scripts in the folder, and a script that is neither in the table nor excused by name is a fault. Side by side they
  take 30 s, so they are run after every change. DroneSAR `tools/gates.py`. (DroneSAR, 2026-12-26)

- **A reader and its test made by one hand share that hand's misunderstanding: take the pattern from the source once, and count losses against what was asked for.** A recording's reader took "transmitting" to be set in every packet of a
  sweep; the simulated recordings, written by the same author, had it so, and the hardware clears it in the last one: every real sweep would have been thrown away. The pattern now comes from the gateware's own simulation and both use it. The
  same evening a program judged a satellite receiver's record by the spacing it saw, so a record with every second message lost was "0 missing"; it now asks for the rate that was set. (DroneSAR, 2026-12-29)
- **Profile a slow gate before splitting it, and hold the fast one to the old one's text.** One board's check of the plotted copper took 6 minutes,
  and its planted-fault twin 8. 90 % of it was one line: every hole asked shapely's `STRtree` for the copper it touches, and each answer walked a
  plane's outline of thousands of corners again. Asked the other way, `STRtree(holes).query(copper)`, each plane is prepared once for
  all its holes: 35 s each, the same output to the letter, planted faults included. Splitting it over two processes, tried first, had
  only halved it. Gates that only read the finished board can also run side by side, if the runner hashes the board before and after.
  (CostasLink-FMC, 2026-12-28; shapely 2)
- **A result file names what it was made from, and a build refuses one that is not of today's inputs.** Hashes of the layout and the scripts stand in
  its first line, PASS or FAIL in its last. A build that stops at a failed step leaves the later steps' old result files standing, and they look
  current. (See also [a report kept in git](gates.md#gates-added-on-dronechirp).) (a private radio project, 2026-12-30)
  So delete the report before the run that writes it. And a planted run must not write the result file of the good design: one page's table had been
  written from the last planted circuit. (a private radio project, 2026-12-30)
  **"NOT RUN" is honest, and not enough.** In a copy without the makers' files a reviewer changed the stem of a copper slug from 3.6 x 5.4 to 2 x 3
  mm. The two steps that compute the heat were left out and said so; four others passed, and the page still promised the old temperature. So the
  digest of the inputs is compared for a step that cannot run, too. Do not list the inputs by hand: a hook in `sitecustomize.py` (Python's audit hook)
  notes every file that a step opens. Try it: change one dimension grossly in a copy that lacks the tools, and see whether anything stops. (a private
  radio project, 2026-12-31; tried by a third reader)
- **A sentence about a check is copied from its output at that moment, and each sentence "the bench does X" is looked up in the bench.** Not from
  memory of an earlier run, and not in expectation of the next. One hand-off said that a bench resets the core and finds the old table gone; every
  bench loaded the table once, after power-up, and a core that kept its table through a reset would have passed them all. Reading the bench for this
  one sentence showed it, and the test and a planted fault were added. (a private radio project, 2026-12-30)
  The line that a check prints about itself is made from what ran, not typed. One ended with "37 scenarios of five runs each" for two commits while
  the runner's default was one; the line above it, printed by the runner, said it rightly. The program that did the work hands its counts on. (a
  private radio project, 2026-12-30)
- **A check prints the limits that it used and the worst value that it measured, beside "nothing found".** When a reviewer asked for it, two limits
  that had been made wide turned out to be needed at five places only, and went back to their old value everywhere else. (a private radio project,
  2026-12-30)
  "The least value found" must be a value that was found. A search that looked no farther than its limit printed its starting value, 9.000 mm, as the
  least gap. Search a little beyond the limit, and look at the number, not only at the "ok". (a private radio project, 2026-12-30)
  **A minimum that is taken after a correction shows the correction, not the reserve.** In a sweep of a radio chip's delay a counter "least time left"
  read 15 us in every run from 350 us on, also where messages were lost: late receivers were given a new start 15 us ahead, and the counter looked at
  that. A second reader saw one figure in three rows and asked. Take the figure before anything reacts to it, and let it become negative. (a private
  radio project, 2026-12-31; simulated)
- **A check that looks for a sentence falls silent when the sentence is rewritten.** As soon as the numbers exist (there, the places of a connector's
  pins), check the numbers, and let the check say "so it is" when it finds them right. (a private radio project, 2026-12-30)
  Look for what survives rewriting: an order list and a design file that both hold a cable's length are compared by its part number. (a private radio
  project, 2026-12-30)
  **It can also stop a build because another author's page got better.** Two findings of one check were none. Compare the figure beside its word, and
  leave the sentence to its author. (a private radio project, 2026-12-31)
## Gate inputs and frames

- **Pad checks.** Check pad positions against KiCad's own pcbnew
  (`check_pads_kicad.py`), because rotation conventions have bitten every board.
- **A generated symbol can be incomplete, and every existing check passes** (CostasLink, 2026-10-09,
  Response 8: the pin audit found nine of the PE43711's grounds, the HMC536's paddle and the SMA's
  centre pin without a net; ERC, the netlist walk and the sign-off renders all said fine).  The gate
  that catches it: for every component, every pad of its library footprint must carry a net or a
  no-connect flag (tools/net_check.py).  A vendored connector footprint numbered unlike its symbol
  (JLCPCB's SMA: legs 1-4, centre 5; KiCad's Conn_Coaxial: 1 centre, 2 shield) is the same fault:
  renumber the footprint's pads to the symbol's pins in the generator.
- **A position a gate prints is in its own frame, so convert it before looking at the board.** (DroneChirp-TXR,
  2026-12-10.)
  - The pod's launch_check prints the design frame, with the outline's corner at (25, 25). The file is in page mm,
    with the corner at (30, 15). checks.py prints board mm, with the corner at (0, 0).
  - A failure "at (69.86, 60.46)" was taken as board mm. That pointed at a +3V3_RF via diamond, and two fixes
    followed: a rule that grown vias must not touch, and a guard on grown vias.
  - The real spot was board (44.86, 35.46), where grow_vias had added a +5V second via 0.31 mm from G1_N1's In2
    line. Its antipad cut the line's In3 reference.
  - **Convert with tools/board_frame.py, then list what is near the point on the file itself, before blaming
    anything.** A tool's guard must test where each via lands (a new via's spot, a nudge's spot), not only the via
    the item names.
- **A gate's schematic parity is against the sheets beside the board at that minute.** While another agent regenerates
  the schematic, the same board went from 0 to 217 parity items in three minutes. Gate a frozen board against the
  committed sheets (tools/podfix/parity.sh BOARD TAG SHEETDIR). (DroneChirp-TXR)
- **A gate must read the board's own netlist** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - The thermal and heater gates read the main tree's netlist for every revision-10 run. It was two revisions old:
    824 parts against 994, with other heater transistors and shunts.
  - Pass the board's netlist explicitly and record its md5 in the gate output.
  - The committed netlist file must be the sheets' own. Part numbers were edited into the sheets and the board 90
    minutes after the last export; for five days the pin audit passed on the old part and had no table at all for the
    ordered one, and KiCad's parity said nothing, because it reads the sheets. `tools/netlist_fresh.py` exports again
    into a scratch folder and compares part by part (4 s); it is a release gate, proved with a changed part number.
    (DroneChirp-TXR, found in a redraw, 2026-12-29)
