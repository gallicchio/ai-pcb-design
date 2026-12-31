# Placement

## Floorplan and orientation

- **Floorplan first.**
  - Decide where the connectors and blocks go.
  - Run each signal path through its chips in the order the schematic draws it.
  - Then hang each chip's passives directly off its pins.
  - Leave room for labels from the start: spread out rather than bunch into a corner
    (Lorenz P3, ECP5 P11).
- **Orientation.** Placement follows the schematic: a horizontal series resistor is
  horizontal on the board, along the trace; a vertical shunt is vertical (Lorenz P4: "I
  even specifically asked that the 100R resistors be horizontal").
- **Rotation.** Verify what 0/90/180/270 actually do to each footprint's pads before
  relying on them. "0 = horizontal" was wrong more than once (ECP5 P2, P9).
- **Blocks.** Each functional block sits in a silkscreen box. Everything that belongs to
  it, part and label, lies inside its box; nothing else does.
  - Check it in code (`check_silk_boxes.py`). Rev A of GPSDO printed 71 designators in
    the wrong box (GPSDO P41, ECP5 P14).
  - Identical channels are laid out identically (ECP5 P11).
  - And in the order their names suggest: ADC A above ADC B **and** DAC 1 above DAC 2,
    even when the chip's pins come out the other way round; swap the strips, not the
    names (ECP5 P26: "no end of student confusion").
- **Unshielded inductors** couple when they lie in line along their axes: space them or
  turn one 90° (Rosenberg).
- **Aggressors and victims** (Rosenberg). Switching converters, motor and coil drivers
  and fast logic are aggressors; receivers, ADCs, sensors and high-gain analog are
  victims. Distance first, then a shield can. When schematic order and distance
  conflict, weigh both.
- **Turn power parts so their current pins face their loads.** A power switch whose OUT pins sat above its IN pins
  forced the output past an input pin's only exit. Rotating it, and its sense resistor, let a 2 mm path through. (DroneChirp, 2026-11-26)
- **Keep a corridor for the board's long lines before the tiles are laid.** The Pmod lines down
  the back of two tiles needed a 2.5 mm strip clear of sockets and jacks; it moved twice because
  the tiles had not reserved it.  Reserve it in the plan, in board coordinates, and tell every
  tile. (AMOD-P and AMOD-A, 2026-10-25)
- **Plan each tile's crossings before its coordinates.**  Write the nets that must meet (the tank node, the switch, the
  buffer input), find the planar order, then pick each part's rotation so its pins face where their nets arrive.  A
  SOT-23-5 op amp at rot 270 has +IN, V- and OUT along the top and -IN and V+ along the bottom; rot 0 puts OUT, V- and
  +IN down the left.  Most of the night's rework came from choosing a rotation first and discovering the crossing in DRC. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **A board's fixed furniture must yield to its parts.**  The fiducials were hard-coded; one landed on a screw
  terminal in the corner margin.  `FIDUCIALS` (and `FEET`) are now per board; check them against every margin part,
  and keep a stick-on foot's 8 mm circle off any through-hole joint. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **A dual op amp in SOIC-8 rarely fits a cell's quarter; two SOT-23-5 singles usually do.**  The dual's eight pins on
  two sides force its four signal nets to cross; two singles can each face their own jack. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Count the lines through each corridor, layer by layer, before placing anything in it.** The gap between a
  connector's two pin rows held five east-west lanes on the layer that seven lines had to cross north-south. No
  router can solve that; it shows up as lines woven through vias. The count takes minutes. (GPiBridge rev B, 2026-11-21)
- **Then move parts to the pins they belong to.** Two LEDs, two dividers and a pull-up had been placed where there was
  room. Each one moved next to its pin took one long line out of the tightest corridor. Placement is the first
  routing decision. (GPiBridge rev B, 2026-11-21)
- **When two rows of pins meet in opposite order, every line changes layer once: find the side where they meet in the
  same order before choosing the floorplan.** The chip's bus pins and the connector's contacts ran in opposite orders
  from the side the first floorplan chose; from the connector's far side they run in the same order. (GPiBridge rev B, 2026-11-21)
  Two switches of one kind that face each other cross all their lines. Inverting one address line and exchanging contacts in pairs took the crossings
  out; look at the unused codes afterwards. (a private radio project, 2026-12-30)
- **The tallest part that cannot go on the back sets the height: list what cannot go where before drawing.** Two
  SOIC-20W packages (not over the connector's pins, not behind it, not where its screws pass) fixed the board's
  height at the first sketch. Everything else was fitted round them. (GPiBridge rev B, 2026-11-21)
- **Add up the parts' courtyards zone by zone before the outline is fixed.** Over a whole board the sum looked easy (49 %), but the power zone alone
  stood at 55 %, and with parts on one side only the board would have been 137 mm long instead of 120. (a private radio project, 2026-12-30)
- **A floorplan check must know what goes on outside the blocks.** Overlap and fill were "ok" while the box left 10 mm for an Ethernet plug and 9 mm
  between two SMA jacks that face each other. Give each plug the free space it asks for, bend included, as a block of its own. Found by looking at
  the picture. (a private radio project, 2026-12-30)
- **Measure a promised distance, do not only draw it.** The text gave an isolation gap as 5 mm; on two sides it was 2. One line of
  script measures it to every block. (a private radio project, 2026-12-30)
- **Choose the size of a shield's frame from a packing estimate before placing:** about 45 mm2 for each filter of five to seven 0402 and 0603 parts
  with its via fence, more than twice the parts' courtyards. (a private radio project, 2026-12-30)

## Passives at their pins

- **Decoupling** at the pins: straight to a ground via, on the back if that is closer
  (ECP5 P9, Icepi P28).
- **Place an amplifier's feedback, gain and shunt resistors at its pins, by hand, and check the
  pair order first.** A rule placer treats a feedback resistor as a series part between two pins
  of one chip and can put it anywhere along a detour. CostasLink's I-arm THS4541 got its 4.02 k
  feedback resistors 10 and 13 mm from its pins: a long summing node on an 850 MHz-GBW amplifier,
  which invites peaking. Its Q arm's input lines crossed beside the chip, because the + input's
  network sat to the left and the − input's above. For a differential pair, make the source's pin
  order match the amplifier's. Where it cannot, swap the pair at the input (it inverts the
  signal; say so in the schematic) rather than cross beside the chip.
- **A shunt-at-pin rule on an ADC's inputs walls its neighbours** (CostasLink, Prompt 31).  Four 100 nF
  placed hard against the ADS1115's pins boxed the series resistors' far pads and the slow ADC's SCL pin:
  the same two nets failed in six route seeds.  A 160 Hz filter does not care where its parts sit: anchor
  them a few millimetres out, with the I2C side clear, before trying seeds.  Seeds are for luck; a net
  that fails in every seed is a placement fault.
- **Check a placement change on a board built from it** (same board, 2026-12-15). (DroneChirp-TXR RC3)
  - Four decoupling-cap moves were checked on an older pairs board with the caps carried over. That board lacked the
    ground ties and fan-out vias the generator lays at the new spots, and the real plan test refused 36 rows.
  - Build the new placement's pairs stage first, and check every planned row on that board.
- **Judge decoupling by copper path, not distance, and again after every new routing** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  Hertz to Heart's converter and its 10 uF kept their places, 2.5 mm apart; routed again, 19 mm of track and three vias lay between them, because a light's line had taken
  the gap first. Placement check, DRC and 15 board checks passed; a fresh reader measured it. Lay that one track by hand before the router starts, and let the build measure
  the rest: `along_copper()` in its `tools/board_check.py` takes pairs of a supply pin and a capacitor, each with the most mm allowed. Tracks count as joined when their copper overlaps,
  not only when they share an end point. (2026-12-25)
  - A cap 2.2 mm from its regulator's OUT pin was joined through 14-84 mm of copper. Local routes and fan-out vias laid
    before the main stage had walled the pin.
  - Another cap sat 13 mm away: a board grow moved it and not its partner, and no check fired.
  - Gate: pin pad to cap pad along copper, vias counted, ≤ 4 mm on the low-noise rails. Re-audit every proximity rule
    after any grow or move.
- **Measure how far every passive stands from the pin it serves, on every build, and gate on it.** The largest fault
  of all was found last, by accident: on the boards routed until then 69 of 132 bypass capacitors were over 4 mm from
  their supply pin (median 4.2 mm, worst 25), the ADC's were 15 to 20 mm from it, a synthesizer's 11 to 17 mm, a
  switcher's inductor sat on 13 mm of switch node and its input capacitor 10 mm from VIN. Every schematic, DRC and
  simulation gate passed that board. `tools/pin_distance.py` (pad to pad: bypass 5 mm, a regulator's reservoir 8,
  a chip's own small net 6, a switch node 4) now runs in the release. What had caused it, in a generated placement (CostasLink-FMC, 2026-11-26):
  - each part's place was computed before anything was placed (a spot in a line out from the pin), and when it was
    taken the part went to the nearest free spot *to that place*. Search outward from the pin itself, on both faces,
    the serving pad toward the pin;
  - a "keep the fan-out band clear" rule closed every fine-pitch chip's band to every part on both faces: in a
    cluster the bands join and throw the cluster's own parts out. A part keeps out of its own chip's band; on the
    back it may stand in a neighbour's;
  - every bypass capacitor of a chip went to the first pin of its rail (a counter kept under the wrong key);
  - the placing order was the netlist's, so an early block took the room of a later block's bypass capacitors.
    Bypass capacitors first, then small-net parts, then the rest;
  - a switcher is a cell placed by hand: input capacitor on VIN and GND, bootstrap capacitor at its two pins, the
    inductor at SW, the output capacitors' grounds back toward the chip's.
  The same measurement belongs on a hand-laid board.
  Start from the supply pins, not from the capacitors: that finds the one that is missing. The nearest to a current-limited switch stood 14.6 mm away, since
  it belonged to another chip; the switch's sheet asks for its own "for all applications". (a private radio project, 2026-12-30)
- **The critical cell by hand, the same for each channel.** Its passives too: the generic "stand outside the fan-out
  band" rule left the amplifiers' feedback and series resistors 4 to 8 mm from their pins. Give the cell's parts
  explicit places from the chip's centre (`floorplan.ARM_CELLS`), and give a block of parts that all stand at one pin
  rows four wide instead of a line outward (eleven parts at one modulator pin ended 12 mm away in a line). (CostasLink-FMC, 2026-11-26)
- **A differential drive network is a cell laid by hand, both polarities mirror images, and its pin nodes are
  measured.** Twenty-eight resistors "hung at the pins" and left to a placer: one pin's 124 ohm termination stood 5 mm
  from the pin, and the copper on the - pins' nodes was 11 mm against 3 to 4 mm on the + pins'. Per pin, the parts on
  the pin's node in one row with that node's pads toward the chip; where the row's places are taken on one side,
  move the same parts on *both* sides (to the back, one via from the node), not on one. (CostasLink-FMC, 2026-11-27)
  - *A pin beside the pair that needs its own way out* (a supply pin at the end of the row) leaves by the package's
    corner; and **an escape lane is cut where a pad stands in it**: that pin's lane, kept at full length through the
    row placed in front of it, sent one polarity's node round by the back (8.0 mm against 2.2).
- **After a re-floorplan, ask of every regulator how far it now is from its load.** Two were moved 47 to 50 mm
  away to clear a bus's lane; the part-to-pin distance gate measures a regulator's capacitors against the
  regulator, not the regulator against what it feeds, and the rails' resistance figure was hidden behind
  "unreached". A negotiated route also moves rails off the supplies' layer on to thin tracks between signals:
  check how much of each rail is on its own layer. (CostasLink-FMC, 2026-11-27)
- **A switcher's small input capacitor gets its own gate, against VIN and GND both** (CostasLink-FMC rev B,
  2026-12-09, Prompt 69). A generic "bypass within 5 mm of its pin" gate passed two 2.1 MHz bucks whose 100 nF stood
  2.7 mm from VIN and 3.7 mm from the GND pin, behind the 10 uF. The hot loop is VIN pin, small capacitor, GND pin. Put
  the small capacitor on end against the VIN and GND pins, the bulk capacitor behind it, all on one layer (TI's own
  layout for its SOT-583 bucks). Tie the capacitor's ground pad to the chip's GND pin with a short track on that
  layer, not only through vias to the plane, and gate it at 1.5 mm from both pins.
- **A rail gate held only by a pour is luck: put a part beside the connector pins it hangs on** (same day). The FMC
  identity EEPROM stood 100 mm from its FMC pins, on the overhang, where earlier floorplan shuffles had left it. Its
  3P3VAUX read 0.70 to 0.82 ohm on every route, and passed the 250 mOhm gate only on the routes where the pour beside
  its track survived. The I2C bus crossed an RF detector's corner to reach it, and one of its vias blocked a repair
  there. When a gate on one part fails route after route, ask first why the part is where it is. (CostasLink-FMC rev B, 2026-12-09)
- **Gate every part the placer put by a home pin on its distance from that pin** (same day). The legalizer moved
  three 24.9 ohm resistors that found no room by their pins 15, 26 and 124 mm away, onto the far end of the board.
  No gate saw them: the pin-distance gate judged bypass parts and small chip nets, and left the 50 ohm nets out. Read
  the placer's own home record and measure pad to pad (12 mm here); the first check after placement should list the
  worst ten. (CostasLink-FMC D+2, 2026-12-15)
- **Put a grown board's new circuits in the new area** (same day). The board was lengthened 48 mm for seven inputs
  and six outputs. Two inputs were fitted into gaps beside the jacks in the old, dense end, where their courtyards
  fitted with 0.25 mm to spare. The route took four times as long, and left ten nets in pieces against one, eight of
  them in that end. A gap that holds the courtyards is not room for the routing. Moved to the new area, their parts
  came within 10 mm of their jacks, and the old end's own parts drew in (worst 16 mm to 11). (CostasLink-FMC D+2, 2026-12-15)
- **The smallest decoupling capacitor goes within 1 mm of the pin it serves.** At 4-10 mm the flip-flops' VCC pins saw
  12-29 ohm at 1 GHz, where 1-2 ohm was available. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - **Near is not joined.** Where the supply is an area on an inner layer and every pad gets a via of its own, a pin and its capacitor 1 mm apart can meet only through both vias, about
    twice the inductance. Measuring distances does not show it: ask whether they share copper on the parts' own layer. Draw that piece before the fan-out. On one receiver board it
    also saved 22 vias, and the drop on the supply fell by a third. (DroneSAR-C, found in review, 2026-12-24)

## Courtyards and clearances

- **Room to assemble:** parts packed tighter than the assembler's spacing rules cannot
  be placed, inspected or reworked (JLCPCB publishes its own).
- **Pin-header footprints anchor on pin 1**, not on their centre: a lying 1x2 reaches
  6.1 mm past its anchor, a 1x3 8.6 mm. Compute the courtyard from the footprint before
  moving one, or a westward nudge lands on the neighbour (ECP5 P26).
- **A part moved by hand gets the hole check before the build** (DroneChirp-TXR RC3, 2026-12-09). A 0402 moved to
  clear a connector's escapes landed with its ground pad on the connector's 1.02 mm alignment-peg hole: the part sat on
  the top, the connector on the bottom, so no courtyard test saw them meet, and only the planned board's DRC
  (hole_clearance) caught it, a campaign later. Test each moved part's pads against every hole of every other part
  (NPTH always; PTH of another net) at the board's min_hole_clearance, its own holes against their pads, and hole to
  hole, with the footprints placed exactly as the generator places them; refuse the move, and write nothing, if any
  fails (DroneChirp-TXR: tools/rc3/place_moves.py through tools/rc3/place_holes.py).
- **A connector's courtyard is what the placer says, not the body** (U.FL 4.35 x 5.0 mm, MMCX 4.9 square,
  SOT-23-5 4.1 x 3.4, a 1x2 header 3.5 x 6.1 with its origin on pin 1): print `load_footprints()[name]["court"]`
  before laying a row of jacks, and keep GAP (0.5 mm) between courtyards.  Seven U.FL at 5.5 mm pitch need 38 mm.
- **Get the geometry from KiCad, not from memory.** Dump every footprint's courtyard and pad
  bounding boxes with pcbnew (`FootprintLoad`, `GetCourtyard`, `GetBoundingBox`) before placing by
  hand; the SOT-23-5 pin-one triangle pokes 0.09 mm past its courtyard, the SOIC pads are 0.6 wide
  at 1.27 mm so nothing passes between them, the 0402 is the only passive whose body fits a 1.27 mm
  pin pitch.  Every hand placement that was budgeted against those numbers passed DRC first time;
  every one from recalled numbers did not. (AMOD-P and AMOD-A, 2026-10-25)
- **Place against courtyards before the first DRC.**  A part placed by its pads alone collides with a neighbour's
  courtyard, a jack's legs or a slot one DRC round at a time.  Print each footprint's pads and courtyard box (a small
  script over the `.kicad_mod`), place against those, and check the boxes in the generator before running KiCad. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **An automatic placer optimises what it is told.** (CostasLink rev A, 2026-10-29)
  - **Rev A:** "the capacitor beside the chip the schematic drew it beside" put the receive tees' 68 pF 36 mm from their chokes.
  - **The rule:** anchor every RF part to the pad it serves, by hand, and measure the distance in the build.
- **A pad 0.3 mm from two straight edges is nearer than 0.3 mm to the rounded corner between them.** (GPiBridge rev B, 2026-11-21)
- **Raspberry Pi's 0402 footprints draw their courtyard inside their own pads,** so the courtyard check cannot see
  two of them touching: check pads against pads. (GPiBridge rev B, 2026-11-21)
- **An LTCC filter's suggested land pattern is wider than its body, and drilled.** Mini-Circuits' PL-429 for the
  GE0805C (2.0 x 1.25 mm) is a ground field 4.6 mm across with through-vias. It blocks bottom parts under it and sets
  the spacing of neighbouring filter rows. Measure footprints from the generated library before fixing a floorplan
  table. (DroneChirp-TXR rev B, 2026-11-23)
- **A shield frame's footprint needs a courtyard shaped as a ring.** With a full rectangle every part inside collides with it. (a private radio
  project, 2026-12-30)

## Placing for routability

- **Low-noise LDOs at their loads; only the switchers' buses cross the board** (CostasLink-FMC, 2026-11-25). With
  the LDOs beside the switchers at the far end, ten rails ran the board's length and the router left half of them
  in pieces. A map of the unrouted connections drawn from KiCad's DRC (`tools/unrouted_map.py`) showed it at once.
- **Turn a flow-through part so that no pin faces its neighbour.** A comparator with IN+, VCC, VCC, OUT+ down one
  side and IN-, GND, VEE, OUT- down the other stacks at 3 mm in a column with the signal side toward the source: the
  bypass capacitor and the one via go out sideways. Turned a quarter, its pins face the next one's and nothing fits
  between. (CostasLink-FMC, 2026-11-26)
- **Two fine-pitch chips facing each other need room for both fan-outs: 1.8 mm for a pin's two rows of vias, and the
  same for the chip opposite.** A floorplan drawn by function put chips 1 to 2.5 mm apart pad to pad in a dozen
  places, and 113 pins found no via. Per pair, the cheapest cure that fits (CostasLink-FMC, 2026-11-27):
  - turn one of them a quarter so its pins face open board (an SOIC or a two-row regulator beside a QFN);
  - move the one whose nets are slow (an I/O expander, a threshold DAC, a translator);
  - **put a gull-wing or leadless two-row package's vias under its own body** when it has no exposed pad (a TSSOP has
    3 to 4 mm between its rows of pads), and then give its outward escape lane to the chip facing it.
- **An anchored chip can stand in another chip's fan-out rows and nothing says so** except that chip's pins losing
  their vias. Compare the "pins without a via" list before and after adding a chip. (CostasLink-FMC, 2026-11-27)
- **A part placed at a chip's pins must leave those pins their vias.** A regulator's input capacitor put beside
  its input pins had its ground pad where the enable pin's via goes, and the enable was walled in; a port expander
  stood with 0.7 mm between its pins and an oscillator and one net never joined. The route-alone diagnostic finds
  both in minutes: run it after every change of placement, beside the route if need be. (CostasLink-FMC, 2026-11-27)
- **A late batch of additions can break a board that routed before.** Round seven added about ten connector lines,
  four bottom-side chips in a routing column and a test-pad grid. Unjoined nets went from 0 to 44. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - Before adding, list which channels the new lines need.
  - Give every new chip a spot that doesn't sit in an existing lane.
  - Check the first-pass count against the last good round before running a full campaign.
- **Test pads belong beside their sources.** A 4 x 4 grid that gathered 14 nets (8 of them rails) to one spot became a
  routing knot. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **A through-hole jack takes both sides.** Placing one as a test point pushed a PLL's reference-input network 10 mm off
  its pins. In a dense section, use an SMT jack (e.g. Samtec MMCX-J-P-H-ST-SM1) or leave the test point out. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Pick-off resistors go on the line they tap.** The placer had hung them 9-11 mm away, and one 3.75 GHz clock took a
  50 mm detour to reach its tap. Anchor each one at a via its line already has. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Courtyard overlap tests miss what DRC finds.** Test pads, MMCX jacks and a resistor sat on planned RF lines; an SMA's
  legs overlapped a slot; a GH connector's mounting pad hung 0.48 mm off the edge (exempted from the edge keep). (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - Check pads against the planned copper on every layer, the edges and the slots.
  - Run DRC on placement plus planned copper (no routing), and require 0 placement-caused violations before a
    routing campaign.

## Reversed parts on the back

- **Read every hand-placed part's pads back from the board.** The placer had reversed every back-side part of a
  cell that points north or south since the cells were written (a "the back mirrors y" applied to pads already
  taken on their own face). A reversed two-pad part passes ERC, passes the model's rules and passes DRC unless
  its wrong pad lands on something: it showed as 21 shorts under thirteen comparators only when a capacitor was
  put on a via, and seven others had stood reversed on a routed, released board (two amplifiers' common-mode
  resistors, the modulator's shunt resistors with a millimetre of stub each). The check (`tools/cell_pads.py`):
  the pad a cell names must be nearer than the part's other pad to the chip's pin on its net, the pin being the one
  nearest the named pad (a supply is on several pins: comparing each pad with its own nearest pin gave false
  alarms). (CostasLink-FMC, 2026-11-27)
- **A placer's model of the back must be KiCad's** (CostasLink-FMC rev B, 2026-12-01). The generator's placer
  models a part on the back by mirroring y; KiCad's `Flip(LEFT_RIGHT)` followed by `SetOrientationDegrees(rot)` mirrors
  x and then turns, which equals the placer's picture turned by 180 - rot. At 90 and 270 degrees the two agree; at 0
  and 180 every two-pad part on the back stands the other way round from what the placer meant: 58 of 132 back-side
  bypass capacitors had their ground pad toward the pin. Two sign fixes in two placement paths moved the error
  about without ending it. What ended it: after the footprints are written, read each shunt's pads back from KiCad
  and turn the reversed ones (`gen/board.py face_pins()`), and a gate that judges every shunt to ground, not only
  the hand-placed ones (`tools/cell_pads.py`). Boards sharing this placer should run that gate.

## Fiducials and layer markers

- **Fiducials:** three on the board, at three corners and as far apart as possible, and
  three more at the corners of a box round each fine-pitch part (Rosenberg). JLCPCB adds
  its own on the rails of the panels it makes, but marks on the board itself are what
  align a fine-pitch part.
  - **Let a check count them on the finished board, on every face that is assembled.** ECP5-white-rabbit went through its
    reviews and to its order files with none at all, because each check looked at what was there (2026-12-26). JLCPCB's pages, read that
    day: a 1 mm dot in a 2 mm opening, 5 mm from the edge (3.35 mm at the least), three in an L, on both faces if both
    are assembled, and a pair beside a ball grid of 0.8 mm or less ([its page](https://jlcpcb.com/blog/pcb-fiducials)).
- **Layer markers:** each copper layer's number in copper on that layer, all at one spot,
  so the fab (and anyone holding the board against a light) can tell the layer order
  (Rosenberg).
  - **On a board that also has drawn copper with a net (launch tapers as `gr_poly`), make the fiducials footprints, not drawn circles.** KiCad 10.0.7 plots the drawn shapes one after another
    and clears only the aperture's function between them, so a netless circle keeps the net name of the shape before it: BenchRF's three marks were called a jack's net in the Gerber
    file, which a fab's netlist test may take for an open. DRC, the board file and the picture show nothing. `Fiducial:Fiducial_1mm_Mask2mm`, board-only and left out of BOM and
    placement, gives no parity warning and is plotted with an empty net. (BenchRF, 2026-12-26, found before the order)
  - **KiCad plots a filled circle of no line width as two half rings, not as a flash** (10.0.7). A check that looks for flashes finds no mark, and one that asks "is there copper" passes a mark half gone. Put the plotted
    shapes in each 2 mm opening of the mask together, and ask for one piece, no hole in it, and a disc's area. (BenchPower `tools/plotted.py` marks, 2026-12-26)
  - **A drawn mark that has a net in the board file has been touched.** On a private radar receiver board a track ran 0.125 mm into a mark beside the FPGA; the circle took the track's net, and the
    next mark, clean itself, was plotted under that name. Ask three things of every mark: no net in the board file, no name (`%TO.N`) in force where the plot draws it (only `%TD*%` clears one, not
    `%TD.AperFunction*%`), and one piece of copper in its opening. (2026-12-26)
    - **Let the design rule check do the first of the three.** The mark's rule area kept only the pours out; with tracks and vias forbidden in it too,
      KiCad reports the same track as `items_not_allowed` (tried with the faulty track put back). The track came from a tool that lays a few nets again
      and has a list of obstacles of its own: the router knew the marks, the tool did not. Whatever is netless copper has to be in every such list.
  - **In a generated board, layer markers are netless graphics** (ECP5 build 31): a `gr_text` on each copper
    layer; drawn circles make fiducials the same way, with the exception above. No symbol, no parity warning, no BOM or CPL row. Both must be known
    to everything that places or routes: the placer's keep-out list, the router's
    obstacle grid (the fine-grid rebuild included) and the silkscreen's occupancy map,
    or a track or a label lands on them. Pick the spots by scanning the previous build
    for discs free of copper, silkscreen and courtyards on both sides; the slot band
    that the enclosure hides is a good home for the layer numbers (and for JLCPCB's
    order number), not for fiducials, which the assembler's camera must see.
  - **The pours must know the fiducials too.** A netless dot is only another piece of copper to a zone, so the
    pour fills to its clearance, 0.2 mm, inside a mask opening of 0.5 mm round the dot: a second bright ring for
    the camera. The placer and the router kept clear, DRC was clean, and nobody saw it until the plots were measured. Give each fiducial a
    rule area without pour on both outer layers, a little wider than the opening, and measure the plotted files: an
    opening that bares more than one piece of copper is the sign. (a BGA board, 2026-12-26; found before the order)
  - **Reserve the layer markers' spot in the floorplan, before placing.** After the route
    there may be no room (CostasLink-FMC rev B, 2026-12-16). On the routed 8-layer card,
    a scan found no 10 × 2.2 mm patch clear of tracks, pads and vias on every layer. That
    held even with the supply layer's pours ignored, because ground stitching vias fill
    every gap. So the markers could not go in without moving copper, after the order
    files were out. Put the spot in the floorplan's constants beside the fiducials, and
    put it in the placer's and router's keep-outs. Give it a rule area on every copper
    layer (no tracks, vias or pours), so that each digit can be seen against a light.

## Rule-based placement

- **Three hundred passives are placed by rule, not by hand, and the rules are the schematic's own**
  (CostasLink, 2026-10-09, gen/placement.py): a shunt stands perpendicular at the pin it serves, outside
  the chip's courtyard, its signal pad nearest the chip; a series part lies on the line between the two
  pads it joins; a part whose far end's net has nothing placed yet hangs off its known end and becomes
  the next part's anchor; a capacitor between a rail and ground belongs to the chip the SCHEMATIC drew
  it beside (the netlist cannot say: read the sheets' symbol positions and take the nearest chip on that
  rail on the same sheet); a part hangs off a chip pin, then a placed passive, then a jumper, and off a
  40-pin connector last.  Then push apart until no courtyards overlap (outward first, then sideways,
  then a spiral), report what stayed overlapping, and draw the plan (courtyards, pads, designators) to
  look at BEFORE KiCad: the picture found the socket mirrored and the USB-C turned into the board,
  which the overlap count could not.
- **A series part placed at the midpoint of a long line strands it under whatever is there**
  (CostasLink, 2026-10-09).  The rule "a series part lies on the line between the two pads it joins"
  put the slow Q stage's 1 k resistors in the middle of a 32 mm run, under the RX synthesizer, and the
  resolver could not push them out of its fan band.  When a two-terminal part's two ends are far apart
  the placement is wrong, not the part: move the destination (the slow comparators went under their
  stage, 5 mm away) and the rule works again.  Print the span of every rule-placed series part and
  look at the long ones.
- **A hand anchor keyed by reference follows the number, not the part.** References are handed out
  in drawing order, so adding one part to a schematic helper renumbers every part drawn after it
  on that sheet. CostasLink's Q arm gained a trim resistor in Response 14, and its two anchored
  feedback resistors slid to R117 and R118. The anchor for "R116" then placed the new trim where a
  feedback resistor belonged, and the routing failed there. After any schematic change, check each
  anchored passive's value and nets against what its anchor's comment says it is. Better, give the
  parts you anchor explicit references in the generator.
- **Check that every shunt's signal pad is the one nearer its chip, in code, after placing**
  (CostasLink, 2026-10-09, Response 9).  The rule that turns a two-terminal part to stand at a pin
  had its sense inverted for parts above or below a chip (KiCad's rot 90 puts local -x at +y, i.e.
  below), so every rail capacitor and every shunt on a chip's top or bottom row faced the pin with
  its GROUND pad, and the fan-out planner then reported "C126.2 GND" in front of pin after pin.
  The picture of the plan could not show it (a 0402 looks the same either way round); a six-line
  check that measures both pads' distances to the pin found 65 of 65 wrong, and 0 after the fix.
  Any rule that orients a part by a case split needs a measurement after it, not a reading of it.

**A generated board that will not route: placement first** (CostasLink-FMC, Prompts 13 and 15, 2026-11-26; 688 parts
on a 120 × 68.5 mm six-layer FMC module). Its routing went from 84 nets in pieces to 40 by changing the placement
and the planned copper, not the router:
- **Measure the placement before routing it.** For every two-pin part, the distance to the nearest other part on
  any of its signal nets (`tools/placement_spread.py`). 155 of 388 were more than 5 mm away, 26 more than 20 mm:
  every one a long net across the board. A bigger board (140 mm) routed no better: the walls were local.

- **A floorplan's anchors go stale when a fixed part moves.** The vertical jacks were spread for a torque wrench after
  the anchors round them were drawn; the anchors then overlapped by 1,435 mm², and the legalizer threw 51 anchored
  chips 1-23 mm. The passives' places, worked out from the anchors, stayed behind. (CostasLink-FMC, 2026-11-26)
  - Move each passive with its chip's displacement in the legalizer.
  - Let small resistors, capacitors, inductors and beads off the 50 Ω nets take the back face where the front's
    nearest free spot is further away (0.8 mm of distance is worth a via).
  - Place the chips by annealing from the anchors (`gen/chip_place.py`): wire length through series parts (a
    resistor between two signal nets joins them), local supplies at a third, 50 Ω-class nets at four times, room
    for each chip's passives, the fixed parts and edge as walls, and a spring of 1 per mm back to the anchor. Start
    cold (about three millimetres of wire): a start at the overlap's own scale let every chip wander 50-70 mm.
    Keep the switchers' hot loops and the input protection on their hand anchors.
- **A greedy legalizer beats pushing apart.** Pairwise push-apart of 687 parts left 418 overlaps after 400
  rounds; placing chips first, then each passive in the model's order at the nearest free spot to where its rule
  puts it (a 0.2 mm spiral, both axes tried), left none in 20 s. (CostasLink-FMC, 2026-11-25)
- **An annealer places by wire length, and wire length does not know what is noisy.** It put a charge pump 8 mm from
  the demodulator, a VCXO 18 mm from its synthesizer with 70 mm of control line through the logic, and nine
  comparators over 30 mm. Place every chip on a hand anchor by function, and let the program only make the
  passives fit. Run it with the annealing off once the anchors are deliberate: at one per millimetre of spring it
  still moved chips 30 mm, and swapped two of them. (CostasLink-FMC, 2026-11-26)
  It also stood an I2C pull-up inside the pour of a 6 V converter's switch node, and every rule passed. List the foreign pads inside each switching pour before routing.
  (DroneSAR-D, 2026-12-25)
- **For a block of 15 to 45 parts, annealing works well, if the rules name the few distances that matter.** (BenchPower,
  2026-12-23) A repeated block is solved once as a tile and copied: the anchors and keep-outs given by hand, a weighted
  spring from a pad to a pad for each short connection (gate, sense, bootstrap, bypass), no overlap of courtyards, 60
  to 90 starts in parallel, the best kept in a file with a hash of its rules. 20 s to 3 minutes a tile; 13 tiles hold
  a thousand parts, and the bypass and Kelvin checks passed on what it gave.
  - **Do not solve a good tile again to add a part.** Three late parts gave a new arrangement each time, 5 % better by
    its own cost and worse for the copper planned over it: twice it cut a 5 A lane. List the free spots by distance
    to the pins the part serves, and put it in one (a 40-line script).
  - **Include the fixed parts just outside each region,** or the parts pull towards nothing. (a private radio project, 2026-12-30)
- **Report every anchored part the placer moved off its anchor.** An anchor that does not fit (5.9 mm of pads in a
  6.4 mm gap between two jacks) is not an error to a legalizer: the chip went 3.8 mm into a row of drivers, a latency
  line ran under its body, and two nets failed on every route for days. The same report found three of four status
  LEDs pulled out of their row at the board's edge. Since CostasLink-FMC rev B (2026-12-01) a part more than 5 mm
  off its anchor also stops the run: see "'Anchored parts moved off their anchors' must stop the run, not scroll
  past". (CostasLink-FMC, 2026-11-27)
  - **Then ask why it moved them, before fixing them in place.** I took the LEDs for parts drawn toward their pins,
    fixed them in the row, and routed for two hours: the row crossed a mounting hole's pad, which is what the placer
    had been moving them off. One LED was shorted to the hole. A placer's "moved" line is a finding about the
    anchor until shown otherwise, and the placement step now stops when a part stands on a hole or a fiducial.
- **A chip that has a hand-placed cell is fixed in place.** The cell is laid about the chip's anchor; if the
  legaliser then moves the chip, the cell stays behind (a reference capacitor was 6 mm from its DAC, under
  another chip). And a cell part must clear its own chip's courtyard and every lane, or it is the chip that moves. (CostasLink-FMC, 2026-11-27)
- **Anchors go stale.** A second case of "A floorplan's anchors go stale when a fixed part moves": a level
  translator and an oscillator anchored two days earlier stood against an ADC's analog pins after the ADC was
  turned, and its reference capacitors were 6 mm out beyond them. When a chip is
  moved or turned, look again at everything anchored within a centimetre of it. (CostasLink-FMC, 2026-11-27)
- **"Anchored parts moved off their anchors" must stop the run, not scroll past** (CostasLink-FMC rev B, 2026-12-01).
  A comment added at the end of one floorplan line, `"U101": (...),  # on the back ...`, swallowed the two anchors
  written after it on the same line. The two chips they placed drifted onto the TCXO's place. The TCXO, a DAC and
  an inverter were then pushed 5 to 12.6 mm off theirs. One DAC's SPI pin ended up walled in by a regulator's
  pins, and two full routes ended with that net in pieces. Every run's log said "U932 12.6 mm", and nobody read it.
  The generator now refuses to route when any anchored part lands more than 5 mm off its anchor. Two rules:
  - never put a comment at the end of a line that holds more than one dict entry;
  - read the placer's moved list after every floorplan edit.
- **Placer boxes that include the courtyard's line width; a placement-only run before every long route** (same day).
  Offsets computed from the courtyard's outline (an 0402's 0.46 mm half-height) left five overlaps; the placer's
  boxes add half the 0.05 mm line (0.505). A run that stops after placement and the planned copper takes 5 minutes
  and catches overlaps and keep-out breaches before an 80-minute route. (CostasLink-FMC rev B, 2026-12-09)
- **A free patch for a part means free of the copper laid before it too, and a crossing track has no end inside**
  (same day). The EEPROM's first new place, 12 mm from its pins, was free of courtyards and of every track that
  ended inside it. Eight LVDS pairs, routed first and frozen, ran straight across it on the same face and between the
  SOIC's two rows of pins. That is legal copper under a body, but it walled three of the part's nets in, and the route
  left them in pieces. Search for a place against the courtyards and the frozen nets' copper, clipping each segment to
  the box, and run the placement-only pass before the long route. (CostasLink-FMC rev B, 2026-12-09)
- **A legalizer's small move can split a chip from its cell** (same day). A comparator's anchor moved 0.5 mm. The
  legalizer set the chip back 0.2 mm, under the 0.3 mm it reports, and the chip's cell stayed at the anchor. The via
  in the chip's pad then met a capacitor on the back. Anchor a chip where it lands, and compare the chip with its
  cell, not with the anchor. (CostasLink-FMC D+2, 2026-12-16)

## Keep-outs in the placer

- **Planned copper taken as the placer's keep-out must not vanish because a part is not placed yet**
  (DroneChirp-TXR RC3, 2026-12-01). The row function read the pad positions of parts that the same pass
  placed later, raised KeyError, and the caller's `except KeyError: pass` dropped every row silently: a
  capacitor landed on the heater bus's escape line. Draw rows round anchored parts (fixed x, y, turn,
  face), let the row function return its rows when a part is not yet placed, check positions only when
  routing, and print the keep-out count so an empty list shows.
- **Reserve every labelled connector's name-and-limit strip in the placer, not only the edge
  rows.**  CostasLink's REF OUT jack (J108) was in no label row, so nothing kept its strip clear;
  when build 18's reshuffle moved a tap resistor under its name, the silkscreen found no place for
  "25 MHz, 1.6 Vpp/50R" and the release's label gate failed.
- **Keep a band round every fine-pitch chip free of parts, in the placement, before any fan-out is
  planned** (CostasLink, 2026-10-09).  OWLternating Current's fan reported the pins it could not
  serve and the parts were moved by hand; with 25 chips that is a day.  Give the placer the rule:
  a chip of 16 pads or more owns a band (1.8 mm beyond its courtyard) that no part may stand in; its
  own shunts are placed just outside the band, and the resolver pushes everything else out.  The fan's
  vias then always have the room they need, and the fan's "why" list shrinks to the parts placed
  before the rule existed.
- **The band holds on the OTHER face too: no part straight under or over a fine-pitch chip's pin field**
  (DroneChirp-TXR RC3, 2026-12-02).  A through via meets both faces, so a 0402 on B under a QFN's pin row on F takes
  every via spot those pins have, and a part on F over a B chip does the same to it.  A nearest-spot placer ("put the
  pull-up at the pin it serves") does this by itself: it found the B side free under a PLL and a pMCU and put pulls,
  filter parts and a converter's caps there, and 23 nets were left in pieces in all 8 seeds of a campaign.  The
  diagnosis that found it was a trial route of each failed net ALONE on the planned board, naming for each walled-in
  pocket what bans each via spot (0 of 600 cells free; banned by the other face's pads).  Give the placer the rule
  (keep off a 10-pad-or-more chip's courtyard + 1 mm on the other face, unless no other spot is left, and say so);
  a decoupling capacitor under its own chip is the one case to allow on purpose, with its vias planned.
- **Keep the 50 Ω runs between fixed parts free of every other part.** A line is not a part, so the annealer and the
  legalizer put the RF detector on the line between the last gain stage and the balun, and the line went round it
  at 0.15 mm. Make each straight run between two fixed pads of a 50 Ω net a keep-out ±0.9 mm wide before placing. (CostasLink-FMC, 2026-11-26)
- **Check every placement candidate against the outline before offering it** (DroneChirp-TXR RC3, 2026-12-10). The
  thermal gate's model takes a heater position as a point and computes a result for any point, on the board or off it.
  A "cold-end corner" offered to the owner as a site for Q501 was the cutaway beside the tongue, outside the board. The
  owner chose it before the error was found. Test candidates against the board outline, its slots and its cutaways in
  the script that generates them, and draw the shortlist on the board.
- **Give a regulator cluster the room its parts need before adding to it.** An 8 mm cold-end strip held three LDOs.
  Adding their telemetry shunts made the automatic placer push an NR/SS capacitor 12 mm away, into the heated zone.
  Check that every part of a regulator stays in its region, and move the slot rather than accept a scattered cluster. (DroneChirp-TXR, 2026-11-22)
- **Keep the general placer out of RF areas, and DRC every planned build.** Pushed by collisions, it had parked
  control-line capacitors between DroneChirp-TXR's filter rows and a 1206 heater sense resistor across the high band's
  line, which would have shorted it to ground. A top-layer keep-out over each bank (placement.BANK_KEEP), and the same
  keep-out for the router after the switches' fan-outs, fixed both. (DroneChirp-TXR, 2026-11-22)
- **Bottom parts block through-vias.** A TMP1075 and a heater resistor on the bottom under the GHz rows left no room for
  seven arm ground vias. Reserve the bottom under any via field (placement.BANK_KEEP_BOTTOM), and give the thermal
  search the same keep-out. (DroneChirp-TXR, 2026-11-22)
- **Mirror a differential pair's legs by hand.** The flip-flop's Q and Q-bar DC blocks were 3.9 and 4.6 mm out to
  either side (2.7 mm of skew), with Q's feed choke 7 mm from its node. Hand-placed (placement.ff_legs), the two
  blocks straddle the pins 2.05 mm apart, each choke lies outward from its block's pad, and each tap stands beside the
  chip's courtyard above it. (DroneChirp-TXR, 2026-11-22)
- **Keep the connector's pad field free on the top face too.** A back-side connector's lines go down through vias
  next to its pads; parts above it block the via spots. A keep-out over the field, in the placer. (CostasLink-FMC, 2026-11-25)
