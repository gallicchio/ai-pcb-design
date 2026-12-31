# The maze router and closure campaigns

Routing what the plan left, and getting a board from "nearly routed" to DRC 0.

## Maze router and rip-up

- **Use KiCadRoutingTools for what the plan leaves, before writing or extending a router of our own** (Jason, 2026-12-22;
  tried on BenchPower, 2026-12-23, commit f7229e7). <https://github.com/drandyhaas/KiCadRoutingTools> is an open-source
  (MIT) grid router with rip-up for KiCad 9 and 10, written in Rust, with a command line and documents for agents. On a
  six-layer board of 1056 parts and 625 nets it laid the USB pairs in 40 s, 300 short nets in 5 minutes, and the I2C buses
  to 30 chips in 73 s, clean on KiCad's DRC. BenchPower's `tools/route.py` and `tools/ROUTER.md` are the set-up to copy.
  - **Plan first, lock the plan, route in stages:** pairs; nets whose pads lie within 8 mm; buses; supply stragglers; the
    rest. Keep each stage's tracks in a file of the repository, so that a build needs no router. Give later stages the
    earlier signals unlocked, with `--rip-existing-nets "*"`. It never moves a net that owns a zone, so rails go after the
    buses, or they wrap round pins that then cannot be reached.
  - **It crosses pours that carry amperes.** The fill flows round a track, DRC is clean, and a converter's switching node is
    cut from its coil. Give it one-layer keep-outs over necks, loops and lanes, and check afterwards that each power net's
    pads hang together through pours and vias alone (`tools/check_board.py`, power).
    Where a pour narrows into a pin, bar vias as well. A cut pour is not an open net: the router patches it with its own
    0.15 mm track, so its tracks in a net that owns a pour are the sign.
  - **Repair, do not start over.** The last stage took 20 minutes and left one net open and two pours cut. A repair stage
    that lifts only the nets crossing a keep-out and those named, and lays them with the rest free to move, took 5.
  - **After its last stage, run every check of the earlier stages again, and keep the routes from before it.** The last
    stage must be free to move earlier loose copper (with the ball stubs locked 16 to 22 nets failed, loose 4), and that
    freedom re-laid small supplies, cut three supply pours and three converters' input loops that had passed two hours
    before, and gave two jack lines vias. What it broke was put back from the file kept before it; what only crossed a
    pour was lifted and laid again one net at a time by a maze router that moves nothing unless told to
    (ECP5-white-rabbit `tools/onenet.py` and `tools/ROUTER.md`, 2026-12-24). Its "plane finalize" ran half an hour after
    the copper was written and rewired pours that our own checks judge: `KICAD_PLANE_FINALIZE=0`.
  - **Flags that mattered:** `KICAD_PYTHON` naming a Python with `pcbnew` (exact zone fills), `--max-iterations 3000000` (the
    default gives up on a 20 mm way on a 0.05 mm grid), `--escalation board` (the default narrows tracks to 0.089 mm, below
    the board's own rules). Hand it the board without its `.kicad_dru`: a rule for one area was applied everywhere.
  - **It takes the net classes' clearances from a `.kicad_pro` of the same name beside the input, and says nothing when there is none.** A copy routed without one had 24
    clearance errors against 50 ohm lines; with the file beside it, 0. Loose ends that you leave for it to pick up are cut back afterwards to their last joint, not deleted: its
    tracks join others in their middle. (CostasLink-FMC, 11 nets in a finished board, 2026-12-24)
  - **For buses between fine-pitch parts** (read, not tried): `route.py --bus` keeps a bus side by side; `awx/route_bus.py`
    (experimental) plans the fan-out at both ends before any copper. It does not choose FPGA balls the way our rivers do
    ("For an FPGA, start a river at each end", in
    [stackup-pours-and-fanout.md](stackup-pours-and-fanout.md#pin-order-swaps-and-crossings)): it takes each net's ball as
    given, and `--swappable-nets` only exchanges balls among the nets named, knowing nothing of banks or voltages.
    For single nets it moves the pins of the part whose designator sorts second as text, so with the FPGA as U1 and the
    SDRAM as U305 it would swap the SDRAM's. Assign the balls with our planner and give it the board with them fixed.
  - **Look at the widths it laid.** Even with `--escalation board` it laid three nets 0.10 mm wide on a 0.15 mm class. Take such nets out of the stage and lay them yourself.
  - **A switching pour is a wall for vias too.** A push router set one via of a slow line into a buck's switch node and cut it in two; DRC shows that only as a zone not
    connected to itself. (Both DroneSAR-D, 2026-12-25)
  - **Lock nothing between two runs; give it one run with an order of precedence.** With a first run's tracks locked, the second could not reach 13 to 19 nets
    between closely set gates. One run over all 115 slow nets, the boxed-in ones named to go first and free to take up its own tracks, joined 319 of 319
    pads in 18 minutes, where nets put back one at a time left a pin open in 3 of 6 cases. (a private radio project, 2026-12-30; from its log)
- **Router.**
  - The Java autorouter (Freerouting) made things worse.
  - A simple maze router plus hand-planned routes worked (GPSDO). River-routing buses
    first worked (ECP5 P5).
  - When routing fails, look at postage stamps of the router's own obstacle grid around
    one failed connection. Three looks found what a day of blind rebuilds did not (ECP5
    P3; memory). Take them the moment the net fails: by the end of the run later nets
    have covered over what walled it in.
  - Rip-up and reroute is a short function and worth it: keep the cells a walled-in
    search explored, take out the router-laid copper of the nets that bound them, route
    the walled-in net first and then those, and keep the result only if fewer nets end
    in pieces (else put the old copper back exactly). On OWLternating Current it
    finished 4 to 6 nets per run that ordering alone could not. Tag what the router laid
    (planned copper is never ripped), and make vias removable (count each drill's
    keep-out instead of setting a flag).
  - **Before a regional rip-up, empty the box and ask why each stuck pin is still walled.** On DroneChirp-TXR's RC3
    (2026-12-03), sixteen regional steps each ripped every router-laid signal track in a box round the stuck pins and
    routed those nets first; none ended with fewer nets in pieces. A trial on the emptied board showed why: 9 of the 16
    stuck pins were still walled. The walls were planned copper: frozen slow rows, rail runs, a lane under a connector
    pin, planned ground vias, with every via spot banned. The other nets closed only by taking a neighbour's room.
    Run that trial first (each stuck net alone, with the walls named). If planned copper walls a pin, change the plan
    at that pin, for example with a pin via or a re-ordered row. Ripping router copper cannot open it.
  - Put every signal on the FPGA face that looks at its chip when the plan is first
    made, spare balls permitting. A slow control line on the far face is the board's
    longest route and the first to fail when anything tightens (ECP5's AD9238 DCS and
    PDWN_A: 60 mm detours from bank 8 that only the fine grid finds). Moving them late
    is not free: the pin swap that follows a plan change reshuffles other balls and a
    board routed at the margin loses other nets (build 28 tried and reverted). A long
    slow line the router finds only by luck is laid by hand on the route it once found,
    before routing: the router cannot lose what it never has to find.
  - A routing report's first-pass failure list is not the result; the retry and fine
    passes fix most of it. Judge by DRC's unconnected count.
  - **A net router must not stop at the first piece it cannot join.** OWLternating
    Current's first runs joined each net's pieces smallest first and returned on the
    first failure: one walled-in pad left +3V3 in 35 pieces. Set the failed piece aside
    (others may still reach it) and go on; report why each failure failed (walled in, or
    out of search budget), because the cures differ.
- **A board at the router's limit fails one net at a time, and a different one each run**
  (GPSDO rev B, 2026-10-10, after 26 parts were added). More attempts (16, 32) and a
  wider board did nothing. What did:
  - **Terminal protection**: while a net routes, block the free cells round every other
    pending net's terminal, and give exactly those back before its own copper goes in.
    Otherwise an early net runs half a millimetre past a later net's hand-over point and
    seals it in.
  - **Exempt the nets that route first** and must stay short (the helper clocks): under
    protection they detoured round every pending terminal, 149 mm instead of 98.
  - **A keep-away for asynchronous aggressors**: clocks 1.2 mm from I2C. A router with
    one clearance put a 55 mm clock beside SCL.
  - **Late hand routes**: copper drawn by hand only if the net is still split after
    routing, and only where the real geometry is clear (several candidate paths, vias
    checked). Laid early, any hand copper in the congested band moves the outcome.
- **Join a net's short connections before routing any net whole** (CostasLink Response
  15). A router that takes nets in order of span routes a board-wide net's 2 mm hop late:
  VC's U112 pin 7 to its capacitor, the PI node's two resistors. By then the long nets
  have fenced the pad in. Before the long routing, join every pair of a signal net's
  pieces whose pads lie within 5 mm, shortest pair first. Search only round the pair:
  the top layer without a via first, then any layer. CostasLink joined 72 of 95 that way.
  With the GND fix, nets in pieces after the repair went from 3 to 2, and from 3 to 1
  together with the next item. GPSDO rev B's terminal protection is the other cure for
  the same disease.
- **Two nets that wall each other in either order need negotiation, not a deeper rip-up** (DroneChirp-TXR RC3,
  2026-12-09). The repair ripped up to six walls one level down and had no memory, so SPI_MOSI and SNS_SDA, and
  REF_MON_AC and REF_MON_BIAS, never both came out whole. PathFinder rounds fixed it (McMurchie and Ebeling, 1995):
  - each net of the set sees the others' router copper as a cost, not a wall: (1 + history) x (1 + pf x occupancy)
    per grid step;
  - pf starts at 0.5 and grows 1.6 times a round, and each cell still contested at a round's end adds to its history.
  On 15-16 contending nets it converged in 8 rounds (7-9 min): all 16 whole in reverse order, where routing them in
  turn left three walled. Keep pads, planned rows and every other net hard; keep the result only if fewer nets end in
  pieces, else put every net's old copper back.
- **Paste-only windows aren't copper.** A footprint's exposed pad often carries paste apertures as separate pads with
  no copper layer. A free-space search that counted them as copper found no room for a single ground via in the pod's
  switch EPs, and also blocked return-via spots nearby. Filter pads by their copper layers before treating them as
  obstacles. (KiCad 10, DroneChirp, 2026-11-26)
- **A "free room" check for a part or via must read the outline and its slots, holes, courtyards and keep-outs as
  well as copper.** On DroneChirp RC3 a site judged empty on copper alone sat inside an Edge.Cuts slot beside a
  3.9 mm bridge. The tool that checks moved pads now reads all of these.
- **Two grid cells a track, not three.** 0.15 mm tracks with 0.127 mm between take three 0.1 mm cells; 0.10 and 0.10
  take two, and pass between vias 0.8 mm apart. Set the grid's clearance a hair under the gap (0.095 for 0.10), or a
  cell exactly on the limit counts as blocked. (CostasLink-FMC, 2026-11-26)
- **A planned track thinner than the grid's half diagonal can own no cell.** The planned stubs start at pads and
  vias, off the grid; at 0.10 mm (half width 0.05, under 0.071) a stub passed between cell centres, joined nothing,
  and 100 short nets failed with "no cells on the allowed layers". Keep planned copper at 0.15 mm on a 0.1 mm grid;
  the router's own tracks run cell to cell. Run the route-alone diagnostic after any change of width or clearance. (CostasLink-FMC, 2026-11-26)
- **A pass that may use one layer only must be confined to its net's neighbourhood, and must take back what a failed
  try laid.** A three-pad 50 ohm net, its pads 9 mm apart, was joined on the top by 131 mm of line round half the
  board, because that path existed; a 0.3 mm move of one capacitor had opened it. Until then the same net had failed
  the pass and taken two vias, 11 mm. (CostasLink-FMC, 2026-11-27)
- **A grid router's test for "two nets share a cell" has to see every cell a track's centre runs through.** Sampling
  the centre line and keeping only the samples that fall exactly on a cell's centre sees a diagonal's two ends and
  nothing between: 29 crossings on a "routed" board. Run DRC on every routed trial, complete or not; the crossings
  and the hole-clearance errors of "When the track clearance goes under the hole clearance's reach, the via's
  keep-out is set by its drill" (`guide/routing/cleanup-and-checks.md`) were on a board that was being judged by
  its count of unjoined nets alone. (CostasLink-FMC, 2026-11-27)
- **An exact search needs a greedy second try on a many-layer board.** With five routing layers, each with a
  direction cost, a long net's best path costs 10 % more than the heuristic's straight line and the search opens
  every state inside that margin: eleven unobstructed nets "failed" on budget. Try again with the heuristic weighted. (CostasLink-FMC, 2026-11-27)
- **A grid router's rule for a path's cells must cover the cell a via lands on, for the track's own width.** The
  search checked that cell for the via (0.24 mm from its centre). A 0.8 mm bus that came down a via 0.6 mm from a
  rail's track began there 0.05 mm from it: four such on the board. And one path may not change layer twice within
  a hole's spacing: it had, two cells apart. (CostasLink-FMC, 2026-11-27)
  - **Fix it where the copper is laid, not by forbidding the move.** My first fix refused a via whose landing cell
    would not take the full width. A 0.8 mm bus could then land beside no pad on a crowded face, the bus stage fell
    back to its pass with the faces open, and the bus went under a synthesizer and took four of its pins' via
    places. The fix that costs nothing: the wide track leaves the via at the via's pad width for one grid step.
  - **A change to a router's rules changes the planned copper too.** Run the ten-minute diagnostic after it, and
    compare the list of pins without a via with the last board's, before the long route. I started the long route
    first and stopped it twenty minutes in.
- **A rip-up pass looks at every pocket a net is shut in.** A net closed in at both ends was given the walls of the
  pocket searched last, stayed in pieces at the other, and all was put back: "rip-up joined 0" was the pass, not the
  board. (CostasLink-FMC, 2026-11-27)
- **A rip-up pass can only take up what it knows how to lay again; check that this is every net.** Specs were
  written when a net was first routed by the long search. The nets a short-join pass had finished had none, 229 of
  them, and stood as walls no rip-up could move. (CostasLink-FMC, 2026-11-27)
- **"Walled in" after flooding the whole board means the goal is the enclosed end.** Search from there, and record
  that pocket. An optimisation that skipped "hopeless" starts skipped exactly the useful one. (CostasLink-FMC, 2026-11-27)
- **Finish a walled-in net with a one-net router on the routed board, and ask which layer refuses a via** (same
  day). A QFN's west pins faced a part on the back, a crystal and seven vias, and one pin had no way out; the
  router's own rip-up failed. A grid search on the finished board found a path (CostasLink-FMC D+2, 2026-12-16):
  - Rasterize each layer's copper at 0.025 mm and apply the board's clearances, halos and keep-outs by distance
    transform.
  - Search with A* at 0.05 mm, allowing a via only where every layer allows one.
  - With no path, list each cell of the start's pocket that only one layer refuses a via, with that layer's nearest
    item. Here one 3 mm inner run blocked 76 cells.
  - Move that run, route the net (114 mm, seven vias), then route the moved nets again. DRC was clean, in minutes,
    against a four-hour route that would have walled in something else.
- **A one-net router's goal via is taken as standing: test it before laying it** (same day). The router reached a
  goal via that met two other nets. A scan for places clear on every layer found a good one. (CostasLink-FMC D+2, 2026-12-16)
- **In a hand repair, route first the nets walled in at their pins, and the net with the big pocket last** (same
  day). Each one-net route takes the cheapest via place, and that may be the only one another net has. Three nets
  needed three tries in three orders. Before each route, scan for places blocked by a single item, and look for
  what can move: a layer-change via, a slow line's short run, a fan-out stub. (CostasLink-FMC D+2, 2026-12-16)
  A net with 104 pins that came last missed two: take up the net that walls the pin in, lay the walled-in one first, or draw its first millimetres by hand.
  (a private radio project, 2026-12-30)
- **A router puts vias into pads unless told not to, and may then close a pad in.** Lay each pad's way out by hand where parts stand close, and give
  the router keep-outs round finished blocks. (a private radio project, 2026-12-30)
- **When a router says only "no route", look at the pin and not at the log.** Once a signal's via stood where the metal plate touches the board; twice a pin was
  walled in by a neighbour's hand-drawn track. Let the script that plans copper refuse signal vias on such areas, and draw the ways out of one corner
  together. It took an afternoon. (a private radio project, 2026-12-30)

## Closure campaigns

- **A chain of closure reworks can drift off the plan it started on, so check the plan of the closing board's copper
  before the finish** (DroneChirp-TXR RC3, 2026-12-10). A rework imported the planned rows of nets it did not rip as
  router copper, so its repair could rip and re-route them. Two steps later the best board had kept only 1635 of the
  plan's 2340 common row items, and fitted neither the old plan nor the new one. A full build on the new plan kept
  2278 of them: tidy and tune trim one or two items a net.
  - Match each plan row's segments and vias on the board, per net (tools/rc3/plan_rows.py).
  - Count the old-only, new-only and common items, and calibrate on the plan tests' own boards first.
  - The finish's tools that tell planned copper from router copper need the plan the board really carries.
  - Laying every planned row hard in a rework keeps the board on its plan but makes closure much harder. On the pod,
    18 nets were in pieces after the first pass, against 11 with only the ripped nets' rows hard, and the step
    stalled. Decide which you need before the line starts.
- **A generated board's router is chaotic: build placement variants in parallel.**  One moved
  part reroutes the whole board, and a net that routed before can end up walled in somewhere
  else (CostasLink build 18: moving one tap resistor walled in DAC 2's pins; anchoring it beside
  its jack walled in a comparator's input instead).  The build is deterministic, so copy the
  project to three or four scratch directories, change one anchor in each, run them at once
  (32 cores; about 25 minutes for four), and keep the one that routes completely, instead of
  one guess per 11-minute build.
- **A new footprint changes the router's luck** (CostasLink, Prompt 31).  Swapping a 6-pad balun for a
  4-pad one left 3 nets in pieces where the last build had 1.  Try seeds side by side in rsync'd copies
  (`COSTASLINK_ROUTE_SEED=n python3 gen/board.py`, 9 min each, six at once on 32 cores) and keep the
  seed that finishes in `gen/routes.py`.
- **Every planned escape takes a via spot a neighbour was using** (DroneChirp-TXR RC3, 2026-12-09). THERM_N's planned
  via beside a pull-up fixed THERM_N in every seed, and HEAT_EN, on the next pad, was walled in every seed of the next
  campaign. After planning an escape or adding vias in a crowded spot, trial each neighbouring net alone on the plan
  before the campaign. A campaign that only counts nets in pieces shows the trade a day later.
- **Planned rows saturate.** Folding the router's walled nets as planned rows took a campaign from 8 nets in pieces
  to 15-17. Each fold moved the rails and walled the next set, and two nets walled each other whichever went first.
  Past a point, give room back first: drop the extras that no gate asks for. Then fold only the nets that fail by
  order, and in the same trial re-route everything laid after the rails. (DroneChirp)
- **A rework that rips a planned net must lay that net's planned route again** (DroneChirp-TXR RC3, 2026-12-09). The
  rework puts the plan down, then puts back the source board's router copper, but the pod's generator laid its
  planned routes for 74 stubborn nets only in the full flow. In a rework their copper came back as the source board's
  router copper. A closure step that ripped four of them in pieces left the router to find their routes alone, and it
  failed where the planned route runs whole: one net kept 2 of its route's 19 items, walled in at a capacitor pad. Two
  closure steps were lost this way. Have the rework lay each ripped net's planned route as new copper (the pod's
  DRONECHIRP_REWORK_ROWS), or refuse to rip a planned net without it. Also, a board carried onto a new plan by a
  rework does not take the plan's new routes for nets it already routes: check which of the plan's additions it
  really carries.
- **A walled pad's pocket names what to rip** (same day). A rework's first pass logs each walled pad's pocket: the
  free cells round the pad on each layer. List every other net's copper within 0.6 mm of each pocket, marked planned or
  router (the item is or is not on the plan test's board). The router nets are the next step's rip list. A pocket
  walled only by planned copper needs a planned route moved, and no rip-up will free it. The pod's
  `tools/rc3/pocket_walls.py` does this in under a second. (DroneChirp-TXR RC3, 2026-12-09)
- **When closure stalls, route the stuck nets on the plan alone before another campaign** (same day). Three closure
  steps on two lines stayed at 8-10 nets in pieces, the same pads walled each time. Routed together on the planned
  board, with no router copper at all, four of the eight still failed, so their walls were the plan's own. Every wall
  was a route that an earlier negotiation had frozen into the plan to close other nets: one such route walled three
  of the four pads. Folding more nets into the plan would only have moved the walls again. Run this plan-only trial
  first. It takes 10 minutes and tells you whether the fix is a rework or a plan change. Mark which planned routes
  are there for an electrical reason and which only for closure, so the second kind can be re-routed when they wall
  something. (DroneChirp-TXR RC3, 2026-12-09)
- **To free a pad walled by planned rows, cut the rows locally, plan the pad's sibling nets with it, and lay the
  rows that were planned after the rails before them** (DroneChirp-TXR RC3, 2026-12-10). Four pads were walled by
  rows an earlier negotiation had planned. Each fix below was routed whole at the plan point, yet the plan test
  broke after the router's rails stage:
  - Re-routing the walling rows whole, one of them 150 items long, moved where the router took the rails. 101-149
    rows planned after the rails were refused (the old plan had 28), and three heater links ended in pieces.
  - Cutting only the rows' items within 1.3 mm of the walled pads (`tools/rc3/cut_rows.py`), routing the pads' nets
    first and then rejoining the cuts still moved the rails.
  - Planning one heater sense line walled the next one's pad: four such lines run to adjacent pins of one converter.
    Planning all four together fixed it.
  - The rows planned after the rails were refused by rails that had moved. Re-routing them after the rails moves
    them, and some carry an electrical reason (a remote-sense line) or lie in EM-verified regions. Laying the same
    rows, unchanged, at the plan point, before the rails, made the rails go round them instead.
  - One heater link was then walled by a rail that had moved. Planning it too gave a plan with nothing refused, the
    rails whole, and no existing row moved except the few items at the walled pads.
  Run each step as a plan trial (10-20 minutes); compare the rails stage's refusals and "rails in pieces" with the
  last plan test, not only the trial nets.
- **Re-planning a net, keep the other nets' escapes where they are** (DroneChirp-TXR RC3, 2026-12-11). Moving one
  capacitor's escape via to free a corridor shifted two neighbouring lanes, and the next plan test refused 26 rows.
  Give the stuck net its own rows between the escapes as they stand, and leave the escapes alone.
- **Sort a planned board's FAILs into "routing will fix it" and "only placement can" before any campaign**
  (DroneChirp-TXR RC3, 2026-12-09). For a week the planned-board gates were read as "the usual planned-board FAILs".
  Among them were 10 supply pins whose capacitor stood 3-7 mm away, nine exposed pads short of their ground vias, and
  a rail beside a heater FET's drain. None of these changes after routing. A rule that measures a pad-to-part
  distance, a via inside a pad, or copper that the plan lays first is a placement or plan rule. Fix it, re-trial
  the planned rows it moves, and only then route. One cause was a board stretch: a 6 mm grow put the cut between a
  chip and its capacitor. Run the decoupling rule after every grow or bulk move.
- **A pad-escape gate must use the router's own bans** (same board, 2026-12-12/13). Without the router's keep-outs,
  no-via cells and via-blocking pours, the model found via spots the router forbids. With them it found the one pad
  that would wall the next run. Two calibration points (DroneChirp-TXR RC3):
  - a connector's keep-out circle stays open to its own net and GND;
  - a pour bans other nets' vias only if it was made to.
- **Emulate the router's lay test on a plan's geometry before launching it.** A one-second check spares a 45-minute
  plan test. Pads as boxes against pads as rounded rectangles differed by 0.03 mm, and that refused two vias. (DroneChirp-TXR)
- **Relaying a ripped net's planned rows can evict a fast pair** (DroneChirp-TXR RC3, 2026-12-11). A closure step
  ripped S_RX_SEL and put its planned rows back as hard copper. Earlier steps had routed S_RX_SEL off plan, and the
  fast pairs INJ0_N and CLK_Q0P had moved into the rows' space. The step removed both pairs ("INJ0_N meets S_RX_SEL"),
  they would not re-couple, and all three runs ended worse than they started (5 -> 6-9 nets in pieces).
  - Before relaying rows hard, read the step's "meets" list.
  - If a fast net is on it, route that ripped net afresh (its rows soft) when the rows came from a router trial.
  - Never let a slow net's rows displace a fast pair.
- **When closure steps chase each other in one pocket, stop single-net reworks and trial the pocket's nets jointly**
  (DroneChirp-TXR RC3, 2026-12-12). For a day, each rework on both layout lines closed its 2-4 target nets and
  opened 2-3 neighbours, all in one 22 x 38 mm patch (x 26-48, y 62-100). The open count held at 3-5.
  - **Measure before growing the board.** A 10 mm density map showed the copper load in one 20 mm column, with the
    cold end nearly empty. A longer outline would not have touched the pocket.
  - **The joint trial routes every net in the pocket together at the plan point, with negotiation.** It closed 19
    of 20.
  - **Pin the rails before such a trial.** A trial routed ahead of the rails takes their corridors: +3V3, +3V3_RF
    and a heater rail ended in pieces. Copy the rails' copper inside the box from a build whose rails were whole, as
    planned rows, and freeze only the trial rows inside the box.
- **Stale planned rows: measure what relaying them would displace, not how stale they are** (DroneChirp-TXR RC3,
  2026-12-12). This follows the lesson above. A row-match tool (the share of a ripped net's planned rows still on the
  board) only raises the question. A row-meet tool (which nets the rows would cross if relaid) decides it.
  - A net at 13 % match that met only two slow nets could have stayed hard.
  - A net at 9.8 % match whose rows met about 40 nets, a fast pair among them, had to go soft.
- **A planned net can be sealed at its row's end by a rail joined before it.** The router joined +3V3's short
  connections first (join_near). One of them crossed the end of DET_CLK's planned row, so DET_CLK could not reach its
  pad. Route such nets ahead of the joins (DroneChirp's DRONECHIRP_EARLY list). (DroneChirp-TXR RC3, 2026-12-12)
- **No planned row may depend on where an unplanned fan-out via lands** (DroneChirp-TXR RC3, 2026-12-12). An
  outline change moved a capacitor's ground fan-out via 0.3 mm, and the plan refused a row beside it. Plan the via, or
  keep the row clear of everywhere the via can go.
- **Replan on a filled board** (same board, 2026-12-13). An extract of an unfilled board has no pours. A replanned
  sense line ran 8 mm² across a FET's drain pour, and a replanned via sat inside a via-blocking pour. (DroneChirp-TXR RC3)
- **Once rails start being planned one at a time, freeze all of them** (same board, 2026-12-13). Planning one rail
  that flipped with routing order sent a heater string 164 mm round the board (69 mm before). The string took the RF
  rail's link, and the RF rail's failed attempt broke the CML rail. From the first board with every rail whole,
  freeze every rail-stage route as planned copper, and make later folds route around them. (DroneChirp-TXR RC3)
- **Dead copper can be load-bearing** (same board, 2026-12-16). (DroneChirp-TXR RC3)
  - Removing a dead supply stub removed the only via, and the only In2 run, that had held two fast lanes on their
    routes. The generator routed both lanes elsewhere, and 23 planned rows collided with their new return vias.
  - After removing any copper, check that nothing the generator lays afterwards moved: compare every lane against the
    last good board straight after the lane pass, and stop the run if one moved.
  - Pin a route that matters with its own corridor box, not with whatever copper happens to be nearby.
- **Run the layout tool's own DRC on planned copper before routing** (same board, 2026-12-16). (DroneChirp-TXR RC3)
  - The plan checks used a model of the board with no NPTH holes, no outline clearance and no hole-to-hole rule. Six
    planned rows passed them and failed KiCad's DRC at the finish: tracks by a connector's peg hole, a via 0.5 mm from
    the edge, and two vias 0.355 mm apart.
  - Run KiCad's DRC on every planned board, with the run's own rule files. Keep the copper, hole, edge and
    hole-to-hole conflicts; drop dangling rows and silk. The bar is 0.
- **Before planning copper to close an open net, check which other nets' routed corridors it takes** (same board,
  2026-12-16). (DroneChirp-TXR RC3)
  - An escape planned for one open net sat on the only corridor another net had routed through on earlier boards.
    The next round the first net closed and the second opened at that spot, on every seed.
    The open count stayed flat while the fixes looked like progress.
  - Before installing planned copper, list the other nets whose finished-board copper it overlaps, on several boards.
    Compare each one's free path with and without the new copper.
    Any net that loses its path, or gains a long detour, gets planned copper in the same fix.
- **Pre-test the release run on a partly routed board of the new stack-up** before the long route: the DRC step found
  the crossings and the hole clearance on a trial that had already been set aside. (CostasLink-FMC, 2026-11-27)
- **DRC the planned copper before anything is routed.** The first route of the hand-laid board took 63 minutes and
  failed DRC with 70 errors, every one in copper or parts laid by hand that morning. A build that stops after the
  planned copper takes four minutes and its DRC shows all of them. The order now: planned copper and its DRC, the
  pair check, the pin distances, the cell check; then the route-alone diagnostic (12 minutes); then the route. (CostasLink-FMC, 2026-11-27)
- **Check that pours aren't eating the routing layers.** A +3V3 pour filled the inner layer across a whole board end.
  Read the first seed's layer use, and pull pours off layers the router needs. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Apply a routing fix only where the failure is.** A via-search fallback that rescued five chips' stranded pins made
  the whole first pass worse when applied to every chip (22-24 nets in pieces became 28-31): its extra vias walled in
  other nets. Target fixes at the parts that fail in every seed. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Two more layers can beat a placement rework.** Going from 4 to 6 layers (same top dielectric, so the RF widths
  held) took unjoined nets from 31-37 to 10-12. Three rounds of placement rework had gained only about 10.
  Where the new stack changes the top dielectric, see "More layers isn't a free fix on an RF board". (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - Fill the new ground layers only where they're needed: whole-board fills made the cold end a fin and broke the
    heater budget.
- **On a crowded board, let the open router lay the filtered supply branches last, then lift and relay only the nets still open, and let
  KiCad decide which run to keep.** KiCadRoutingTools gave a different answer at each run. With the wide filtered supplies first it left several
  signals open; with small loops, then signals, then those supplies, it left one to three. A loop that lifts only the open nets (and the ones
  open the round before) closed them in two rounds of a minute or two. Its own count of open pairs misses a pour that its vias have cut
  in two, so a run it called finished still had a break in the 3.3 V. Forbid vias in the pour's narrow places first.
  (RabbitEars, 2026-12-24.)

## Trials, reworks and diagnosis

- **Record the router's obstacle grid whenever a search fails** ("postage stamps": `gen/stamps.py`,
  `tools/route_stamps.py`). (DroneChirp, 2026-11-26)
  - A rendered stamp shows what walled the net in: which pad, via or track, and on which layer.
  - Tabulated across seeds:
    - a net that always fails against the same wall has a placement or rule cause;
    - one that fails against different walls is suffering from routing order.
- **Test each wall fix alone, against the planned copper, with only the walled nets routed.** Keep each fix that clears
  its own wall, and revert any that walls a neighbour. A 0.2 mm pin leg made one net whole and split two others. (DroneChirp, 2026-11-26)
- **Measure before re-planning copper for a rule.** Moving ten test pads onto their lines meant 4-6 hours of reworking
  tuned flip-flop and sampler copper. Model each as-planned branch first, and re-plan only those that fail (`guide/rf/`). (DroneChirp, 2026-11-26)
- **More layers isn't a free fix on an RF board.** An 8-layer trial routed 27 % better on the same placement, but
  JLCPCB's default 8-layer stack puts 0.116 mm of 2116 under the top copper, against the 6-layer stack's 0.21 mm of
  7628. Every RF width, launch and EM model would have to be redone on that default; the JLC08161H-7628 template keeps
  the 0.2104 mm (found later the same day: `guide/routing/stackup-pours-and-fanout.md`, "JLCPCB's 8-layer stack-ups can be read"). JLCPCB's public pages
  have no 8-layer tables, and one community copy was inconsistent (six coppers, 1.16 mm); the one named there sums
  right. Check the fab's real stack before planning a layer change, and try
  the router first: a negotiated rip-up with history costs before more copper layers. Where the top dielectric
  stays the same, see "Two more layers can beat a placement rework". (DroneChirp, 2026-11-26)
- **When a custom router plateaus, get a second opinion before changing the stack.** On the ECP5, Freerouting got only
  the leftover nets on top of our locked copper, with every keep-out and via ban in its DSN. It completed 3 of 47 (1
  legal), so the board was full, not the router. (DroneChirp, 2026-11-26)
  - Give it two extra free layers as a bound: the nets that then route are layer-limited, and the ones that still
    don't are placement limits.
  - DSN traps:
    - planes can hang the load;
    - with planes removed, it routes on the plane layers unless they get whole-board wire keep-outs;
    - KiCad's DSN export carries only a few net classes, so rebuild them;
    - turn off its analytics.
- **Before growing a board, measure its cut-line capacity.** On the ECP5 board, every full-width cut line had 55 mm or
  more free on its routing layers, so growing it by 8-16 mm would have recovered only 6-14 of 54 failing nets. The
  failures were local (DroneChirp, 2026-11-26):
  - nets walled in at their own pins;
  - a few contested pockets;
  - long nets that ran out of search budget.
  Fix those where they are (pin escapes, pocket re-placement, routing the long nets first with more budget) before
  adding area or layers.
- **In a rework that keeps all other copper, the seed changes nothing.** Two seeds gave identical boards on both
  lines. To get a different result, vary the route order or a setting. (DroneChirp-TXR RC3, 2026-12-12)
- **Don't model an added block as a keep-out box for trials on the old board** (same board, 2026-12-13). The box
  also covered the corridor beside the block. Two nets found no path in the box trials, yet routed fine on the block's
  real copper. Trial on the build that has the block. (DroneChirp-TXR RC3)
- **Before enforcing a layout constraint, compute what it protects** (same board, 2026-12-13). A thermistor pair was
  held to "route together", and no two-track lane existed. The circuit decides it (DroneChirp-TXR RC3):
  - a 10 k NTC, ratiometric, into a delta-sigma ADC, with 10 nF at the pins;
  - heaters that are linear loops, set through a 10 Hz filter.
  That makes split-loop pickup nanovolts, against 40 µV per 10 mK. The real rules were fast-net clearance for each
  leg and no PWM nearby.
- **Growing a board to free a corridor costs more than the area** (same board, 2026-12-12). A 4 mm bulge (DroneChirp-TXR RC3):
  - widened the router grid, which changed cell indices and so the router's iteration order, like a new seed;
  - shifted the edge stitching vias, placed by arc length along the outline, by 0.2-0.4 mm;
  - meant redoing the cover, the vibration check and the heater gains;
  - refused 85 planned rows, against 30 for replanning.
  Measure the corridor's capacity (max flow of tracks across it) first. Moving one feed out of the corridor freed as
  much.
- **Find a systematic open-net list's cause by removing one copper class at a time** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - Two seeds left the same 20 nets open. Each gap was tested on the router's first-pass board with one class removed:
    box rails, rails of record, planned signals, router signals, router ground.
  - The test showed the GNSS halo and free leads decided nothing, the frozen rails closed 8 gaps, and 9 nets had never
    been planned.
- **State what a proxy limit protects** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - "In2 hop ≤ 5 mm" stood for "the pour stays whole and its feed vias keep their rings".
  - The shortest legal hop was 10.6 mm, the measured checks passed, and the hop was accepted.
- **Count a corridor's capacity in real tracks, not lattice paths** (same board, 2026-12-15/16). (DroneChirp-TXR RC3)
  - A max-flow on a 0.3 mm lattice gave 13-24 crossings through a congested band. Real routes cost 2-4 lattice paths
    each, because a via blocks every layer around it and a route cuts the lattice's corners.
  - Count by laying real rows one at a time: track width and pitch, real vias with their keep-out on all four layers,
    several lay orders. It gave 6, and the binding cut was the corridor's mouth, not its narrowest stretch.
  - Lay a full band as one designed bus, with slots assigned by pin order at each end, and design its fan-out zones
    as a whole. Linking nets one at a time failed on order every time.
- **Judge a local layout change by whole-board counts against its base, not by the rows it targets.** On DroneChirp
  RC3 a via fix at one clock chip read "0 refused, lane laid". The whole run log showed 28 other rows refused, and a
  neighbouring PLL lane re-planned 10 mm shorter around the new vias. Every report quotes the total refusals, the
  lane-by-lane diff and the nets-in-pieces count, each against the base.
- **A router's search can leave hidden state behind: trial vias laid and ripped may keep their clearance bans.**
  Later stages (fan-out, planned rows) then depend on the search's history, not just its result. A change that
  finds the same route faster can move unrelated copper. When a stage "moves for no reason", dump the grid's
  banned cells before and after each stage and compare. (DroneChirp RC3)

A 2.5-hour route left 17 nets in pieces. Starting another would have been the wrong move: every one of its eleven
causes was found in minutes by asking the board (how: "A net 'in pieces' is the end of a chain: follow it one link
at a time, with a tool for each link"), and five of them were faults that had nothing to do with those 17 nets. (CostasLink-FMC, 2026-11-27)

- **A net "in pieces" is the end of a chain: follow it one link at a time, with a tool for each link.** (CostasLink-FMC, 2026-11-27)
  - *What stands round the pin* (`tools/pin_walls.py`: every other net's copper within a millimetre, by bearing).
    Every walled-in pin turned out to have no via of its own.
  - *Why it has no via*: make the fan-out print, for each pin it gives up on, what stood at each place it tried.
    "3V8_SW:track on In2" at eight pins, "RXDET_IN:track" in front of chips 40 mm from that net, another chip's pad at
    forty: three different faults, each named in one line.
  - *Which nets can never be routed*: the planned copper, the frozen nets, then every other net routed alone and
    taken out, with the nets that bound each failure's pocket. Ten minutes; run it until it is clean before spending
    hours on the route.
- **Try the obvious layer rule before believing it.** "Keep the long lines on one inner layer so the other is free
  to cross them" made the pairs four times worse here, because one layer could not take them side by side. Twenty
  minutes of diagnostic showed it; the full route would have taken three hours to. (CostasLink-FMC, 2026-11-27)
- **Run DRC on the routed board while nets are still in pieces.** With one net left, DRC found a short, four
  clearance errors, a pair of overlapping drills and three unjoined ground islands, none to do with that net. (CostasLink-FMC, 2026-11-27)
- **Make a long route resumable before the second one.** With the saved board read back (planned copper laid
  again, every other net's routes taken from the file), trying a change to the rip-up pass on the one net left took
  six minutes instead of two hours. (CostasLink-FMC, 2026-11-27)
  - It is for the same placement. I also resumed onto a placement with 57 parts moved: the fan-out's vias moved
    with them, 126 nets had to be routed again on a full board, and the result had 22 shorts. A changed placement
    gets a full route; for a resume onto one made all the same, see "When a route is resumed onto a changed
    placement, anything kept from the file must be checked against the new planned copper, the buses too".
  - Take from the file every net the first run could have moved. I kept the buses as the planned stage lays them;
    the first run's rip-up had moved one, and the resumed board had 85 shorts. DRC on the resumed board, unchanged,
    is the test that the resume is faithful: run it before trusting anything built on it.
- **When a route is resumed onto a changed placement, anything kept from the file must be checked against the new
  planned copper, the buses too.** A bus put back where a moved part's pad had been ran across eight new ground
  vias. And each resume re-added trimmed copies of planned stubs until the copies were recognised as copies.
  ("Make a long route resumable before the second one" gives a changed placement a full route; this is for a
  resume made anyway.) (CostasLink-FMC, 2026-11-27)
  The same after a change of a footprint or of planned copper: route the nets round it again before looking for other causes. (a private radio project, 2026-12-30)
