# Tidy passes and checks on routed copper

## Tidy passes after routing

- **A radius-0 cell query on a line laid at pad coordinates finds no cell at all** (CostasLink,
  2026-10-09).  The track-widening pass asked the grid for the cells under a track's centre line
  with reach 0; a fan-out stub drawn from a pad centre like x = 26.79 lies between the 0.1 mm grid
  nodes, so the query returned nothing, nothing blocked it, and the stub at a 0.5 mm-pitch QFN pin
  was widened to 0.8 mm into its neighbours (14 shorts).  Sample with half a pitch of reach; and
  never widen a planned line or anything within a millimetre of a fine-pitch pin.
- **Join a track that ends inside its own via, off the via's centre, to the centre**
  (CostasLink Response 15). Planned fan-out vias sit at exact, off-grid places; a grid
  router ends its tracks on its grid inside them, up to 0.2 mm off. KiCad does not count
  such an end on an inner layer as connected. The cleanup pass then saw a dangling via,
  removed it and cut ERR in two. Add a segment no wider than 0.15 mm from the end to the
  centre: it lies inside the via's pad. Moving the end instead dragged 346 tracks at an
  angle into their neighbours (18 clearance errors, 7 crossings) and collapsed short
  tracks to nothing. A 0.5 mm rail-width segment stood out of the via's pad: 2 more.
- **A pass that deletes copper counts each net's pieces before and after, and puts back what parted a net**
  (ECP5-white-rabbit, 2026-12-24). The rule above, met again in a tool written in an hour: its stub pruner called a via
  loose because the track into it ended 0.1 mm off the centre, and ate the net back to both pads; over the whole board
  it would have parted 18 nets. It now prunes only nets it sees as one piece, counts again after, and restores on any
  rise. KiCad also calls a segment loose whose two ends both touch the same neighbour, such as a 0.05 mm piece where a
  branch leaves a line: draw the branch as one segment.
- **Ask KiCad which pads nothing reaches, and join them** (CostasLink Response 15). A grid router
  can count a line that runs past a pad as joined to it; KiCad wants the copper on the pad.
  TX_EN's line passed R227's pad 0.05 mm clear of its rounded corner, both of the line's ends
  were anchored elsewhere, so the dangling-end pass never saw it, and DRC said "unconnected".
  After the fill: for every SMD pad whose `GetConnectivity().GetConnectedItems(pad)` holds
  nothing but pads, add a segment from its centre to the nearest same-net track on its layer
  within reach. Decide by KiCad's connectivity, not by geometry of your own: a test of track
  ends inside the pad flagged eight pads that a track crossing them already joined.
- **A near-miss join is bounded by its own length, not by its target's box, and is tested for clearance**
  (DroneChirp-TXR RC3, 2026-12-08). The cleanup pass took a dangling end "within 0.45 mm of a pad" by the pad's
  bounding box, then drew the join to the pad's centre: the pad was a shield can's 15.6 x 10.6 mm frame, and the join
  ran 6.6 mm across a GTP pair and shorted it, in a board that then passed every routing count. Join to where the
  line meets the pad's copper, refuse a join longer than the reach (assert it), and test every added segment against
  other nets' tracks, vias and pads before keeping it. Gate the finished board on KiCad's DRC shorts, crossings and
  clearance, not only on unrouted counts.
- **A rail routed wider than its fan-out stub leaves a sliver the tidy re-makes** (CostasLink Prompt 35: rails
  routed at 0.3 mm into 0.15 mm stubs; a 0.2 mm overhang at the DSA's VDD pin was called dangling by the DRC,
  removed by the refill, and laid again by the next tidy, in every pass of six builds).  Route a rail at the
  stub's width and let the widening pass (which keeps narrow near fine pins) do the rest, or end the stub where
  the wide track starts.  And measure the result by net: the widening finds room on a third of the length.
- **Settings and deletions are fixed on the routed board, not by routing again**: a pad's inner rings, via tenting,
  a stitching via in a fiducial's ring (`tools/post_fixups.py`, run by the release's checks). The generator gets the same
  fix for the next run. (CostasLink-FMC, 2026-11-26)
- **Solve each supply's copper as a net of resistors: one slow track can cut a pour nearly in two, and every rule check passes.** The router had taken one control line across
  the neck of a 0.8 A supply area on an inner layer. The net was whole, DRC was clean, and the far loads lost 30 mV where 13 were possible. Squares of 0.1 mm, a sheet resistance
  each, the vias as resistors, the loads as currents: a few seconds a net with scipy. It also names every load that is not reached at all. Then keep the router out of the
  necks. (DroneSAR-C, `sim/supply_drop.py`, 2026-12-24)
  Run it again after every routing stage: on the second board the router laid a 2 mm timing line across a 1.5 A pour and raised its drop from 22 to 119 mV, with DRC clean.
  The line now goes under the pour by two vias. (DroneSAR-D, `sim/digitizer_supply_drop.py`, 2026-12-25)
  **What the drop does not show: a short neck, and a via that carries it all.** 1 A through 0.13 mm of inner copper lost 11 mV of the 20 allowed; 1.5 A through one 0.25 mm via lost 3 mV. Let the same
  solution print the amperes of the fullest via (limit 1 A), and follow each current's widest strip beside it (gate 35). Set KiCad's `min_connection` too: at 0 it is off. (same board)
  **Let it print the densest copper as well** (limit 2 A/mm on 15 um): it judges several gaps side by side, which no single width does. The faulty board read 5.3 A/mm, the mended one 1.95. (same board)
  **Ask how much copper carries all the loads at once, not only the way to each.** The FPGA's core supply, 1.5 A, went through one gap of 0.48 mm on an inner layer: the drop passed (14 mV of 20), and the
  widest strip to each ball passed too, since each ball's own share is small. A maximum flow from the source to all the loads together, each cell of the copper worth its width, gives the narrowest cut
  that they share, and names the place. Two vias of two balls stood in the middle of the gap; without them it is 1.04 mm. Leave nothing out round the loads: a solve that starts outside the ball
  field cannot see a neck beside it. (`tools/neck_check.py --prove`, with planted faults; ECP5-white-rabbit, 2026-12-26, found in review)
  **Let the check compare its table of currents with the design's own model.** One board's table held the last revision's 1.3 A for a converter that can draw 2.25 A, and a switch node of 0.35 mm had
  passed (CostasLink-FMC rev C, 2026-12-26). The next board looked at had half of its 5 V current in the table, 1.6 A of 3.05, and three smaller rails short; its copper happened to be wide enough. The
  check now fails when a net is asked for less than the model's rail draws. (ECP5-white-rabbit, 2026-12-26)
- **Run DRC on the project file that you hand over, with `--schematic-parity`, and once with no finding ignored.** A generated board was checked beside a made-up project file that
  held its rules; the file in the repository was 274 bytes long, so whoever opened it in KiCad got KiCad's own limits. Parity found 14 stale FPGA balls after an exchange
  and 15 parts whose footprint differed from the sheet's. Of nine kinds of finding that the check left out, two were real (a courtyard overlap, a clipped label): excuse the
  one pair by name with its reason, not the kind. (DroneSAR-D, 2026-12-25)
- **A planned track must begin and end on a pad, or the clean-up takes it for a loose end.** Two tracks planned round the edge of a board began in open copper where the router was meant to
  meet them. The router met them off their ends, the pruner saw loose ends and took both out. Give each a via in a pad at both ends. (DroneSAR-C, 2026-12-24)
- **Lay pad joins at the widest width that clears, not at the line's width.** A join laid after the neck pass, at its
  line's full 0.6 mm, sat 0.06 mm from the next pin; 0.40 mm cleared it. (DroneChirp, 2026-11-26)
- **A clean-up that removes "dangling" stubs must check that nothing comes apart** (DroneChirp-TXR RC3, 2026-12-09).
  A repair re-laid two rails at 0.8 mm over their own vias and a decoupling pad. Some of the new stubs were no longer
  than they were wide: one end touched nothing, and the stub's body overlapping the pad or via was the only link.
  KiCad's dangling test (TestTrackEndpointDangling) looks only at a track's ends, and the clean-up's rule ("a dangling
  stub no longer than it is wide lies inside its neighbours' copper: remove it, nothing comes apart") took them away.
  Both rails ended broken in every seed of a campaign, while the router's count, taken before the clean-up, called
  them whole.
  - After every removal batch, count each net's pieces that hold a pad, by KiCad's connectivity. Put back whatever
    raised a count.
  - Take the final "nets in pieces" from KiCad's DRC on the finished board, not from the router.
  - KiCad 10 joins overlapping copper of one net, not only touching ends (a track ending 0.3 mm from a via's centre,
    two tracks crossing mid-span). Check such claims on a two-item test board before building a fix on them.
  - **A via at the rim of a plane is a joint for the router and none for a script that asks for a margin.** The 3.3 V of three parts hung on a via
    0.25 mm inside the plane's edge; a cleaning step held it for a stray via and took the whole branch away. Take "0 unconnected" from KiCad after
    every cleaning step. (KiCad 10.0.7; a private radio project, 2026-12-31)
- **Measure the copper across a joint with everything in it, not from the tracks alone.** Two track ends that only touch (round ends of 0.15 mm, 0.141 mm
  apart: a neck of 0.05 mm) are joined for KiCad, and DRC has no rule for the neck. But all 16 such pairs that a router left on one board lay on a
  pad or a via, which joined them at full width; judged from the tracks alone they were reported as faults, bridged, and written up here before anybody
  measured. The direct test: take 0.04 mm off every edge of each net's united copper and see whether it comes apart (BenchRF `tools/etch_check.py`,
  half a minute, without KiCad). **And run a new check on the board that is said to have the fault:** that it found nothing there was the first
  sign. (BenchPower and BenchRF, 2026-12-23)
- **Finish every routed board with KiCad's own connectivity, not the router's grid.** A grid router
  calls two pieces joined when their cells meet, but their copper can stop 0.05-0.2 mm apart, or a
  stub can end just outside a pad's corner: DRC then reports dangling tracks and unconnected items
  the router never saw. After the zones are filled, ask `GetConnectivity().TestTrackEndpointDangling`
  for each track. Join each dangling end to same-net copper within 0.45 mm with a short segment;
  remove what is left if it is a short dead stub, and remove dangling vias. Refill the zones.
  Join before removing anything, and recompute after every round that joined: removing a dangling
  via first stranded the tracks that nearly reached it, and later rounds removed those too, which
  broke two nets in CostasLink's first run. `gen/tidy.py` is the pass.
  A router of our own said "0 open ends" for ten runs, and KiCad then counted 44: after each piece that it joined it had added all vias of the net to
  the piece in hand, those of other pieces too, and from then on two separate pieces looked like one. Join the nets again from the answer alone, by a
  separate walk (30 lines, a second), after every run; and routing is done only when `kicad-cli pcb drc --refill-zones` says 0 unconnected on the
  finished board. (KiCad 10.0.7; a private radio project, 2026-12-30)
- **Merging duplicates by a key of their position removes BOTH of two items at one point** (DroneChirp-TXR,
  2026-12-02).  A tidy pass merged a net's vias closer than the hole-to-hole rule by putting the dropped one's
  (net, x, y) in a set and deleting every via whose key was in it.  Two vias at exactly the same point (a planned
  row's and a rail fan-out's) share that key, so both went, and a planned rail lost 8 vias in every seed.  Remove by
  identity, or count per key; and check a dedupe on the case of exact coincidence.
- **A router can leave two vias of one net with their holes overlapping** (DroneChirp-TXR RC3, 2026-12-11). Two
  +2V5_CML vias sat 0.20 mm apart with 0.25 mm drills. Connectivity was fine and DRC called it only a hole_to_hole
  warning, but the board can't be drilled that way.
  - Gate DRC at 0 items of every severity, not only errors.
  - Merge such a pair by deleting one via, and only when every track end on it lies inside the other via's pad.
  - Don't move the track ends onto the kept via: a 0.8 mm track's end cap moved 0.2 mm and broke clearance to a
    neighbouring net.
- **A cleanup pass must not reshape frozen copper** (same board). (DroneChirp-TXR RC3, 2026-12-16)
  - The router's tidy straightened corners on planned rows with no clearance check. It cut a supply corner into a
    diagonal against a no-connect pad, and joined a signal's end diagonally against another net's via.
  - Once copper is planned and checked, every later pass (tidy, spread, prune) leaves it alone, or re-runs the checks
    that passed it.
  - **Straighten routed tracks once, and store the result.** Straightened again after later copper had been laid beside it, an earlier stage moved two
    nets into that copper: 167 violations. A flag "done" beside each stage, which only the last may lack, ended that. (KiCad 10.0.7; a private radio
    project, 2026-12-30)
- **After a late change keep every old track that still fits, above all inside a window that was solved for fields.** The cures of a review changed
  parts and nets on a finished amplifier board. All slow nets laid anew gave a clean board, but 87 of 754 mm² of copper beside the solved output
  network and 143 of 2234 beside the filters were no longer the solved ones; a comparison of the solved with the drawn copper stopped it. At the
  second try the 44 nets with copper in those windows stayed, and the 71 without and the changed ones were laid again: 0 and 21 mm² differed, and no
  field solution had to be run again. (a private radio project, 2026-12-31; own check with shapely)
  - **Let KiCad's report name the tracks that clash with a changed part, take away only these, and prune the ends that then hang.** The report's JSON
    form gives each item's uuid. 30 tracks and vias and 35 loose ends went, and the router closed the gaps in about ten minutes. (KiCad 10.0.7; a
    private radio project, 2026-12-31)
- **Check every copy of a repeated block after routing, not one of each kind.** The blocks are alike; the tracks the
  router laid across them are not. The drop in one 12 V output of eight was solved as the example; another's 3 A went through
  one via, 167 % of its rating, and DRC was clean. (BenchPower, 2026-12-23)
- **A power lane is closed by a row of vias, each of which was allowed,** or parted by one signal track between a shunt and
  its capacitor. KiCad then drops the pieces without a pad, so the gap looks 60 mm long. Refill with island removal off, and
  print the narrowest place between the pieces with the vias and tracks there (`tools/lane_cuts.py`): those are the nets to
  lift, and the place to bar. (BenchPower, 2026-12-23)
- **Read DRC's "unconnected" between two zones of one net as a pad joined to nothing, and find the pad.** Three such
  lines had been on every board for two days. I took them for islands of fill and wrote a pass to stitch them. One
  was a regulator's ground pin: between its two input pins, a neighbour's fan-out vias in front of it, joined only
  to a patch of fill. `tidy`'s "no room for a stitching via (pads U310.2)" named it; I had not asked why there was
  no room. (CostasLink-FMC, 2026-11-27)
- **A clean-up pass must judge copper by its full width, as the router did** (CostasLink-FMC rev B, 2026-12-02). The
  router joined an inductor's supply pad to its rail through a track whose edge overlapped the pad by 0.04 mm on its
  way to a via. It counted that as the join, so it never routed the pad's own planned via. The tidy pass then found
  that via dangling and removed it. It trimmed the track back from its far end, testing points on the centre line,
  which never meets the pad. The pad was left with no copper. DRC found it, and the release's rail check showed
  three chips "unreached" on that rail. Two routes in a row did the same. Any pass that trims, removes or judges
  "touching" must use the same geometry the router used to decide a join: the track's half width, not its centre.
- **A via KiCad calls dangling may be the one joint between two items on its layer** (CostasLink-FMC D+2,
  2026-12-15). KiCad calls a via dangling when it reaches copper on one layer only. A comparator pin's fan-out via
  stood 1 mm off its pad on a stub, and a resistor's pad on the same net overlapped the via; the router counted that
  as the join. The tidy pass removed the "dangling" via and split five nets, each 0.15 to 1.4 mm open. Before removing
  such a via, list the items of its net it touches; if two or more, lay a track from its centre to each in its place.
- **Remove duplicate tracks in every round of a tidy, not once before it** (same day). A step that replaces a
  one-layer via with tracks to the items it joined can lay a track that repeats one already there, end for end. Each
  copy's end then touches the other, so neither looks dangling. Three such spurs reached DRC. (CostasLink-FMC D+2, 2026-12-16)
- **An island with a pad and no via passes the net check and fails DRC as zone against zone** (same day). The
  tidy found no room for a stitching via in a fill island with one decoupling capacitor's ground pad. Every item
  of the net was connected to the plane, so the net check passed it. KiCad's DRC reported 'GND top' against
  'GND bottom' unconnected, with no position. Find such islands by testing each fill island (holes respected) for a
  via or a pad with another connection. Read the tidy's "no room" lines as defects to repair, not notes. (CostasLink-FMC D+2, 2026-12-16)

- **Try a step that comes after the router on an unrouted copy first.** The full build took 15 minutes, the planned board without the router 70 seconds. In a scratch copy the new stitching step ran on the planned
  board, and the silkscreen step refused its vias in the title block at once; the route already running was stopped. Start the long run when the short one is clean, and end the edits before it: a rule changed while it runs
  is not in the board it writes. (BenchRF, 2026-12-26; two routes were thrown away for this)

- **After a small change to a finished board, compare the two order packages from the Gerbers, net by net.** Six small changes were to go into a board that was ready to order, and "break nothing". "The build passes"
  is not that proof. A script (BenchPower `design_reviews/2026-12-26_Claude-Opus-5.6/work/before_after.py`, 12 s) reads both zips and lists for each layer the flashes and strokes that are gone or new, with their nets;
  each pour's area lost and **its number of pieces**; new and lost holes, and how near the new ones come to other nets and to the fast pairs; and the lines of the parts and placement lists that differ. Every
  line of its page must be one that you meant. (BenchPower, 2026-12-26)
  - **List the printed texts of both boards too.** The label placer had silently dropped eleven parts' names round the new fiducials, a ball grid's that the assembly remark names among them. The marks moved by 3 mm and it was back.

## Net length and detour checks

- **Never fence a block on both routing layers** (GPSDO rev B, 2026-10-09). The helper
  block's right edge carried the +3V3_D spine on F.Cu and an I2C pair on In2 for its
  whole length, so nothing could leave that side. The six clock branches to the
  right-hand column went round the block: 171-319 mm and 6-14 vias each, against rev
  A's 39-115 mm and 2, and one did not route at all. The detours then stranded three
  other nets. Run a long run on the layer that leaves the other free where the branches
  cross, and draw the crossing by hand.
- **After every routed build, list each clock net's length and vias against the last
  revision.** DRC passes a 300 mm clock; the comparison does not. (GPSDO rev B, 2026-10-09)
  Compare every net, not only the clocks. After some lines had made room for others one I2C line was 428 mm long, 219 before. Its rise time was still
  allowed (0.25 of 0.3 us), but that sum had to be made. (a private radio project, 2026-12-31; computed)
- **And every RF net's length against the shortest path through its pads** (CostasLink rev A
  bring-up, 2026-10-29).
  - What happened: LO TX MON's tap, C231 to the U.FL J204, 12.3 mm apart, was routed 115.6 mm round
    the north half of the board.
  - DRC, the net check and the design reviews passed it: they ask whether a net is connected, not
    how far it goes. The bench found it: the monitor read 25.7 dB low at 5.8 GHz, and its loss grew
    from 2 dB at 3 GHz with ripple, a long mismatched line.
  - The check: each net's track length over its pads' minimum spanning tree, printed for every net
    over 2x; an RF net (touching a U.FL, SMA or MMCX, or named RF or LO) fails at 1.5x and 10 mm
    extra (CostasLink `tools/detour_check.py`).  A monitor tap is as much an RF line as the path it
    taps: route it by hand, short, as the 50 ohm line it is.
  - **Put it in the RF net class.** Neither CostasLink LO MON tap, nor the synthesizer outputs that
    feed them, was in any class list. They went in at the Default 0.15 mm and 0.2 mm (about 60-75 ohm
    against the 0.29 mm CPWG's 50), through 2-4 vias each, with their 27 nH pull-ups at the ends of
    2.5-17 mm branches instead of at the pins. LO RX MON's 9.5 mm tap still read 8 dB low at 5.8 GHz
    and 17-22 dB low at 3.0-3.4 GHz. The same chips' other outputs, in the LO class, were laid right:
    the pull-up 1.0 mm from the pin.
- **On a latency board, the fast path is placed and routed first, and measured pin to pin** (CostasLink-FMC, aiming at
  10 ns jack to jack). Weighted like any slow net, the window comparators scattered (one 35 mm from the rest) and the
  routed baseband amplifier's output reached its farthest comparator over 97 mm and 13 vias: 0.78 ns, where the budget
  had 0.3. Give the latency legs' nets the 50 Ω nets' weight in placement, route them before the rails, and measure the
  longest pin-to-pin path through the copper (`tools/fastpath_lengths.py`), not the net's total length: a fanned net's
  branches add, its delay does not. At 6-7 ps/mm, moving a mixer along the chain trades RF line for baseband line at
  nearly the same delay; only detours and vias cost time. (CostasLink-FMC, 2026-11-26)

## Exact-geometry clearance tests

- **The exact-geometry checks a generator places vias with must use each neighbour's class clearance**, not one number
  (ground vias were 0.13 mm from 50 Ω lines whose class asks 0.2), and **the hole check must see pads' drills**, not
  only vias' (twelve ground vias within 0.1 mm of an SMA's 1.6 mm posts). **The router must know the fiducials' clear
  ring** (a 2V5 track and via ran through one), and **tent the vias** (an open via beside a pad is a mask bridge). All
  four were DRC classes on the first complete board, and none is a routing problem. (CostasLink-FMC, 2026-11-26)
- **Give a router of your own 4 um more than the rule.** A land's round corner is a polygon in the script and an arc in KiCad: 0.1488 mm where 0.15
  was asked, at one place in 1,073 vias. (KiCad 10.0.7; a private radio project, 2026-12-30)
- **When the track clearance goes under the hole clearance's reach, the via's keep-out is set by its drill.** Pad
  0.45, drill 0.25, hole clearance 0.2: other copper stays 0.325 mm from the centre. At 0.13 mm of track clearance
  the pad's own 0.355 covered it; at 0.095 it is 0.320, and the board had 93 errors of 5 um. (CostasLink-FMC, 2026-11-27)
- **Check a widened or moved track against holes, not only copper** (same day). On an inner layer a via may have no
  land, so its copper shape there is small. The board's 0.2 mm from a hole to other copper must be checked against
  the via's hole shape as well. (CostasLink-FMC rev B, 2026-12-09)
- **Judge "a pad ahead" by the pads' outlines, not their centres** (CostasLink-FMC D+2, 2026-12-16). The 50 ohm
  necks at fine-pitch pins took the way out with no other pad's centre within 0.45 mm of the axis. A switch's ground
  paddle is 1.2 mm tall, and its centre stood 0.5 mm off pin 6's axis. So the neck ran into the paddle and shorted the
  detector line to ground. Test each pad's box against the neck's corridor: its half width plus the class clearance.
- **Widen at a tight clearance by exact geometry; the router's grid is half a cell pessimistic** (same day). The
  router closed two 50 ohm lines' last gaps to their vias at its 0.10 mm fallback. The grid's own widening test
  (0.1 mm cells, 0.2 mm RF clearance) found no room. A test of the sampled centre line against each item's exact
  shape widened all seven runs, and DRC passed. Widen right after the step that lays them, and again after routing. (CostasLink-FMC D+2, 2026-12-16)
- **When a step refuses something, print which of its tests refused it before writing a fallback** (same day).
  The connector's ground vias were refused beside a planned pair, and an exact-geometry fallback was added. It
  changed nothing. A print of each refused pad's reason showed a no-via cell for all sixteen: every pad bans vias in
  itself, this one too, and the fallback had repeated that test. Without it, 59 of 62 pads have their via, against
  51 before. A search's goal snapped to the nearer grid row did the same: the one-row way between two vias was the
  other row, so let either row end the search. (CostasLink-FMC D+2, 2026-12-16)
- **A clearance probe that measures to a pad's edges misses a point inside the pad** (same day). A via placed by
  such a probe sat inside a 1.6 x 0.9 mm power pad on the other side, and DRC caught it. Test inside before
  distance. (CostasLink-FMC D+2, 2026-12-16)
