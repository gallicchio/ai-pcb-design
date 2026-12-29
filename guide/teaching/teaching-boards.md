# Boards for learners and children

## Toy safety

The Halloween board is for a young child (2026-10-07).

- **Magnets:** two swallowed neodymium magnets can pinch through the intestine. The US
  toy rules (ASTM F963, through 16 CFR 1250; 16 CFR 1262 for other magnet products)
  target magnets that fit the small-parts cylinder (31.7 mm) and have a flux index of
  50 kG²·mm² or more, which is every useful NdFeB magnet (even a 2 × 1 mm N52 disc
  scores about 81). Encapsulate each one completely in a part too big for the cylinder:
  print it in (pause the print and drop it in) rather than glue it into a pocket. For
  ages 3-8 the part must keep it after soaking, drops, 4 in·lbf of torque, a 15 lbf
  pull and a 30 lbf squeeze (F963's use-and-abuse tests).
- **Small parts:** nothing that fits the small-parts cylinder may come loose. That
  includes the printed piece that holds a magnet: a snap-on cap of 25 × 13 × 6 mm with
  0.8 mm hooks is a small part with a hazardous magnet in it (OWL, Grok's review,
  2026-10-09); glue it to the board it sits on, or make it too big for the cylinder.
- **A ball or an egg has a wider gauge than a small part.** For children under three the hole is 44.4 mm (1.75 in), and "ball" takes in the ovoid
  (16 CFR 1500.18(a)(17), read 2026-12-24). A 34 mm egg passed the cylinder test and was called "too big to swallow"; it is not
  (EGGdy Currents). Say the age on the board.
- **Read the warning on the finished toy, as it stands on the table.** The magnet warning was on the back, and the printed cover hid it:
  put it on the top, and on the cover (EGGdy Currents, 2026-12-24).
- **Bare metal a child is told to touch** (a theremin's gold antenna) is an ESD path
  straight into whatever gate it reaches: an ESD diode at the pad (a sub-picofarad one,
  so a capacitive sensor hardly notices) and a series resistor to the gate (OWL,
  2026-10-09). A hardware ceiling on the speaker (the amplifier's gain) keeps a toy
  under 85 dB whatever the firmware does; snapped mouse-bite edges get sanded before the
  board is handed over.
- **Look up a small speaker's lowest resonance before choosing a tune's octave.** The 23 mm GSPK2307P resonates at 1700 Hz (its sheet, 20 % either way),
  and "Happy Birthday" as it is sung runs from 392 to 784 Hz: its lowest note would come to about 52 dB(A) at half a metre, under a talking voice. An octave up it is 63.
  (HappyBFieldDay, 2026-12-26, `sim/speaker/loudness.py`; computed, not measured)
- **LEDs of different colours on equal currents are not equally bright.** At 3.3 mA a stocked green 0805 (175 to 430 mcd at 5 mA) gives ten times the light of the red
  and the yellow (about 110 mcd at 20 mA). Put each colour's millicandela and its test current in the table the firmware's LED map is written from, and scale the bright ones
  down there: the firmware cannot turn the dim ones up. (HappyBFieldDay, 2026-12-26; from data sheets, not yet seen)
- **"No hotter than 45 C" is a claim about the air round the board. Say which air, and ask what a blanket does.** With half the cooling the same board
  reached 55 in the model. The controller's own thermometer can stop the load for nothing; treat a reading no room can give as hot.
  (Hertz to Heart, 2026-12-24, computed)
- **Violet and UV LEDs** (420 nm and below) are a blue-light hazard. Keep their radiant
  power low, diffuse them, point them away from eyes, prefer 400-410 nm to 365-395 nm,
  and read the datasheet's IEC 62471 risk group (the cheap ones give none). 395 nm
  looks dim, so the blink reflex does not protect; and 62471 rates exposure at 200 mm,
  where a child's eye at 2 cm gets about a hundred times more.
- **Heat:** anything a hand can reach stays below about 45 °C, coils and regulators
  included. Where the hardware could exceed it, a temperature sensor and the firmware
  enforce it. Better, size the hardware so that it cannot, and check the surface of the smallest parts, not
  only the big ones: on Hertz to Heart (2026-12-24) the offenders were two SOD-123 zeners well inside
  their rating, and the resistor that sets an LED driver's current (`sim/physics/heat.py` there).
- **Edges and finish:** rounded corners and no sharp tabs; a lead-free finish (ENIG or
  lead-free HASL) on a board that will be handled.
- **Power:** a certified wall adapter at a safe extra-low voltage (12 V), a fuse on the
  board, and nothing exposed where a dropped hairpin could short the supply.

## Parts left for a child to solder

Asked for while three holiday boards were planned (2026-12-23). A request and a plan: none of
these boards is built yet, so the how-to below is untried.

- **Leave a set of big LEDs unfitted for the child and the parent to solder, and keep every one
  of them a part JLCPCB could have fitted.** Jason (2026-12-23): "Part of the design should be
  large surface mount LEDs (at least 0603) that we can solder together ... Most of each board
  should be assembled by JLCPCB, and all of it should be capable of being assembled by them,
  but we'll mark some set of LEDs as 'do not populate'". This is the one standing exception to
  "Nothing hand-soldered" (`guide/manufacturing/`): the soldering is the point. So:
  - every such LED has its order code and footprint like any other part, is marked do-not-fit,
    and is listed in a hand-solder list that is ordered with the boards (loose LEDs come in cut
    tape: buy three times the count);
  - 0603 is the floor, not the target: 1206 or a PLCC-2 (3.5 x 2.8 mm) is easier to hold with
    tweezers and to see, and its polarity mark can be printed 2 mm tall beside it;
  - the board works with none of them fitted, and the checks run both ways ("check the board
    as built, with every DNP part off", `guide/verification/gates.md`);
  - drive each from a constant-current output, one LED an output, so that any colour may go on
    any pad and a reversed LED stays dark and harms nothing;
  - keep them away from fine-pitch parts and tall parts, on the side with the art, and give the
    iron room: no part within 3 mm that a slipped tip would lift.

## Silkscreen as the schematic

- **SOT-23 geometry decides the transistor's rotation** (op-amp board, 2026-10-24). KiCad's SOT-23
  pads are 1.475 x 0.6 mm with a 0.4 mm gap between the rows, so nothing routes under the body between
  them, but the lone pad (3, collector) faces a 1.3 mm gap between the two same-side pads (1 base,
  2 emitter). To draw a transistor the way the schematic does, place it at rotation 90 (collector up,
  base lower-left, emitter lower-right) and run the collector wire straight up between nothing; mirror
  to rotation 270 when the base arrives from the right (the + input's Q2, the sink's Q6 with its
  divider on the right). Every wire then leaves a pad in the symbol's own direction and the silkscreen
  emitter arrow can be derived from the real emitter wire.
- **Copper follows the drawn wire.** On a board whose silkscreen is the schematic, the generator takes
  one list of wires (net, points, width) and draws each both as F.Cu track and as F.SilkS line, so the
  picture *is* the netlist. Crossings are "hops": the crossing track dives to B.Cu between two vias and
  the silkscreen draws a half-circle arc over the other wire, as a textbook draws a jump. No front pour:
  fill would bury the drawing, and a 2-layer board with a solid back ground plane needs none. Three hops
  on a 100 x 100 mm six-transistor board; plan the floorplan (inputs left, output right, rails top and
  bottom as lines) to keep it there. (op-amp board, 2026-10-24)
- **For people who have never seen the material, every label is a word** (Jason, op-amp board,
  2026-10-24: "'tail' should indicate that the transistor is there to make a constant current source.
  Other labels like 'comp' should be full words, even if they need to be rotated. This is for people who
  have never seen this material."). No "COMP.", no "1 cap / 2 no 1k": "COMPENSATION", "1: 100pF + 1k",
  "2: no 1k", "CURRENT SOURCE" standing up the side of the TAIL box when it has no room across. Rotate
  a title rather than abbreviate it.
- **A wire crossing a box's title band gets a jog, not the title an abbreviation** (op-amp board):
  Q4's collector could not run straight up to +15 V without splitting "PUSH-PULL FOLLOWER", so it
  steps 4 mm sideways just above the circle, rises along the box's edge and hops under the bus. The
  jog is a cost in schematic fidelity paid once; an abbreviated or missing stage name is paid by every
  student.
- **Nothing sits on a box edge.** The box generator clips its dashes round every courtyard, so a
  part whose courtyard straddles an edge erases a whole run of it: the op-amp board's FEEDBACK
  switch sat 0.2 mm below the limiter box and the bottom of one box and the top of the next both
  vanished (Jason: "There is a component right on the border ... that prevents the bottom of the
  'OUTPUT CURRENT LIMIT' box and the top of the 'FEEDBACK' box from being drawn"). Leave a clear band
  of 1 mm or more between boxes, and run any bus that joins two boxes along that band (the limiter's
  two diode returns go round the outside of the push-pull box, above and below), never through a
  third box.
- **Dashed boxes around the stages, named as the book names them** (Jason, op-amp board: "draw boxes
  with labels around things like 'difference amplifier' and 'push pull emitter follower' or however the
  book explains it"), with the stage's gain in the title ("x11", "x30", "x1"). The box generator clips
  its dashes around pads, courtyards and the wires that cross its edges.
- **Grounds point down, except where ground really is above** (Jason, op-amp board: "Move things
  around so that the ground symbols always point down. The exception ... might be for the decoupling
  capacitors for the -15V, where ground really is above -15V"). A part that returns to ground hangs
  down from its rail: the divider under the output line, the +15 V lamp down from the top rail, the
  -15 V lamp up from the bottom rail with its symbol pointing up. A ground stub may be a path (pad,
  corner, via) so the symbol can hang down beside a connector body instead of pointing sideways
  out of it.
- **A signal that must cross every stage goes on the back as a dashed line** (POSITION
  from the plant terminal back to the LOOP switch): a net label with a route.  Everything
  else stays a drawn front wire. (PID motor board, 2026-10-24/26)
- **A three-pin slide switch with the pins on one edge (MSK12C02) traps its common pin.**
  Pin 2 sits between 1 and 3 on the same edge: with the body horizontal (rot 0/180) the two
  outer wires go up and turn away left and right and the common goes straight up between
  them; with the body vertical the outer wires must leave up and down.  So choose the
  schematic's pole assignment for the board: pole 3 (the upper pin at rot 90) = "into the
  sum", pole 1 (lower) = "off"; and put the D-capacitor selector *before* its two capacitors
  so its common faces the ERROR column.  The datasheet draws pin 2 common; which travel
  closes which pole was first put down as not shown and unverified, and has since been read
  from the drawing's section: the slider toward pin 1 closes pin 1 ("A slide switch's travel
  can be read from the data sheet's section", `guide/parts/sourcing-and-choosing.md`).  It
  stays on the DOA list as an ohmmeter check on the first board. (PID motor board, 2026-10-24/26)
- **Grounds pointing up are allowed when the geometry forces it:** the difference
  amplifier's 100k from the + input to ground has no room below the + row (the − row is 6
  mm under it), so it stands above with its symbol up, like the −15 V decoupling exception. (PID motor board, 2026-10-24/26)
- **Dashed back-run silk is silk**: it collides with text, footprint outlines and pads like
  any line.  Route it under part bodies only where their silk is clear (between the
  terminals' pins and the parts above them), and keep probe loops off it. (PID motor board, 2026-10-24/26)
- **An NPN/PNP push-pull in one unmirrorable package needs one crossing.**  Turning the PNP
  180° keeps its B, C, E in the same cyclic order as the NPN's, while the schematic's PNP is
  mirrored, so the wire from BASES to the PNP's base must cross the PNP's emitter wire or go
  round its collector pour.  With big pours, plan one hop under the emitter wire beside the
  emitter resistor and leave room for its two vias. (PID motor board, 2026-10-24/26)
- **A book circuit as a lab instrument: say what it is good for, circuit by circuit** (op-amp board,
  2026-10-24). Jason: "I want to show students that opamps aren't magic (just made of transistors) ...
  Could this be used for the first few circuits in lab 6 and 7 and maybe even 8?" Read the actual lab
  circuits out of the book's PDF (`pdftotext -layout`, then the section headings) and judge each one
  against the amplifier's real numbers: a 0.7 mA BJT pair has ~2 µA of input bias current, so the
  photodiode converter's 10 MΩ and the integrator's 10 MΩ leak are out, the 100 kΩ phototransistor
  version and a 1 µF integrator are in, and the output has no current limit where the LF411 has 25 mA.
  Jason, on being told: "Being a 'bad' integrator isn't the end of the world ... As long as it doesn't
  run away in a tiny fraction of a second (and can't be fixed with a bigger capacitor), I'm perfectly
  happy with a 'not very good op-amp' that is made of real discrete transistors that the students can
  see and poke at." Non-idealities are the lesson; a dead output transistor is not. Put the verdicts in
  the handbook and the bias current and the missing current limit on the back of the board.
- **Draw what is inside a module.**  A diode-ring mixer in a ceramic case is a white box; its two baluns and ring of
  four diodes drawn beside it on the silk (`Tile.draw_line`, `draw_arc`) are the lesson.  Check the drawing's topology
  on a high-resolution render: the ring runs A to C to B to D, the LO across one opposite pair, the RF across the other. (AMOD and RF-MOD, 2026-10-28)

## Tutorials and slides made from a design

- **Before a tutorial goes in front of specialists, have somebody who did not write it hold every sentence against the code and the data sheets. A script that
  recomputes its numbers is not enough: it shares their assumptions.** DroneSAR's three tutorials had some 200 numbers recomputed by a script at every change, all right;
  two fresh readers still found 47 sentences wrong or loose (2026-12-29). The page said that the sweep climbs in 100,000 steps of 2.65 kHz, and the script agreed, because
  it too took one step for each phase comparison; the driver's registers make 50,000 of 5.3 kHz. So:
  - take a number from what is written into the chip (the driver's own registers, the gateware's constants), not from the simulation's parameters;
  - ask of each explanation what else it would imply: "echoes add up because every sweep starts with the same phase" sounded right, and the mixer takes that phase out;
  - look twice at "every", "always", "exactly" and at what a program is said to record or use: a power figure in each packet was called the empty side's, and no program read it;
  - where a picture draws a part as ideal (a balun, a splitter), say so in the picture.

## Schematic symbols drawn in silk

- **A transistor symbol a novice can read** (op-amp board, after Jason, twice: "the arrows on your
  transistor symbols aren't that great. They need to be inside of the circles. It should be very
  obvious ... whether it's NPN or PNP, and which pin is the emitter, base, and collector"; then "The
  vertical line where the base comes in, the emitter arrow, and the collector's line should all be
  more well within the circle. Maybe the circle just needs to be bigger. The 'E', 'B', and 'C' labels
  can be inside of the circle. The 3 SMT pads themselves also awkwardly connect to the symbol lines
  ... make them much thinner than the lines for the symbol itself"). What works, round a SOT-23
  (`gen_pcb.q_geometry` on the op-amp board): a circle of r 4.0 mm (0.25 mm line) centred on the
  package; the base bar 2.2 mm from the centre on the side the base wire arrives from, 2.8 mm long,
  0.55 mm wide; the base lead from the circle to the bar; the collector and emitter legs (0.45 mm)
  leaving the bar's two ends at 45 degrees, turning vertical at 3.6 mm and leaving the circle at the
  top and bottom directly above and below the package, so the wires outside are straight; a filled
  arrowhead on the emitter leg, at its outer end pointing out for an NPN, against the bar pointing
  in for a PNP; B, C and E in 0.8 mm letters inside the circle, in the three empty corners; and a
  0.16 mm hairline from each pad to its lead, square on to the leg, with the copper under the
  hairline and under the lead out to the circle, so the wire, the symbol and the pad are one
  conductor. Everything in a frame with the bar on the left and the collector up, mirrored per part
  (base side, NPN/PNP), with the wires ending where the leads leave the circle (resolve a transistor
  pad in a wire to that point, not to the pad). The symbol replaces the footprint's own outline
  (drop its F.SilkS items; set `lib_footprint_mismatch` to ignore) and the wire clipper treats the
  circle as a keep-out so the wire stops at the ring. Turn the package so the base pad is on the
  bar's side, always: rotation 90 (lone pad up) for an NPN with the base from the left, 270 for one
  with the base from the right, and 90 for a PNP, whose lone collector pad then sits under the
  emitter leg and gets a hairline running down between the other two pads. The other arrangements
  put a pad where its copper cannot reach without crossing another lead (the 0.4 mm gap between the
  lone pad and the pair is impassable; the 1.3 mm gap between the pair is not). A wire must reach
  the circle square on, along the lead's line: a riser that touches the ring tangentially looks
  wrong, so a base that comes from below turns horizontal 1.4 mm before the ring. One type legend
  ("Q1 Q2 Q4 Q6 Q7 = 2N3904 NPN") in the title band beats eight captions fighting for room.
- **An op-amp in SOT-23-5 is drawn + on top.**  Pin 1 (+IN) is the upper-left pad, pin 3
  (−IN) the lower-left, so a triangle round the package has + above − whatever the book
  does; feed the − network from below and put the feedback row under the triangle. (PID motor board, 2026-10-24/26)
- **V− of a SOT-23-5 is trapped.**  Pin 2 sits between the two inputs; no front copper can
  leave the triangle from it.  Take it to the back through a via *inside* the triangle,
  surface it just under the triangle's bottom edge as a "−15 V" flag with the bypass
  capacitor hanging from it, and join the flags with a back trunk.  The sheet draws a power
  symbol at each op-amp; the board can too.  Draw the hairline from pad 2 to the via dashed. (PID motor board, 2026-10-24/26)
- **A DPAK symbol.**  KiCad's TO-252-2 has the base and emitter pads 2 mm below the tab, in
  line; a 45-degree emitter leg from a bar beside the tab cannot pass between the tab and
  the base pad with silkscreen clearance.  What fits: the circle r 8.2 centred 1.5 mm
  toward the tab, the bar 4.5 mm out, legs at 33 degrees (BH 3.25, bend 6.17), the base
  hairline running horizontally from the pad to the bar's line and the bar extended down to
  it, the emitter hairline just below its pad across to the leg's vertical, the E letter
  between the tab and the emitter pad, the collector lead 2 mm wide into a pour that stops
  outside the circle.  Two DPAKs in a push-pull with 2512 sense resistors between them need
  the circles 32 mm apart centre to centre. (PID motor board, 2026-10-24/26)
- **A D2PAK is too big to draw round.**  Its tab (10.8 x 9.4 mm) fills any circle that
  holds it.  Draw the transistor's circle round the two leads and let the tab cap it (the
  arc stops at the tab's silk clearance); run the base lead straight through the base pad
  into a bar between the leads; end the collector leg at the tab.  The pour round the tab,
  on the collector's net, then reads as the collector. (PID motor board, 2026-10-24/26)
- **A drawn symbol replaces the footprint's own outline** (op-amp board, 2026-10-24). KiCad's SOT-23
  prints a rectangle round the package; inside a hand-drawn transistor symbol it reads as a fourth
  lead. Remove the footprint's F.SilkS graphics in pcbnew (`fp.GraphicalItems()`, `fp.Remove`) when the
  symbol is drawn, and set `lib_footprint_mismatch` to ignore in the project's rule severities with the
  reason in a comment, because DRC otherwise reports every edited footprint as differing from its
  library copy. Jason's reaction to the first version, with the outline and shallow leads: "Those
  transistor symbols are still really confusing. They don't look like the transistor symbols in the Art
  of Electronics. Isn't the arrow always the emitter?" The arrow is always the emitter; the legs leave
  the bar near its ends at about 30 degrees, and the package sits between them.

## Probe loops on lab boards

- **A loop that sits on a labelled rail needs no label of its own**; "+15V" printed beside a loop on the
  line already marked "+15 V" is one more thing to dodge in the band above the rail. (op-amp board)
- **Probe-ability beats the PCB price on a low-volume board.**  Jason, on 170 x 120 mm
  against the 100 x 100 discount: "I'd rather keep the ability to probe than save a few
  dollars.  Not every student needs one of these boards, whereas every student needs an
  op-amp board."  Shrink a board every student gets; let a lab-station board be big. (PID motor board, 2026-10-24/26)
- **A probe loop on every op-amp output**, and on the push-pull's bases, so the crossover
  jump (about 1.2 V as the output crosses zero) can be seen.  Where a loop's name has no room
  beside it, print it rotated 90 degrees between the parallel wires. (PID motor board, 2026-10-24/26)

## Lab module tiles

Tile boards: a 100 x 100 mm grid of 20 mm cells, every cell a circuit between two SMA jacks, the
silkscreen the schematic.  What the two boards taught, each a fault found by DRC or by the eye (AMOD-P and AMOD-A, 2026-10-25):

- **The 20 mm cell has a budget, and a switch and a FET take a third of it.** A powered tile with a
  slide switch (MSK12C02, 9 x 4.5 mm courtyard) along its left edge and a SOT-23 FET at its foot
  leaves 14 x 9 mm under the jacks for the circuit: one SOT-23-5 op amp and six passives, or one
  SOIC-16 and six 0402s.  (Those figures are from before the jacks moved into the checkerboard,
  2026-10-25; the room since then is in "The checkerboard leaves each cell two quarters, not a half".)
  Anything bigger (a DIP switch beside a SOIC, a second op amp, a loop with
  a label) goes, and the plan must say so before the layout starts. (AMOD-P and AMOD-A, 2026-10-25)
- **Two-port jacks in a checkerboard** (IN top-left, OUT bottom-right) keep a 20 mm grid's closest pair at 14.85 mm
  (one cell's diagonal; 15.2 across a gutter) instead of 10.5.  Decide it before the first tile: changing it later
  re-lays every tile (the jacks' move into the checkerboard, 2026-10-25). (RF-MOD and the Icepi Pmod adapter, 2026-10-25)

Twenty finished tiles were re-laid because their jacks stood 10.5 mm apart in rows; afterwards every pair on all
three boards was 14.85 mm or more.  What it taught (AMOD-P and AMOD-A, 2026-10-25):

- **The checkerboard leaves each cell two quarters, not a half.**  With jacks at the top-left and bottom-right
  (6.5 mm bodies, 7.1 mm courtyards) the circuit gets the top-right quarter (about 10.8 mm square) and the
  bottom-left one, which a powered tile's switch and FET mostly fill.  The signal runs on the anti-diagonal.  Plan
  every tile's parts against those two squares before choosing packages. (AMOD-P and AMOD-A, 2026-10-25)
- **A long part between diagonal jacks stands at 45 degrees.**  An HC-49S crystal (11 mm courtyard) fits on the
  diagonal with the jacks 0.5 mm further out; a ceramic resonator likewise.  JLCPCB places any angle; say so in the
  assembler's notes so nobody "corrects" it. (AMOD-P and AMOD-A, 2026-10-25)
- **A hand-soldered part must fit before it is offered.**  Jason allowed a hand-soldered AM tuning capacitor; a
  polyvaricon with its dial is about 20 mm square, a whole cell beside a jack.  The answer was a 2-way screw terminal
  beside the coil's, in parallel with the switched capacitors, for an external capacitor with a big knob. (AMOD and RF-MOD, 2026-10-28)
- **A part 4.4 x 5.4 mm cannot sit on the diagonal between a cell's two jacks.**  The checkerboard leaves the top-right
  and bottom-left quarters free; anything wider than about 3.5 mm goes in one of them. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
