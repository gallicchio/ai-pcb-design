# Stack-up, pours, fan-out and tracks

The copper a board needs before any router runs: layers, planes and pours, the escape from fine-pitch parts, vias in pads, and pin order.

## Stack-up, ground and layout basics

- **Ground.** Keep an unbroken ground reference under every fast signal, and **ground,
  never a supply plane, under every RF and accurate analog signal** (`guide/rf/`, `guide/analog/`). A layer change
  gets a ground via within about 1.5 mm. Keep analog and digital apart physically, and
  keep switch nodes small (ECP5 P2).
  - **A reference layout copied to another stack-up brings its cut-outs along.** The RP2350's guide voids the layer under the core
    regulator's switch node (VREG_LX, figure 27). A block copied from a four-layer board to six layers had lost it, and the plane was nearer
    than before. List the voids of the maker's layout and check each on your layers. (BenchRF, found by an outside reviewer, 2026-12-23)
- **Stack-up and layer assignment** (Rosenberg). Choose the stack-up before routing, from
  the fab's own table, because impedances and via inductances follow from its
  thicknesses (JLCPCB's JLC04161H-7628: 0.21 mm from L1 to L2; inner copper 0.5 oz
  unless 1 oz or 2 oz is ordered).
  - **2 layers:** top = parts, signals and supplies; bottom = ground plane, with as few
    traces as possible, each short.
  - **4 layers, parts on top:** L1 parts and signals; **L2 solid ground with nothing but
    via holes in it: no traces**; L3 supplies and leftover routing, the rest filled with
    ground stitched to L2; L4 the same as L3.  So an RF or accurate analog trace on L4 sees
    L3: ground fill there under it, not a supply island (`guide/rf/`, `guide/analog/`).
  - **4 layers, parts on both sides:** L1 and L4 parts, signals and supplies; L2 ground;
    L3 supplies.
  - **Why the ground goes on L2:** a via's inductance grows faster than its length.
    Rosenberg's curve: about 45 pH for the 0.38 mm from L1 to L2 of a typical 4-layer
    board, about 500 pH through 1.6 mm, eleven times as much. On 2 layers there is no
    choice, which is the main reason 4 layers ground better.
- **Layout order** (Rosenberg):
  1. pour the ground plane (and any power plane);
  2. the critical lines: high-dynamic-range analog inputs, RF, crystals, reset, short and
     with ground on both sides;
  3. the high-current supply paths, wide and short;
  4. each block's own routing;
  5. the connections between blocks;
  6. whatever is left.
- **Each ground pad gets its own via,** at the pad (Rosenberg: "I cannot stress enough how
  important this is"), and each power-plane connection likewise, beside its decoupling
  capacitor. A shared via is shared inductance, which couples the parts that share it.
  On 2 layers, make that via the pad's only path to ground: a second path through
  top-layer copper closes a loop that picks up and couples.
- **No floating copper** (Rosenberg): an island connected to nothing is a resonator at
  RF and an antenna everywhere. Remove it or stitch it to ground.
- **Copper balance** (Rosenberg): about the same copper on every layer, over the whole
  board. A region bare on every layer laminates badly and warps the board. Fill unused
  area with ground on every layer and stitch the layers together; it also spreads heat.
- **Vias as large as the room allows:** small drills are less reliable and more
  inductive. Keep the smallest for fine-pitch fan-out (Rosenberg).
- **Clean traces.** No zig-zags, loops or detours around a part's own pins. If a resistor
  is in the way of its own trace, rotate the resistor (ECP5 P11).
- **No vias in holes.** Keep vias out of through-hole drills, including the routing
  net's own. GPSDO shipped a via drilled inside a header pin (GPSDO r28 #2).
- **JLCPCB's 8-layer stack-ups can be read: search before calling something unavailable.** I told Jason the 8-layer
  tables were not published and left the board on six layers; so had the other board's notes that morning. He did not
  believe it, and one web search found them: JLCPCB's impedance page has only the 4- and 6-layer tables as text, the
  8-layer ones are served by its calculator, and a public project (github.com/kornilovvp/jlcpcb-altium-stackup, `data/`)
  keeps that calculator's answer for every 8-layer 1.6 mm template, each summing to its stated total. (CostasLink-FMC, 2026-11-26)
  - **JLC08161H-7628** (1.6028 mm): 1 oz / 7628 0.2104 / 0.5 oz / core 0.2 / 0.5 oz / 7628 0.2104 / 0.5 oz / core 0.2 /
    0.5 oz / 7628 0.2104 / 0.5 oz / core 0.2 / 0.5 oz / 7628 0.2104 / 1 oz. **The same 0.2104 mm of 7628 under the top
    copper as JLC06161H-7628**, so a six-layer board's 50 ohm widths and top-layer models carry over; only a launch
    that voids the inner layers needs solving again. It carries a surcharge; JLCPCB's default 8-layer template
    (JLC08161H-2116) has 0.1164 mm of 2116 under the top instead.
  - Having tried the maker's pages and one refused request is not having looked. Search first; say what was tried, not
    "it can't be read".
  - A third party's copy is confirmed against the fab's order page before the order.
  - A layer for the supplies and a ground beside every signal layer: F / GND / signals / GND / supplies / signals /
    GND / B. The router keeps its four signal layers and gets them to itself.
- **JLCPCB's stack-ups for any layer count and thickness can be read from the public query behind its impedance page:** it
  takes the layer count, the thickness and the copper weights, and answers with each stack's name and its layers
  (`stencilLayer`, `stencilPly`, `cuprumThickness`, `insideCuprumThickness`). Six layers at 1.0 mm come with 0.21 mm of glass
  under the top (JLC06101H-7628A) or 0.10 mm (JLC06101H-3313): a 50 ohm line of 0.32 mm or a much thinner one, so choose
  before placing the 5 GHz parts. (RabbitEars, 2026-12-23.)
- **One line width can serve two board makers, so that the maker is chosen after the layout.** 0.35 mm with 0.30 mm to the ground beside it gave
  50.5 and 48.4 ohm on two makers' standard four-layer stacks, whose dielectric constants are 3.6 and 4.4. Solve the line on each stack, and hold
  the design rules to the stricter of the two. (a private radio project, 2026-12-30; computed)
  The same holds for the edge and the thickness: copper 0.3 mm from the edge met one maker's 0.2 mm and not another's 0.381 (15 mil), and 0.8 mm is
  not a standard thickness everywhere (one European pool offers 1.0, 1.55 and 2.4). Read the second maker's page before the long solves. (a private
  radio project, 2026-12-30)

## Pours and plane nets

- **A pour's membership test must use its outline, not its bounding box** (CostasLink, 2026-10-09,
  Response 9).  The router joined a supply via to its In2 pour when the via lay inside the pour's
  bounding box; an L-shaped pour (the +3V3_ANA pour wrapped round the PLL's) has a notch inside that
  box, two vias landed in the notch, the router called them joined, and DRC called them dangling.
  Test the polygon, with a margin from its edges (`routing.inside_margin`), and the two vias went away.
  Its holes as well: one supply's area surrounded others, and without its holes every line inside looked shut in to the router. (a private radio
  project, 2026-12-30)
- **Never route ground, or a rail with a plane or pour, "whole" as a net** (CostasLink,
  2026-10-10, Response 15). It cost 875 mm of top-layer copper nobody needed.
  - What happened: the planned-copper stage gave a fan-out line to every pin of a
    chip, the ground pin of a chip without a paddle included. A pin the fan-out could
    not serve was then routed "whole, while the board round it is still empty". For a
    ground pin, the whole net was GND.
  - It ran before the stage that drops a via beside each ground pad. Every bare ground
    pad on the board was still a piece of its own, and the router joined them all to
    each other with tracks on the top layer: 875 mm in 580 segments. They ran between
    U112's two pin rows and along pin rows.
  - The via stage then found every ground pad already joined and placed no vias. Its
    log said "0 ground vias" in every build of Response 14, and nobody read it.
  - The top layer round the loop block was fenced before the first signal was routed.
    VC's 2 mm hop from U112 pin 7 to its capacitor was walled into 48 cells. Four nets
    failed in every variant tried (eight router orders, a wider rip-up, smaller pours)
    until the planned copper was looked at.
  - The rule: a plane net's pads each get their own short stub and via ("Each ground
    pad gets its own via", above). Any helper that routes the rest of a net skips GND
    and the rails that have a pour.
  - The check, every build: print each plane net's track length per layer after the
    planned stage, and the vias the via stage placed. GND on a signal layer is a few
    hundred stubs of half a millimetre (CostasLink after the fix: 288 mm in 550, and
    173 ground vias). A long run, or zero vias, means something else joined the pads
    first.
- **Count what an inner layer's supply pours leave for the signals.** A pour drawn as a
  routing obstacle closes its layer to every other net. CostasLink's In2 pours covered
  73% of In2; with In1 solid ground, most of the board had two signal layers, one of
  them under the parts. Draw a pour only where its rail's pins need it. The +3V3_DIG
  pour served three slow chips across the whole loop block; shrunk to the comparator
  strip that needs it, and with In2 priced at 3 instead of 6 for signals, the last two
  nets routed. The trials, run side by side on copies of the project: 2 nets in pieces
  with short connections first alone, 1 (only GND, which the fills join) with both.
- **Lands that share a pad number are joined only by copper: plan the web inside a fine-pitch part** (DroneChirp-TXR,
  2026-12-09). A 1.7 x 1.3 mm SAW has seven ground lands, all numbered 2, 0.10 mm apart and from its RF pads. The
  generator tied one land to the ground vias; the router (0.15 mm clearance) and the ground fill (its pad clearance)
  could enter none of the gaps, so ground stayed in pieces at six parts in every seed of three campaigns. Give such a
  part a planned web of thin tracks under the mask, each land to a bar and bar to bar, checked against the part's own
  RF pads, and keep each land's own paste and mask opening.
- **Tie a chip's ground pins in to its exposed pad, under the body** (a short track straight in from the pin, where it
  clears): 133 pins on CostasLink-FMC. Beside an RF pin there is no room for a ground via outward, and the pour cannot
  get between the necks: the demodulator's ground pins next to its RF pins reached no ground at all. (CostasLink-FMC, 2026-11-26)
- **A part with several pads of one number needs copper between them, and the router's own count may not see it**
  (DroneChirp-TXR's B8666, 2026-12-09). The SAW of "Lands that share a pad number are joined only by copper: plan
  the web inside a fine-pitch part"; what this adds is the two counts. Its ground lands sit closer than the router's
  grid and the fill's clearance to the signal pads, so the router reported "GND in pieces" in every campaign for a
  week. KiCad's DRC, meanwhile, found the lands joined by the fill. Ask which count is wrong before chasing it, then
  lay the joins as planned copper in the part's own frame (a 0.15 mm web under the body, checked at the clearance
  rule). Then neither count depends on how the fill happens to flow.
- **A router that cannot see the plane splits will run a fast lane under a supply pour** (DroneChirp-TXR RC3,
  2026-12-10). JLC's in5_split check samples each fast In3 line against the In2 zone outlines. On the rehearsal board it
  found 23 crossings on 8 nets, while RC2.1, routed by the same router, had 0.
  - A plane edit along the line clears most of them: cut the other supply zones out of a corridor along the line and add
    the corridor to the plane under most of its length. Keep an edit only if KiCad's unconnected count does not grow
    (tools/rc3/split_fix.py: 23 -> 6).
  - It cannot clear a lane routed through a pour that holds a net's only In2 link. TX1 ran 15 mm under +3V3, and a GND
    corridor there cut off the part of the pour that joined J1's +3V3 cluster to the rest. It also cannot clear a lane
    crossing a slot bridge on In3: only In1's ground crosses the bridges, and "(no copper)" counts as a plane.
  - Give the router the cost instead: a fast net's In3 step under any supply pour or on a bridge costs several times
    more (gen/routes.split_dear, DRONECHIRP_SPLIT_COST=1). Run the check on the planned board, not only after the finish.
- **Back runs box the ground plane.**  Two −15 V branches plus a +15 V spine plus their
  taps made a closed rectangle on the back with a bypass via inside it; the fill removed
  the island and DRC said "unconnected".  After the fill, test every ground via against the
  plane polygon (`ZONE.HitTestFilledArea`) and fail the build if one is outside; route the
  taps to one side so no loop closes. (PID motor board, 2026-10-24/26)
- **Rails as pours on an inner layer, one polygon per rail.** Two zones of one net that overlap
  fail `zones_intersect`; two that only touch do not connect once each is inset by its minimum
  width.  Draw the rail as one polygon.  A strip of pour narrower than two via clearances is cut
  by the first via of another net that crosses it (the -5 V strip under the Pmod plug was): keep
  rail strips 1.5 mm wide and vias of other nets out of them. (AMOD-P and AMOD-A, 2026-10-25)
- **Choose the Pmod pins so the lines nest; do not route around a fixed pin order.**  On a 2 x 6 plug the lower row's
  lines leave through the gaps between the upper row's pads.  For lanes that never cross, the order of the exits along
  the plug must be the order of the lanes in the gutter, and the lane that turns off first must be the outermost.  Two
  lines shared by two tiles (SCK and MISO for an IMU and an encoder) cannot both branch from one bundle in a gutter
  without a crossing: run all the lines into one tile and let the other tile's lines leave it as a bundle above them.
  Swapping two pins' assignments (AMOD-B's MISO and CS ENC) made the whole bundle planar. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **A chip under a motor routes on the back between the slots.**  Four radial slots leave 45-degree corridors: a back
  line along x + y = c (or x - y = c) clears a slot's end only where c is far enough from the slot's centre line, so
  compute the band of allowed c and give each line its own.  The MT6701's pins went to fine vias under its body, its
  lines on those diagonals; the SOIC turned 180 so its SSI pins faced the tiles they serve. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Holes cut inner-layer pours.**  The +3.3 V strip on L3 ran under the gimbal; its side slots cut it, the middle piece
  (the encoder's supply via) became an island, and DRC reported it only as two missing connections on the front.  After
  placing any slot or cutout, check every via on an inner pour reaches the rest of it; bridge the pour round the holes. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Leave the back's pour a way to a plug's ground pad.**  Lanes on three sides of a Pmod plug's ground pad left it one
  thermal spoke (DRC: starved thermal).  Keep the nearest lane 1 mm off the pad row so the pour passes between them; on
  the fine nets' 0.35 mm pitch the rest of the lanes still fit above. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **A pour that is a net's only path is kept clear by rule, and its islands are listed.** A 3.3 V island under the
  chip was cut three times by lines the router laid across it; once the regulator was not joined to the chip at all,
  and KiCad said so in one line, "missing connection between zone and zone", with no place. Give the router and the
  via fan-out a keep-out over such a pour, and list each pour's islands and what stands in each
  (GPiBridge: `tools/islands.py`). A pocket of ground pour with pads and no via is found the same way. (GPiBridge rev B, 2026-11-21)
- **Redraw the planes when the outline changes.** The supplies' In2 pours were written for the 50 mm board. On the
  80 mm T they covered the centre column, where the pMCU's lines had to run, and none reached channel B. Derive every
  pour polygon from the outline module's constants, and leave a ground-fill channel where the control lines run
  (57 -> 29 nets in pieces). (DroneChirp-TXR, 2026-11-22)
- **A post-route pour pass should cut out a stray piece, not drop the whole pour** (same day). The rail-pour pass took
  out any pour with one piece of fill that touched none of its rail's copper. A 3.3 V auxiliary rail lost 220 mm2
  that way and read 820 mOhm against a 250 mOhm gate. Cut the piece out of the outline and refill, and
  judge the result on a refill of the saved board: a single fill keeps islands that the next refill takes ("KiCad
  removes a pour's islands only on a fill made after the connectivity knows the zone's fill",
  `guide/kicad/kicad.md`). Count a piece as
  joined when it overlaps a track's body, not only its centre line: a track beside the board's edge has its pour
  strip touching one side only. Rank the heavy
  buses' pours first too: ranked by least copper alone, the 1 A bus gave way to a milliamp rail, which cut it off
  from its vias. (CostasLink-FMC rev B, 2026-12-09)
- **A post-route supply pour reaches the layer next to it, over the accurate analog lines there** (same day). On an
  eight-layer stack with a supplies layer (In4) between ground (In3) and a signal layer (In5), each In5 line has
  ground 0.2 mm on one side and the supplies layer 0.2 mm on the other, so half its return current runs on whatever
  In4 holds over it. The pour pass, widening each rail 1 mm either side, had put 199 mm of supply under the ADC's
  inputs, the VCXO's control and the thresholds (and the rails' own tracks 95 mm more). Decide it before routing:
  name the accurate analog nets once, beside the RF and fast classes, and keep the rails and their pours off them.
  After the route, cutting bands out of finished pours went wrong ("KiCad removes a pour's islands only on a fill
  made after the connectivity knows the zone's fill", `guide/kicad/kicad.md`). (CostasLink-FMC rev B, 2026-12-09)
- **A field of vias makes one hole of the ground planes under it.** At 0.9 to 1 mm pitch with 0.45 mm vias and 0.2 mm of
  clearance the web between two antipads is under the zone's minimum width, so the fill drops it, and a ground pad inside
  the field is cut off. Give the ground planes a minimum width of 0.13 mm, and leave a lane without vias to each ground
  pad in the field. Look at a plot of the plane: DRC shows only the stranded pad. (BenchPower, 2026-12-23)
  A row does the same: 0.6 mm vias with 0.2 mm of clearance, 1.0 mm apart, are one slot, and slots of 15 to 19 mm lay under one block's ports. No 50 ohm line
  and no USB pair may cross one. Space vias by the opening plus the least web (1.15 mm there), and list the openings' lengths by script. (a private
  radio project, 2026-12-30)
  Let the router pay for it: a via is dearer near other signal vias, and none may stand within a hole's width of a 50 ohm or USB line. One supply via
  does harm as well. Its opening in the plane reaches 0.5 mm from its middle, more than the clearance outside, so keep vias of other nets 0.8 mm from
  the middle of radio lines and pairs. DRC does not ask. (a private radio project, 2026-12-30)
- **After routing, join every piece of the ground pour that no via or plated pad reaches,** by a search for a free place in
  each piece of the filled board, then fill again (`join_islands` in BenchPower's `gen/board.py`, 2026-12-23).
- **After routing, count the pieces of each supply pour, and keep the router off the supply layers.** On a six-layer
  11 mm wide radio the router was let onto the two layers that held the 3.3 V and 3.0 V pours, at a higher cost. It used
  them, and its tracks cut the 3.0 V pour into four islands; KiCad reports that only as "missing connection, zone to zone"
  among the ordinary open connections. Putting both supplies on one layer without signals, as two interlocking shapes, and
  giving the router the other inner layer cured it. Then rows of the board's own ground stitching vias cut the
  narrow supply strips through, so mark the strips as no-stitching areas. A script that prints every filled
  outline's box and area finds both in a second. (RabbitEars, 2026-12-23.)
- **No copper on any layer between a card edge and the tips of its contacts, and no contact that gets its net from there.** The ground pour of an SFP module ran up to 0.5 mm from the edge, as the
  edge rule allows, and so in front of the contacts that are set back to mate later: 0.2 mm wide before the two 3.3 V contacts, 0.6 mm before the signals, with only solder mask over it. KiCad has nothing against it.
  JLCPCB's page on gold fingers asks for that area to be opened completely in the mask and says that it "can not have copper": opened, a live host's spring joins its 3.3 V to ground on the way in.
  - **Asking for all of it to be removed would have cut a net:** one contact ("module present", to ground) had no via of its own and hung on that strip. Before any request to take copper away, cut it in the polygons and
    look whether each contact still reaches a via.
  - The check: on every layer, copper from the edge to 0.2 mm behind the longest tip, contacts themselves excepted, must be nothing; and each contact on a poured net has a via or a track at its inner end
    (RabbitEars `gen/board.py`, `in_front()`, proved with the strip put back).
  - (RabbitEars, 2026-12-26, two days after the order; an outside reviewer had seen the strip before it, in a side remark.) Source: https://jlcpcb.com/help/article/jlcpcb-gold-fingers

## Fine-pitch fan-out

- **Every chip's fan-out before any chip's local nets, and a planned line runs straight out of a
  fine pin for the fan band's depth before it turns** (CostasLink, 2026-10-09, Response 9).
  OWLternating Current routed each chip's short local nets before its own fan-out, so the fan's
  vias would not wall them; with twenty-five chips, a local net of one chip (a feedback resistor
  9 mm away) ran along the NEXT chip's pin row before that chip had its fan, and sealed two pins
  (the stamp of the router's grid showed the pad enclosed on an otherwise empty board).  Fan every
  chip first; from its via a local net has every layer and goes round.  Likewise a planned line
  that leaves a 0.5 mm-pitch pin and turns at the pad's tip passes the neighbouring pin at exactly
  the clearance: DRC-legal, and nothing can ever leave that neighbour.  Run straight for 1.4 mm.
- **Plan every fine-pitch chip's fan-out; never leave it to the router.** A maze router
  routing net by net walls a QFN's later pins in: the first lines hug the chip, and its
  vias at the pin's tip (0.45 mm vias, 0.4 mm pitch) shut the neighbours. A fan-out
  band (no vias near the pins) or stubs straight out at the pins' pitch do not help: a
  0.4 mm comb leaves no room for a via between its teeth or for a tip to turn. Before
  routing anything long, give each signal pin a stub (to 0.25 mm past the pad), then a
  straight line to a via of its own:
  1. per side, go from the middle pin outward, each via outward of the one before, so
     the lines spread like a fan and none crosses another or passes in front of a pin
     still to come;
  2. no line steeper than about 35 degrees from the pin's axis (at 0.4 mm pitch a
     steeper line passes closer than track plus clearance to the next pin's stub end);
     outer pins go deeper, not steeper;
  3. vias evenly spaced, in one row (0.62 mm apart for 0.45 mm vias) or two staggered
     rows (lines to the second pass between the first's vias), with a straight run out
     of the pins first where capacitors stand in front; search the spacing, depth,
     sideways shift and run for the cheapest pattern that serves every pin;
  4. check planned lines with exact geometry (segment to segment, pad, via, zone), not
     the router's grid: a grid judges a line at any angle only to within its pitch
     (0.07 mm on a 0.1 mm grid), and one that answers "radius 0" queries only at nodes
     it lands on exactly hardly checks diagonal lines at all (OWLternating Current's
     first fan-out overlapped; 53 shorts in DRC);
  5. fan every chip before any chip's short local nets (USB, flash, a current-setting
     resistor) are routed (revised 2026-10-09 on CostasLink: this step said "route the
     chip's short local nets first", and with twenty-five chips one chip's local net
     sealed two pins of the next: see "Every chip's fan-out before any chip's local nets,
     and a planned line runs straight out of a fine pin for the fan band's depth before
     it turns"),
     and plan lines that leave from the middle of a side (a crystal's XIN and XOUT): a
     routed one cuts diagonally in front of the pins beside it and closes them in.
  A pin a fan cannot serve is walled in by its neighbours' lines, whatever comes after
  (keeping its line's place, an escape to the nearest via spot, routing it first: all
  tried, all walled it or its neighbours in). The cure is placement: a decoupling
  capacitor straight in front of a signal pin blocks it and both neighbours, so put it
  midway between two signal pins (an 0402 standing across fits between pins 1.2 mm
  apart) or at the end of the row in front of ground pins that go inward to the
  exposed pad. Have the fan print what blocks each pin it cannot serve.
  The router then starts each net from its via with every layer to choose from.
  OWLternating Current's RP2354A (QFN-60, 33 signals) and LP5036s: 37 nets unjoined
  with the router escaping on its own; with planned fan-outs, the placement moves the
  fan's report asked for, and rip-up and reroute, 1.
- **Plan a fine-pitch connector's escapes as one piece, pin by pin, before any of its nets' routes** (DroneChirp-TXR
  RC3, 2026-12-08). Freezing the stuck nets' trial routes one at a time just moved the walls to the next pins: each
  frozen B.Cu row ran along the 0.5 mm pin row and shut its unplanned neighbours in (12 of 12 seeds then left the same
  four J1 pins in pieces). Give every signal pin a dogbone (a stub straight out of the row and a via, the two pins of a
  pair at alternate depths) as one planned stage, and check first that no part on the other face and no inner-layer
  run (a lane, a rail trunk) sits over the via field: a through via needs every layer free.
- **Route each net alone against the planned copper before blaming the router** (`COSTASLINK_DIAG`): 37 nets could not
  be routed even with nothing else on the board, walled in by vias the planned stage had put a few tenths of a
  millimetre in front of chip pins. Reserve a 0.9 mm escape lane in front of every chip pin while the planned copper
  is laid, and put each ground pad's via straight out along its own pad's axis (the nearest-free-spot fan-out had
  put it sideways, in front of a neighbour's pin). (CostasLink-FMC, 2026-11-26)
- **5 mil (0.127 mm) clearance where the fab allows it** (JLCPCB's six-layer limit is 0.09 mm): it freed 7 of those
  37 walled nets; the 50 Ω nets keep 0.2 mm. (CostasLink-FMC, 2026-11-26)
- **Reserve the escape lanes before any searched line, and make a fine-pitch chip's lanes as long as its fan-out band.**
  Lanes laid after the 50 Ω lines did not stop a long RF line (a self-test line, a detector splitter) passing 0.8 mm in
  front of a chip's pins; and a 0.9 mm lane left a 0.5 mm-pitch DAC's pin no room to turn past its neighbours' vias.
  Lanes first, 1.9 mm on chips of 0.65 mm pitch or less: the walled nets went 37 → 8 → 1. (CostasLink-FMC, 2026-11-26)
- **A control pin next to an RF output pin: leave its pad's end at 45 degrees** (same day). On a 0.5 mm-pitch PLL, the
  SPI data and chip-select escapes went straight out beside the RF output lines on the next pins: 1.4 and 1.9 mm side
  by side, 0.32 mm apart, in every seed, because they were planned copper. Bending each escape away at the pad's outer
  end, to the same via, cut the parallel run to 0.9 mm (under the 1.0 mm gate) without touching the RF lines. Keep
  the router's own fan-out off such pins too, or it lays a second straight stub beside the planned one. (DroneChirp-TXR RC3, 2026-12-09)
- **A 0.5 mm pitch QFN on a 0.2 mm board:** give the chip's own nets a fine net class (0.127 / 0.15 mm, 0.45 / 0.25
  vias; JLCPCB's four-layer floor is lower) and lower the board's floor to match; the rest of the board keeps 0.2.
  Fan the pins out at 45 degrees to 0402s on a 1.2 mm pitch, ground pins straight into the paddle, the paddle's
  vias first. (RF-MOD and the Icepi Pmod adapter, 2026-10-25)
- **Plan a fine-pitch chip's lines to their far ends, not only to their fan-out vias.** With the fan-out planned and
  the rest left to the router, every net was joined, but through extra vias, and across the one pour that fed the
  chip; KiCad's check showed 49 items. Planning each line to the part it serves took the count to 1. (GPiBridge rev B, 2026-11-21)
- **A via beside every capacitor under a chip fences the chip in.** Nine capacitors on the back, each with its own
  two vias, left the fan-out's lines no way out (the search from a fan-out via reached 48 mm2 and stopped). Give each
  capacitor's ground pad a short track to one of the exposed pad's vias, and put its supply pad in the supply's pour
  (corrected at rev B's release, 2026-11-21: was "ground pad on the copper of one of the exposed pad's vias"; the
  review found nine back-side 0402s 0.05 mm from those vias: see "A pad and a via of the same net are invisible to
  DRC, and solder still drains into the via"). (GPiBridge rev B, 2026-11-21)
- **A pad and a via of the same net are invisible to DRC, and solder still drains into the via.** Rev B's review
  found a via 0.01 mm from the crystal's load capacitor and nine back-side 0402s 0.05 mm from the QFN's exposed-pad
  vias (under JLCPCB's 0.10 mm mask web). Measure every pad against every via hole whatever the net
  (GPiBridge: `tools/via_in_pad.py`, 0.15 mm), and give a capacitor that shares a via with its chip a short track to
  it rather than a pad on its ring. (GPiBridge rev B, 2026-11-21)
  A via under the land of a screw or of a through-hole pin is an open via too, whatever "all vias tented" says. Keep a ground grid's vias 0.45 mm from
  every earthed land with a hole. (a private radio project, 2026-12-30)
- **A fan-out pattern's own checks must be exact, and its spots must be reserved before anything else is placed.**
  A staggered two-row pattern at 0.5 mm pitch has 0.2 mm of clearance where the rule asks 0.15; a grid router that
  rounds up by a cell calls it blocked, and fanned half the pins. Passives the legalizer slid into the pattern's
  rows (on the top, and on the back, whose pads also stop a via) took the other half. A band per fine-pitch chip on
  both faces, the fan-out before the ground vias, and an exact segment-to-shape check fanned the ADC's 64 pins. (CostasLink-FMC, 2026-11-25)
- **Do not give a latency net's pin a fan-out via.** The fan-out rule gave every fine-pitch signal pin a stub and a
  via; on the comparators' inputs and the amplifiers' outputs that is capacitance on the analog node and a route that
  starts on another layer (7 to 19 vias a net). (CostasLink-FMC, 2026-11-26)
- **A fine-pitch chip is one by its pitch, not by its pin count.** The fan-out and the placer's via lanes both asked
  six or eight pads; an SC70's five are 0.65 mm apart. Its signal pin had an escape lane and no via, and two parts
  on the back stood where the via would go. (CostasLink-FMC, 2026-11-27)
- **A via in a pad of a 0.4 mm pitch row puts its hole 0.175 mm from the next pad**, where JLCPCB's page asks 0.20 mm from a hole to a track and says nothing of a pad. DRC is silent if the board's own limit was set for the case. It was kept on
  thirteen pads of an RTL8211F: the copper gap is 0.10 mm, and a hole that wanders by its 0.075 mm ring stays in its own copper. Know the number before the fabricator asks. (DroneSAR-D, measured on the plots, 2026-12-26)
- **An eMMC BGA-153 at 0.5 mm pitch needs via-in-pad at JLCPCB.** Dog-bones don't fit. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Vias in pads and exposed paddles

- **A wire end dropped at a pad's edge is a via in the pad.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - The tile generator puts a via at every back-side wire end and every ground stub's point. Ten landed with their holes
    in or across SMD lead pads (an 0402, two SOIC-8 pins, four SOT-23 pins, two 0805 LEDs, an 0805 capacitor), and four
    more 0.02-0.03 mm inside a pad. DRC passes them: same net.
  - The vias are tented and JLCPCB's economic assembly does not fill them, so a hole in a pad's mask opening drinks its
    solder: a starved joint or a tombstone.
  - The gate: no hole's edge inside an SMD pad's copper, exposed pads and tabs aside (a pad of at least 2.5 times its
    footprint's median area; paste-only apertures, which have no number, skipped). AMOD `scripts/check_layout.py`.
    Print the holes within 0.05 mm (mask registration).
- **A via in a paddle is a through via too**: check it against every layer, not only the no-via map. (CostasLink-FMC, 2026-11-27)
- **Count the vias in every exposed paddle on the placed board** (same day). A 1.2 W demodulator had none, because
  a hand-laid pair under it carried a wide guard and blocked every grid position. Four regulators had none, because
  TI's footprint draws paste and via-spot pads over the paddle and the router kept vias out of "any other pad". The
  report line "N vias in exposed pads" hid both. Print the paddles that got fewer than their grid. (CostasLink-FMC rev B, 2026-12-01)
  Two rules that each leave a case to the other can both leave it: one script served chips with more than four pins, another all pads but large ones,
  and an amplifier in SOT-89 (0.49 W through its tab) had no via at all. Count at each tab against a list written from the data sheets, not from
  memory: of eight entries two were remembered, and one sheet asks for 4 x 4 where the list said 10 and the board had 8. (a private radio project,
  2026-12-30)
- **Check the small paddles against the maker's layout drawing too** (CostasLink-FMC rev B, 2026-12-08). The
  router's paddle-via grid took exposed pads of 1.5 mm or more. The 1.2 W PA's paddle is 1.45 mm, so it fell to a
  smaller-tab pass that offered four spots, found all four taken, and placed none. Mini-Circuits' own layout
  (98-PL-706) shows nine plugged vias in that paddle. The three gain blocks had one each. The earlier lesson's
  report counted vias in "exposed pads", and the PA was not one. Two fixes:
  - list every chip's ground paddle with its via count, whatever its size;
  - a post-route pass (`tools/paddle_vias.py`) fills any paddle with fewer than four, at the drill-to-drill limit,
    wherever KiCad's own shapes clear every other net on every layer. It added 58 on the shipped board.

  The thermal model showed what the PA's missing vias cost: 17 C on its ground lead.

## Threading tracks between pads

- **A SOIC across a cell: the pin rows face the jacks and the board's edge, the gap between the
  rows is the only corridor (3 mm: three 0.35 mm wires), and the ends of the rows are the only
  pins that can leave sideways.** Pins between other pins leave only outward.  NC pins are
  passages for a wire of the node next to them (declare them passive in the symbol so ERC
  agrees; the datasheet must say "no internal connection"). (AMOD-P and AMOD-A, 2026-10-25)
- **A via with copper on one layer only is "dangling".** A back wire that T-joins another back
  wire must not end in a via; make it one polyline, or let it end on a pad. (AMOD-P and AMOD-A, 2026-10-25)
- **A 2 x 6 Pmod plug's lower row is reachable only through the upper row's 0.74 mm gaps**
  (0.2 mm tracks with 0.27 mm to spare) or along the bottom edge (two tracks fit between the pads
  and the 0.3 mm edge clearance).  Feed the upper row from the back, straight down; feed the lower
  row from the front.  Feeds come from one side, each above the feed of the pad to its right, so
  none cross.  A via that an F.Cu feed passes needs 0.625 mm from the feed's centre line. (AMOD-P and AMOD-A, 2026-10-25)
- **Inner-layer lines between through-hole pads need no vias**: on a four-layer interposer whose outer layers are
  full, eight lines ran on In2 from header pin to socket pin, 0.2 mm wide through the 0.84 mm half-pitch gaps.  Lay
  them so the leftmost line turns lowest and the highest lane descends rightmost: no crossings, by construction. (RF-MOD and the Icepi Pmod adapter, 2026-10-25)
- **Hop a low-impedance or slow net, never a high-impedance node.**  An op amp's output, a DC bias, a 5 V feed and a
  Pmod line may run on the back between two vias; a resonator's node or a summing junction may not.  An output may
  travel the length of the tile to its jack; put the buffer by the node it reads. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Every back-layer polyline end is a via.**  A branch that ends on the middle of another back trace drops a via
  there, often under a front-side part (the T-join of "A via with copper on one layer only is 'dangling'").  Draw
  a branch as one polyline from via to via (overlapping a same-net segment is fine), never ending in mid-trace. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Read the jack legs' real pad radius before threading a trace between them.**  The SMA legs are 1.1 mm in radius,
  more than the drawing suggests; a 0.35 mm line 1.2 mm from a leg's centre shorts to it. (AMOD-2 and RF-MOD-2, 2026-10-25)

## Pin order, swaps and crossings

- **Check that a pair's pins face each other before laying it** (CostasLink build 17,
  KimiK3's review).  The MAX2871's RFOUTA_P faced the ADL5380's LOIN, so the drawn
  P-to-LOIP pair had to cross on one layer, and the router took one leg 44 mm round the chip
  (60° of skew at 5.8 GHz).  Swap the pair at one end (inverting an LO into a mixer costs a
  Costas loop nothing: sign(I)·Q is even in it), stand its series parts as mirror images,
  and gate the legs' lengths summed through their series parts: KiCad's skew constraint
  compares single nets, and each leg here is three.
  Crystals too: one turned by 180 degrees lost a 12 mm detour and freed the pin beside it. (DroneSAR-D, 2026-12-25)
- **Slow lines out of a BGA to a connector: one inner-layer lane for each gap between the columns of vias, and the balls taken in the connector's order.** Fourteen lines came out with
  no via but the ball's own. (DroneSAR-D, `digitizer/gen/dhead.py`, 2026-12-25)
- **Let the ball follow the line: route from the far end to any free ball of the right bank.** With the balls fixed first about 40 slow nets stayed open after 10 to 25 minutes of
  router; searched this way, none. Leave every net whose ball is chosen late out of the earlier stages: short ones were laid to their old balls and shorted. Then draw the
  schematic again and try the balls with the FPGA's own tools. (DroneSAR-D, `dslow.py`, `dbus.py`, 2026-12-25)
- **Let the board choose the swappable pins: river routing with late assignment.**
  Agents (and people) fix a chip's interchangeable pins in a table before anything is
  placed: GPIO 0 drives coil 1, LED channel 0 lights star 0. The table's order then
  fights the board's, the router has to cross lines that never needed to cross, and the
  failures look like congestion. Before routing, list every set of interchangeable pins
  (an MCU's GPIOs, an LED driver's channels, a mux's inputs, the sections of a dual
  op-amp or a gate package, the contacts of a connector you define), and leave them
  unbound until the rivers meet:
  1. Route each destination's line back toward the chip, without choosing a pin, until
     it reaches a ring round the chip. A coarse multi-source search outward from the
     ring, with only the big obstacles in it, does this for every destination at once.
  2. Read off the order in which the lines arrive on the ring.
  3. Bind the pins in that cyclic order. A minimum-cost matching on distance along the
     ring is non-crossing. Keep within each pin's real constraints:
     - an LED driver's channels are all alike (keep a feature's LEDs in one brightness
       bank only if the firmware needs it);
     - an MCU's GPIOs move within their function classes: ADC pins, a bridge's two PWM
       inputs on one slice, I2C and UART on the pins their instance allows, consecutive
       pins where the firmware does one masked write.
  4. Route each bundle in that order as a river, outermost line first.
  5. Generate the schematic and the firmware's pin and channel headers from the
     result, so nothing downstream is edited by hand.

  OWLternating Current's first routing pass, with a table written before placement, left
  59 nets unjoined. Most were LED-driver channels and GPIO lines.

  A signal's destination is the chip pin it reaches, not every pad on its net. Follow it
  through series parts (a two-pad R, C or L whose far side is not a rail) and drop
  shunts. CostasLink's first header swap averaged the positions of its 1 k series
  resistors, which the placer puts wherever the header pin pulls them: the assignment
  chased itself (14 moves, then 4 more) until the destinations were the comparators.
  Re-run the swap after the rebuild; it is right when it proposes nothing.
- **For an FPGA, start a river at each end and give out the balls where the two meet.** This is
  what got ECP5-2ADC-2DAC routed (Jason's Prompt 5, 2026-10-03). The grid router alone had
  joined 357 of 412 nets. With the SDRAM, ADC and DAC laid as rivers first it was 388, with
  Ethernet and HDMI too 393, and the finished board has all 412. The order of the work
  (`pcb/escape.py`, `pcb/river.py`, `pcb/pinswap.py`):
  1. Escape the FPGA outward first, spare balls included. Every ball gets an exit stub, with
     its layer and its place on the package's rim.
  2. Bring each chip's bus toward the FPGA as a nested bundle, its lanes in the order of the
     chip's own pads, so nothing in it crosses.
  3. Where the bundle nears the rim, each lane takes the nearest free exit on its own layer.
     That exit's ball is the signal's ball.
  4. Match the slow signals left over to the balls left over by least total distance, one pool
     for each side of the package. Move a signal only if it gains 0.5 mm or more; otherwise
     equal choices flip from run to run.
  5. Write the schematic and the constraint file from the result, and plan again. It is done
     when the second plan changes nothing.

  **The balls are not all alike: hold these back before step 3.** Configuration and JTAG pins
  stay fixed. Clocks need clock-capable balls (PCLK on an ECP5), and a corridor kept for them
  through the river. Differential outputs need true pairs. Each bus may use only the banks at
  its I/O voltage: ECP5-2ADC-2DAC ran every bank at 3.3 V, so its rivers could cross from one
  bank to the next, and a board with mixed voltages cannot do that. A DDR memory's data must
  also stay in its strobe groups (general practice: that board had none). Then build the
  gateware with every pin and clock in it before routing (`gateware/test/build.sh`): the
  FPGA's own tools are the only complete check of the rules.
- **Order reversals need a layer change.** When a chip's pins leave it in the reverse
  of a connector's contact order (GPiBridge Lite: the RP2354A against the GPIB plug),
  no single-layer routing exists, however the lines bend. Find the one place where the
  lines run in the connector's order and change layer there, once per line: on the
  Lite, where the ribbon rises into a row of series resistors, a via above each takes
  it to the bottom layer and straight down to its contact.
- **Two side-entry headers on one side of a board always meet in reverse pin order**
  (GPS adapters, 2026-10-08). Turn them how you like: ribbons leaving two connectors on the
  same face keep the same handedness, so head-on they reverse, and every shared net crosses
  every other. With SMD headers, a net needs two vias. The plan that drew both adapters:
  - each net leaves its pin on the top layer to a via in its own column, runs down or up
    the bottom layer to the row of its pin on the other header, and comes back up;
  - put the second header's rows half a pitch (0.625 mm for GH) off the first's. Then a
    track along any row clears every other row's vias by 0.625 - 0.1 - 0.3 = 0.225 mm.
    Assert it in the generator;
  - the net that is the middle pin of both headers (SDA there) can cross on the top layer
    with a jog and no via;
  - two vias of one net closer than about 1 mm break hole-to-hole (0.5 mm). Join the
    second track to the first via instead of drilling again;
  - any column order works; choose it for where the other parts need their taps.
  A third header in the same bus (the any-to-any hub) is the same thing with one column per
  signal for all of them.
- **Choose a connector's free pins by routing trials, then draw the symbol to match** (DroneChirp-TXR RC3,
  2026-12-08). The first pinout of the SYZYGY port's 17 general S lines was ours, made before placement; on the board
  the autopilot's four lines left J1's east end for a connector 30 mm west, and four nets were walled at J1 in every
  seed. Sort the nets by where they go as seen from the connector, give each row the directions it can leave by (here
  the upper row north along the board edge, the lower row south or down a B.Cu channel beside a lane), route a few
  maps as trials on the planned board (each net re-routed, nothing else changed) and keep the one with every net whole
  and no crossing at the pins. Pins a standard fixes stay (power, ground, I2C, lanes, clocks; and its population rule:
  SYZYGY fills S0 upward, so the free pin stays S17). Check the far end too (same bank and I/O voltage; clock-capable
  pins only where the gateware clocks from them). In the schematic, mirror the connector's symbol if that puts each
  row's pins on the side of the blocks they wire to; among maps equal on the board, take the one that draws without
  crossings.
- **Two or three nets the router leaves open round one chip are an order of pins, not a lack of room.** Round an
  RTL8211F the last three failed at every width; written out, the pins stood as 26, 25, 24, 23 and their resistors as
  26, 23, 24, 25. Two short links on the inner layer and one straight line closed all of them, and a crystal's two
  lines went either side of the capacitor that stood between them. (ECP5-white-rabbit, 2026-12-24)
