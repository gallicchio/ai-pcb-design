# Planned copper

Copper the generator lays by plan before the router runs: pairs, supply trunks, halos, and joins KiCad will recognise.

## Planned copper and the router

- **A load switch's ON pin sits between VIN and VBIAS** (TPS22975 and its kind, WSON pins 1-4: VIN, VIN,
  ON, VBIAS). Pour VIN and route VBIAS on the same face and ON is boxed in. Plan ON's escape (a via south
  of the pin, with the capacitor below moved) before drawing the pour.
- **Plan the copper.** On GPiBridge the maze router was left only the ground vias:
  every other connection, down to each decoupling capacitor's 1 mm stub, is written as
  coordinates computed from the pads. The router's versions wandered (VBUS through
  three layers, a UART line along the board edge); the planned ones look like a person
  drew them and are no more work to write than the fixes they replaced.
  Ten parallel lines between two chips, too, were quicker planned than routed: one table of via places and one function. (a private radio project,
  2026-12-30)
- **Freeze a trial route only in the state it will be laid in, rails included** (DroneChirp-TXR RC3, 2026-12-02).
  Stubborn nets were each routed alone on the planned board, before the supplies were routed, and frozen as planned
  rows; two coupled clock pairs were planned as lanes the same way. Every row then laid with "0 refused", yet four
  supplies that a plain campaign had always joined were now walled in. One example: a clock lane hugged a heater
  resistor's pad and shut in the link the router had always run from it. Counting refused rows can't show this. The
  plan test must also check that every rail is whole at the rails stage, against the last build that joined them.
  The cure has three parts:
  - freeze that build's rail copper as rows laid before the lanes;
  - where a lane and a rail must cross, take the rail off the lane's face (two vias in the pad, filled and capped,
    and an inner layer under the lane);
  - re-trial the nets the new rows refuse at the stage they will be laid in (after the rails, if the rails must come
    first).
  The rails stage was seed-independent (the order's jitter started after it), so one trial run there stood for
  every seed.
- **A pad walled in by planned copper: give it its via after the lanes, by the exact test** (DroneChirp-TXR RC3,
  2026-12-08). Routing the walled nets before the planned lanes, or dropping their vias before them, cut a lane's
  corridor where it had only one channel (a sampler's VT pins sat over it): the lane search then had no path at all
  ("0 steps") and two lanes were refused. Lay the lanes first, then a ring of candidate via spots round each walled
  pad, nearest first. The router's grid bans via spots conservatively round fine-pitch pads; where the grid says no,
  test the one spot that geometry allows with the exact clearance check and lay it as planned copper (a 0.45 mm via
  half on a QFN pad's outer end fitted 0.2 mm clear of a pair, a leg, a neighbour's B.Cu pad and an inner run).
- **A planned row can shut a rail's regulator in** (DroneChirp-TXR RC3, 2026-12-09). Two signal rows frozen for a
  connector (one from a local-stage trial, one crossing it by an In3 hop) enclosed a PLL rail's shunt on B.Cu and In2;
  the rail router, trying its widest track first, found a 0.8 mm path only the long way round (175 mm against 110) and
  the rail's DC drop went from 0.92 % to 1.10 % of a 1 % budget. After any new planned rows, run the planned-board DC
  gate before a campaign; when a rail fails, route it as a trial before the rows that shut it in, freeze it, and
  re-trial those rows round it. Freeze only the stretch that was shut in: the whole rail routed early (before the chips'
  local nets) moved them, and 19 later rows were refused.
- **When the same nets fail whatever the router does, the wall was laid before the
  router ran** (CostasLink Response 15). Build the planned stage alone and look at it
  as the router receives it. A cleanup pass that removes dangling copper must not run
  on that view: every fan-out via dangles before routing, and the tidied view showed
  nothing round the chip that was walled in.
  A keep-out drawn for a decoration can be that wall: the square for the layer numbers lay over two pins of a chip, and only the router noticed. (a
  private radio project, 2026-12-30)
- **Lay an RF chain's lines straight, pad to pad, before any search**, where two pads of the net share an axis and the
  run keeps the class's clearance by exact geometry. The search had failed on an 8 mm run through a clear corridor
  and its fallback laid it at 0.15 mm. (CostasLink-FMC, 2026-11-26)
- **Tie a small chip's two same-net pins before any via is placed** (an LDO's enable to its input across the ground
  pin): under the body, else round the outside. Left to the router, the ground pin's via outside the row and a back
  capacitor's via under the body walled the enable in. (CostasLink-FMC, 2026-11-26)
- **A late block can break the board somewhere else.**  Adding CostasLink's detectors moved the router's
  power tracks beside a regulator 60 mm away and cut its ground pin's pour off.  Re-run the whole DRC
  after any addition, and try a few route seeds side by side rather than nudging parts.
- **A step that removes "unused" copper needs a bound and a test of its own.** One removed a whole planned line,
  segment by segment, because its test for "this end is held" allowed 0.02 mm; mended, it ran for ever, cutting a
  tail back to a point that was already its end. Bound every such loop, and print what the first rounds remove. (GPiBridge rev B, 2026-11-21)
- **A finished router run on a nearly final netlist is the picture to route by hand from.** Stop a run whose netlist
  or placement is stale (by its task, never a pattern). But let the last one finish, and read its unrouted list and
  its layers side by side before changing anything. (DroneChirp-TXR, 2026-11-22)
- **A walk through a trap must take the part in line.** routes.walk chose, among parallel parts, the one whose far end
  was nearest the stop. For the high band's last trap that was the inductor beside the line, so the planned line ran
  15 mm on a slant. Prefer the parallel part whose near pad is closest to the pad the walk stands on. (DroneChirp-TXR, 2026-11-22)
- **A vendored router has inputs that are not in its signature.** DroneChirp's router finds a net's pads through
  `R.pads.xy`; without it the short-hop pass reported "0 joined of 0" and every net's span was zero, so the nets
  were routed in no order. A count of zero in a pass that should find hundreds is a fault, not a result. The
  same night the fan-out pass reported "0 pins given a via": its "is this an exposed pad?" test compared
  pcbnew's pad size, in nanometres, with 1.4 mm, so every pin looked like a paddle. Convert with `pcbnew.ToMM`
  at the boundary, and print every pass's count. (CostasLink-FMC, 2026-11-25)
- **Lay a frozen net while every other pin still holds its escape lane.** Latency nets laid first and frozen, after the
  lanes had been lifted, ran across neighbouring pins' only exits. And lift a net's *own* lanes before routing it: a
  lane is an item of its net, a route laid while it stands ends on the lane instead of the pad, and comes apart when
  the lane goes (47 of 88). (CostasLink-FMC, 2026-11-27)
- **A net laid first can wall in its own sibling.** The line from one pin of a pair turned across the next pin's exit
  0.07 mm from its pad. When a frozen net fails, take up the frozen nets that bound its pocket, lay it first, then them. (CostasLink-FMC, 2026-11-27)
- **Check the list of "critical" nets against the schematic, net by net.** A pattern meant for a detector's input
  nets also matched its threshold dividers (a DAC's level through 10 k and 15 k: DC). Laid first and frozen with the
  latency nets, eight DC nets walled in a rail pad. A class that buys priority is checked like a netlist. (CostasLink-FMC, 2026-11-27)

## Planned differential pairs

- **Give a differential pair's second leg a corridor wide enough for its own via beside the first leg's,** and a funnel
  from each of its pieces back to the partner. A loopback pair whose far ends sat 9 mm apart, at two DC blocks, could
  never be reached by the old corridor. (DroneChirp, 2026-11-26)
- **When a coupled pair can't be laid, rip the nearest coupled pair, lay the failed one, then relay the ripped one.**
  On the pod this, plus a fixed pair order (loops, clock, TX, then RX1 before RX0), took the board from 4 to 9 of 10
  pairs coupled. (DroneChirp, 2026-11-26)
  - Refuse any coupled route that runs back over itself: one did, and gave 23 P/N shorts on a single lane.
  - Let skew tuning meander a coupled leg (one clock pair went from +19.7 to -0.9 ps).
- **The two legs of a pair are laid together, and a gate measures them.** Sixteen legs laid one at a time ran up
  to 13 mm apart and three pairs of eight came out 70 to 81 ps different; an FPGA's delay taps move a pair whole, so
  nothing downstream takes that out. (CostasLink-FMC, 2026-11-27)
  - Lay the second leg along the first (a corridor round the first leg's copper, steps outside it three times the
    cost); that alone left pairs 100 ps apart where the *first* leg had gone the long way round, so then take up the
    longer leg and lay it again along the shorter.
  - **Put a pair's two series resistors at the same place on opposite faces.** The legs then end together; side by
    side in one row, with the + block on one side of the chip and the - block on the other, the leg that reaches its
    block first is shorter by the blocks' distance.
  - `tools/pair_skew.py`: each pair's two legs, in the release run.
  - A comparator with OUT+ and OUT- at the ends of opposite sides gives its pair 2 to 5 mm of difference whichever
    way it stands in a column; it is a fixed offset of that comparator. Do not pay for it with length on the short leg.
- **Lay the legs pair by pair, not all the first legs and then the second.** In order of length the sixteen legs'
  first eight went down as a bundle at the closest spacing; each second leg found its partner's sides taken, ran
  under it on the other inner layer and came up wherever that was blocked: 7 to 11 vias a leg. (CostasLink-FMC, 2026-11-27)
- **A bus that changes pitch on a diagonal: step each track after its neighbour.** Eight pairs at 0.75 mm pitch all
  starting their 45 degree step at one x are 0.53 mm apart on the diagonal (pitch over root two): 0.08 mm of copper
  to copper. Each steps 0.41 of the pitch later than its outer neighbour and the spacing holds. (CostasLink-FMC, 2026-11-27)
- **A pair that turns a corner: the inside leg is shorter by about the sum of the two ends' pitches** (two 45
  degree bends at pitch p: 0.83 p; a quarter turn from capacitors 1.14 mm apart to pins 0.5 mm apart: 1.48 mm, 9 ps,
  18 degrees at 5.8 GHz between an LO's legs). The router lays each leg the short way. Legs that are not coupled
  lines still need their lengths checked: the pair check now measures both LOs. (CostasLink-FMC, 2026-11-27)
- **Lay every differential pair as planned copper, and plan the pairs as a set** (CostasLink-FMC D+2, 2026-12-16).
  The generator laid only the latency path's pairs as pairs. Five slower LVDS inputs added later fell to the router,
  which laid their legs one by one: 0 % coupled, 1 to 9 mm apart, one leg 31 mm beside a clock. Plan each pair's
  centre line on the board as it stands before any fan-out, and lay both legs as offsets of it.
  - On one layer pairs cannot cross. Their connector pads must run in the same order as their sources, or a pair
    goes round its neighbour's source; here two FMC pairs were swapped.
  - Count the pairs each narrow place must pass. Here only two of three fitted, so the middle one went to the
    stack's mirror layer, which gives the same 100 ohm with the same geometry.
  - Plan the outer pair first, and keep free the ends of the pairs not yet planned.
  - Hold the vias still to come, such as the connector's ground pads', at the clearance the step that lays them will
    judge. Here the pairs' 0.25 mm guard, meant against signals, made the grid refuse five ground vias beside them.
    The ground vias are now judged by exact geometry at 0.13 mm, and the planner holds them at that.
- **A pair's two legs come out equal when every corner has the same angle** (same day). Offsetting a centre line
  by h, a corner of angle a makes the inner leg 2h tan(a/2) shorter. A pair that leaves and arrives on the same
  heading turns left as much as it turns right, so with all corners at 45 degrees the differences cancel. A search
  that mixed 45 and 90 degree corners left the legs 0.03 to 0.1 mm apart. (CostasLink-FMC D+2, 2026-12-16)
  Where the ends themselves differ, compute the bumps from the two lengths and do not draw them: a script that finds the height at which both legs are
  equal needs no second thought when a corner moves. Four long pairs had been 1.3 to 4.6 mm apart because of a plug's staggered pins; the module's
  data sheet allows 0.15, and the check had allowed 1.0. (a private radio project, 2026-12-30)
- **In a grid search with a minimum run between corners, make the turn and the run one move** (same day). With
  the run length kept as a count in the state, a cell reached cheaply just after a turn shut out a dearer arrival
  that was already straight. No path reached the goal on the required heading, though the cells beside it were free. (CostasLink-FMC D+2, 2026-12-16)
- **Grade a soft keep-out by depth, not at a flat cost** (same day). Chips' fan-out bands cost 10x a step. A pair
  then went 17 mm round rather than graze the edge of an I/O expander's band. Cost 1x at the band's edge rising to
  10x 0.6 mm in keeps a pair off the pads but lets it skim the edge. (CostasLink-FMC D+2, 2026-12-16)
- **Two planned pairs stacked on two inner layers make a wall no via crosses** (same day). Two input pairs ran one
  above the other on In2 and In5 for 10 mm, along a line between two I/O expanders. Every net between the chips had
  to cross that line on an outer layer, and one was left in pieces: its pocket on the top was closed, and a chip on
  the back took the rest. The repair moved a ground via into its own pad to make room. When planning pairs, keep
  stacked runs out of the gaps between chips that talk to each other. Better still, offset them, so that a via line
  stays open. (CostasLink-FMC D+2, 2026-12-16)
- **Lay the long pairs by plan before the BGA's fan-out tool runs, and keep their balls out of it.** The fan-out tool left pairs' stubs 0.12 mm apart, under the router's
  own 0.127 mm, so the router skipped those pairs without failing; others ended 6 mm apart. A search for each pair's middle line on a 0.2 mm grid, round every via and back-side pad, one pair
  after the other from the outermost, laid six pairs of 70 to 100 mm in a second, where the router had failed one after 5 minutes. Read "0/0 routed" as a failure.
  (ECP5-white-rabbit, 2026-12-24)
- **A fly-by pair past chips whose P and N pins lie side by side needs a second layer.** On one layer the far leg has to cross the near one at every chip. Run the pair on
  the other side of the board and bring up P's vias on one side of it and N's on the other. (ECP5-white-rabbit, a 250 MHz clock past three flip-flops, 2026-12-24)
- **Run the design-rule check on the planned copper alone, before the router.** It found 14 faults that the router would have worked round for an hour:
  the lane search knew the vias and not the capacitors on the back, and a clock's leg went through a capacitor's ground pad. (ECP5-white-rabbit, 2026-12-24)
  Run the finished board's own checks on it as well: of 200 findings on one first run 150 were the checks' misunderstandings and the rest real, and
  both kinds are cheaper before the router runs. And leave "unconnected" on. One such check had thrown the list of open nets away as "expected", and
  with it a line that no router was meant to lay: a filter bank's link stood 8 mm from its line, because one replaced name did not match. (a private
  radio project, 2026-12-30)

## Supply trunks and supply-pin vias

- **A grounded pin too narrow for a via gets a stub and a via of its own in the plan: the fill is no connection once
  other nets' pours surround the chip** (ECP5-white-rabbit, 2026-12-24). A TPS2121's ground pin and its two inputs
  strapped to ground are 0.2 mm pads between 3 A pours. The via-in-pad pass skipped them as too narrow, the ground fill
  could not reach them, and "unconnected: GND 3" stood in the DRC for hours beside the router's faults, taken for more
  of the same. Read every unconnected item by its pad's name before blaming the router.

- **Measure what the rails cost the router.** Laid as searched tracks they were 27 % of the routed length and 35 % of
  its area. Lay the buses first, wide, on the power layer, before the fan-out vias; and keep them out from under every
  fine-pitch chip's fan-out band while they are laid, because a via is a through via (straight buses took 37 pins'
  via places). (CostasLink-FMC, 2026-11-26)
- **A keep-out on one layer moves the copper to the next.** Buses kept out from under chips on the supplies' layer
  crossed under them on the signal layer below; that closed, on the back. A through via is blocked by copper on any
  layer: keep such copper out on all of them, with a window round each of its own pads. (CostasLink-FMC, 2026-11-27)
- **A via at every supply pad of a passive, planned.** A rail goes down to its layer in any case; a pad left to the
  router leaves on its own face or not at all (a divider's -2.5 V pad on the back, enclosed by the lines around it). (CostasLink-FMC, 2026-11-27)
- **Order the planned copper so that nothing laid "anywhere it fits" comes before the things that fit in one place
  only.** The buses' last pass (faces open, for a pad no kept-out path reaches) ran before the chips' fan-out and
  went under a synthesizer, across the only places its pins' vias could go. Trunks first, then the pins' vias, then
  whatever of a bus is still loose. (CostasLink-FMC, 2026-11-27)
- **A chip in a tight column whose rail fails at the far end: look for supply pins with no via** (same day). Nine
  comparators 3.1 mm apart left 1.2 mm between chips for one chip's ground pins and the next chip's supply pins, and
  no supply pin got a via. The rail ran chip to chip on the top and round four layers, 275 mOhm. With filled vias,
  a via in each supply pad (1.0 mm from the threshold's via in pin 5; the pin between them has no room) takes it to
  the supply layer. (CostasLink-FMC D+2, 2026-12-16)
- **Give a long rail its trunk on the supply layer before the negotiated routing, and hold it** (same day). Two
  routes of the same board differed only in planned signal copper, and in the second the negotiation left two analog
  rails with nothing on the supply layer: 0.2 mm on the signal layers, six pins over the resistance gate. Added
  after routing, a feeder found the layer full of pours. Laying the trunks after the fan-out and holding them took
  the pieces from 25 to 4. Three things were needed (CostasLink-FMC D+2, 2026-12-16):
  - each chip pin of the rail its own via (SOT-23 and SOT-89 get none from a fine-pitch fan-out);
  - joining nearest first, the next piece as the root when the largest is shut in;
  - a hop to another layer where a bus on the supply layer is in the way.
- **A trunk's fan-out vias take the places other nets leave crowded pins by** (2026-12-16). With the trunks, the
  rails' resistance dropped by half, but six nets were left in pieces against one. Three of them could not leave
  their pins: a fan-out via took the one via place by an expander pin, and a 0.5 mm trunk ran under a QFN's pins, so
  no via fitted by them. The fan-out also laid 0.3 mm stubs 0.075 mm from vias. Put a fan-out via in the pin's own
  pad where the other side allows (the vias are filled). Skip a pin whose pocket has only one via place. Keep a
  trunk out from under a fine-pitch chip's pins. Lay each stub at the width its clearance was tested at. (CostasLink-FMC D+2, 2026-12-16)
- **Lay a BGA's small analogue supplies by plan; the maze router cannot start from a via that already stands in a
  ball.** Five supplies of an ECP5 (2 to 6 balls each, a bead and three capacitors) failed in every edge of a 20
  minute stage, with the inner signal layer empty between the ball rows. By hand they took one track per column on
  that layer and no crossing: write the ball vias' coordinates out by row, give each supply a column between two rows
  of vias, 0.15 to 0.2 mm wide, and solve the drops. (ECP5-white-rabbit, 2026-12-24)
- **The ground vias on a grid come after the routes, and so do the ground vias beside a fast pair's change of layer.**
  Placed with the planned copper, the grid shorted ten kept tracks, because the router's board had been without them.
  After the routes both are a search for a free spot. (ECP5-white-rabbit, 2026-12-24)
- **Leave the capacitors of a supply pin a window of n x 0.30 + 0.15 mm for n escape tracks** of 0.15 mm with 0.15 mm of space. Placed by eye, the
  window came out 0.05 mm short. (a private radio project, 2026-12-30)
- **Lay a wide supply track by hand, locked, before the router runs.** Afterwards the router's vias stand in the pour, and a neck of 0.2 mm carries
  the ampere. To find a neck, open the copper's shape: shrink it by w/2, grow it by w/2, and compare the pieces. (a private radio project, 2026-12-30)

## Keep-apart halos for sensitive nets

- **Size a via ban near an inner-layer RF line by what the via does to its reference plane.** (DroneChirp, 2026-11-26)
  - With unused inner pads removed, a non-ground via cuts an inner ground fill only by its drill radius plus the
    clearance: 0.275-0.375 mm here.
  - So the ban is the reference check's reach (0.77 mm) plus that knockout: 1.045-1.17 mm by via class, not a flat
    1.2 mm.
  - **Ground vias join the fill and need no ban.** Banning them had starved the return vias that the same RF lines
    needed.
- **Fast vias that get antipads need a wider ban** from other nets' inner RF lines: 1.39 mm for a 0.6 mm hole, so the
  hole never has to shrink (`guide/fast-digital/`). (DroneChirp, 2026-11-26)
- **Give a sensitive receive input a keep-out that the router obeys.** (DroneChirp, 2026-11-26)
  - A 3.75 Gb/s transceiver lane was routed as two uncoupled legs. One passed 1.4 mm from a GNSS jack's pin, and the
    other crossed the jack-to-filter line on the same layer.
  - That left 48 dB of isolation at L1 against 59 dB required. DRC, net and pair checks all passed it; only an EM run
    of the routed copper found it.
  - The rule now:
    - keep fast lines 3 mm from the input line and 5 mm from the jack;
    - cross only on an inner layer under a solid plane, at a steep angle, with the vias outside the shield can;
    - route every lane as a coupled pair.
  - Check it with a geometric checker (`launch_check --gnss-keepout`) before spending an EM run on the board.
- **A fix for one coupling path can close another's corridor.** Moving the GNSS input onto the top layer for
  self-isolation widened that line's outer-layer keep-out band by 2.85 mm. The lane corridor at the connector shrank
  from 10.5 to 4.8 mm, and a transceiver pair could no longer route coupled. (DroneChirp, 2026-11-26)
  - The resolution kept the input on an inner layer up to the can wall, and met the self-isolation rule by
    separation instead (the two unfenced inner legs 20 mm apart, against the 15 mm needed).
  - Check each keep-out change against the routing corridors before adopting it.
- **A keep-apart rule the router obeys, the via planner must obey too** (same day). The halo between the
  loop-filter nodes and the nets with edges was given to the router only. The fan-out and pad vias are planned
  before any routing, by an exact-geometry clearance test that knew the nets' classes but not the halo. So an I2C
  expander's SCL via and a filter resistor's charge-pump via were planned 0.6 mm apart. The router, keeping them
  1.05 mm apart, then found each net walled in by the other's via, and both were left in pieces. Every rule that
  keeps two nets apart belongs in one place that the planner and the router both consult. (CostasLink-FMC, 2026-12-09)
- **...and it must cover the sensitive net's pads, in the router and in the check** (same day, the next route).
  The halo inflated only tracks and vias. A filter resistor's charge-pump pads have no track until that net is
  routed, so the I2C clock, routed first, ran 0.17 mm along them. The charge-pump net, routed after it, found its pads
  walled in by the clock's halo. The pickup check sampled tracks only and could not see it either; counting pads and
  vias, it read 0.64 degrees of LO phase per clock edge. The real cause was placement: an I2C expander's pins
  1.25 mm from the filter's pads, so that no escape from those pins could keep 1 mm. Moving it 1.5 mm cost a TCXO
  and a switch a millimetre each; a planning-only run (minutes) found the one courtyard overlap before the long route. (CostasLink-FMC, 2026-12-09)
- **Give the sensitive net its place before anything that must keep off it is planned, and class the aggressors by
  what they do** (2026-12-10, the two routes after). Routed in span order, the 12 mm charge-pump net came after an SPI
  line had been laid under its filter on an inner layer, and the halo then left no place for its via. Routing the
  loop nodes straight after the rails did not help: the chips' fan-out vias and the reference clock, laid and frozen
  before any routing, already stood within 1 mm of every place beside the filter pads. With a keep-apart rule both
  ways, whoever is laid first wins, so the sensitive net's own via is now planned before the chips' fan-out; a
  planning-only run showed it took its place and the clock went round. The same route walled in a carrier trim at
  its resistor, passed by the charge-pump track: a DAC's held level moves only when written, so it is no aggressor,
  and classing every non-analog net as "edges" made four 30 mm runs cross the synthesizer 1 mm clear for nothing. And
  a halo that covers pads must leave a little room round the routed net's own pads, so that the net can always leave
  them. (CostasLink-FMC, 2026-12-10)

## Joins that KiCad recognises

- **A planned via and its join must stand or fall together** (DroneChirp-TXR RC3, 2026-12-09). A ground pad's planned
  via was refused (a neighbour's pins were in the way), but its 0.25 mm join was laid anyway, as a separate item. It
  was left as a dangling stub, the pad stayed apart from ground, and the clean-up later took the stub away. Lay the via
  first, and lay its join only if the via stands.
- **Search for a ground pad's path to ground, not only for a via spot beside it** (same day). Four ground pads were
  apart from the main ground in every seed of two campaigns, and a search for a via spot within 2.6 mm of each found
  none. A shortest-path search for a 0.25 mm track on the pad's own layer to any existing ground via, 0.2 mm from every
  other net (`tools/rc3/gnd_join.py`), found paths of 0.5-2.6 mm for three of them. They are now planned rows. The
  fourth, a regulator's input capacitor, was walled in on every layer: by a planned enable line on its face, a 1 mm
  heater track over it, a 1 mm trunk under it and a lane that bans vias beside it, with no free spot for the part
  nearer than 0.19 mm to its neighbours' pads. That takes a planned row moved, decided before the rows are laid. Run
  the path search on the planned board before each campaign, and treat a pad with no path as a placement fault. (DroneChirp-TXR RC3, 2026-12-09)
- **A planned feed must join its pour or its via with real overlap, not edge to edge** (DroneChirp-TXR RC3,
  2026-12-10).
  - The heater bus's 1.0 mm F.Cu feed ended with its edge exactly on the top edge of the small pour that holds its
    two trunk vias. KiCad counts edge-to-edge copper as unconnected, even on the plan's own board after a refill.
  - The tidy pass that follows routing tests a track end against the fill with a real-overlap margin, so it trimmed
    the feed back as a dangling stub. The trunk via then went as unused.
  - All six seeds of the campaign left the net in pieces at that spot. Boards on the older plan had closed it only
    because the router happened to add a join.
  - End every planned track on a via or a pad, or carry it well into the pour. Run KiCad's own connectivity on the
    refilled plan test, not only the router's grid count.
- **A via on a slot bridge may join nothing** (DroneChirp-TXR RC3, 2026-12-10). Where the cold slot's bridges carry
  only In1's ground, the edge-stitch step's ground vias there touched one layer: KiCad's via_dangling, and they counted
  as edge stitches they were not. Test that a stitch via lands in ground fill on at least two layers. A final DRC
  clean-up (delete what KiCad calls dangling, one dead branch a round) catches what the steps leave.
  Nor may a via "to the plane": ask whether the plane is there. A patch of ground had been drawn into the 3.3 V layer under fast pairs, and a script
  had set a resistor's 3.3 V via in the last 0.6 mm of that patch, on a piece of copper of 0.3 mm2 with nothing else on it. The router took "has a
  via, and the net has a plane" for joined; only KiCad's list of open connections on the poured board said it. Ask at each such via which area wins
  there by priority. (KiCad 10.0.7; a private radio project, 2026-12-30)
- **A planned row must end exactly on its via's centre** (DroneChirp-TXR RC3, 2026-12-11). Vias with
  remove_unused_layers get a pad only on the layers where copper touches them. An In2 row that ended 0.2 mm off the
  via's centre got no In2 pad there, and KiCad saw the net in three pieces, though the router called it joined. Snap
  every row end to the via's centre, and check pieces with KiCad's connectivity after a refill.
- **A planned row is joined only at an anchor KiCad recognises** (DroneChirp-TXR RC3 revision 10, 2026-12-13/15).
  - The router joins copper by geometric overlap. KiCad joins only at pad centres, via centres and track ends.
  - So a row that grazes another row, or ends beside a via, is joined for the router and open for KiCad. One case was a
    +2V5_CML via overlapping a planned row by 0.0015 mm².
  - Gate: KiCad's own unconnected-items count on the rail nets, run with the project's rules.
- **A tie to a generator's via needs its own via** (same board). The generator keeps early rows clear of its paddle
  vias by moving the vias, so a ground tie that ended on one ended on nothing. (DroneChirp-TXR RC3, 2026-12-15)
- **A net can pass DRC whole and be held together by two shapes' edges.** KiCad calls two shapes of one net
  connected if they overlap at all; a grid router calls a track joined to a pad when they share a cell. On this
  board the transmit synthesizer's whole supply reached it through a track that ran past an inductor's pad with
  0.035 mm of copper in common, and both of the modulator's baseband nodes hung on 0.040 mm. Found only because a
  second tool that walks centre lines (the rails' resistance) called the synthesizer unreached while DRC had
  nothing unconnected: when two tools disagree about whether a net is whole, find out why before believing either.
  The check (`tools/thin_joins.py`): put each net together again counting only joins at least 0.05 mm deep; weld
  the ones a net depends on with a track across them. (CostasLink-FMC, 2026-11-27)
  Two overlapping zones of one net are such a case: KiCad fills them to a common edge without width. Its only sign was a "copper sliver" with no place given. Unite the
  outlines before making the zones. (DroneSAR-D, 2026-12-25)
- **A pour copied from a reference design needs that design's land patterns as well.** Raspberry Pi's switching-node pour
  for the RP2350 passes between the pads of two 0402 capacitors whose lands are wider apart than the usual ones. With
  the library's own 0402 the gap was too narrow, KiCad filled the pour in two pieces, and the router joined them with
  0.15 mm tracks and two vias: no unconnected item, and the regulator's worst layout. For every copied pour check that
  its fill alone, without tracks and vias, joins the pads it is for. (BenchPower, layout review, 2026-12-23)
  And read the drills of every footprint, by a script: stock footprints with `_ThermalVias` and makers' land drawings carry holes of 0.20 to 0.25 mm,
  below the 0.30 mm of a standard offer. (a private radio project, 2026-12-30)
- **Copied regulator copper on a two-layer board says nothing about the inner layers of yours.** The RP2350's data sheet (6.3.8.1, figure 27)
  asks for the next layer to be cut away under the VREG_LX node on four layers or more. Raspberry Pi's minimal board has two, so
  every board made from its copper lacks the cutout, and no check says so. A rule area on that layer, the node's outline and 0.1 mm,
  clear of the ground vias beside it. (EGGdy Currents, outside review, 2026-12-24, `gen/routes.py`)
- **A new supply line on a plane's layer cuts the plane.** A 0.8 mm line through the 5 V plane left two LED pads on an island in one routing
  variant after another, though the router counted every net whole: it takes a plane for granted. Judge variants by DRC, not by the router's count.
  (EGGdy Currents, 2026-12-24)
- **Keep every via that is not ground 0.5 mm from a land that is soldered by hand.** Five signal vias stood 0.17 to 0.28 mm from the lands of shield frames, under solder mask alone, and every rule of KiCad's passed them: a frame is
  soldered with a big iron and much solder, and a bridge shorts a clock or a serial line to ground under a lid. Tell the router, and let a gate measure it with a planted via. (DroneSAR head, `tools/rf_gates.py`, "by hand", 2026-12-29)
- **Bind a keep-out round an opened ground to signals and rails, not to ground vias.** In2 has to be whole where In1 is open under an RF pad. The keep-out, drawn wide enough to hold a track off, also pushed ground vias away from stretches
  that had been solved with them, and the solves were void. It is lifted now before the ground vias are laid. (DroneSAR head, `signals_only` in `gen/copper.py`, 2026-12-29)
