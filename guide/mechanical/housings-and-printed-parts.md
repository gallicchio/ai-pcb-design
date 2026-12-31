# Housings, covers and printed parts

## Housings and collision checks

- **Enclosures.**
  - Design for a real one and check it against its **drawing**. ECP5 was 8 mm short of
    its Hammond extrusion, so the SMAs would not have reached the end plate (ECP5 #2).
  - Check part heights against the floor and slot positions (ECP5 #4).
  - **Heights with the plugs in, and the holes of one part against each other.** A script had proved length and width of a board in its box, and nobody asked for the third direction: 10 mm standoffs under a network jack of 13.3 mm and a supply
    plug of 28 with its wires' bend, 5 mm of room where the network plug goes in, and after the repair a bracket's hole on top of a standoff's. Now the script asks for all of them. (a private radar receiver board, 2026-12-26, found before the
    box was made)
  - **Ask for the vendor's 3D model, and slice it** (FreeCAD: `shape.common()` with thin
    boxes; a `BoundBox` of curved faces is loose, `distToShape` is exact). NorComp's
    plug model showed what its drawing does not: pins 1.0 mm wide for their first
    0.5 mm (a press fit in the recommended 1.00 mm hole), and the insulator flaring out
    in the last 0.1 mm under the flange, 0.13 mm from a housing opening drawn from the
    body's nominal size. Then put the vendor's model in the housing check itself, in the
    position assembly gives it, when the file is present.
  - **Follow the force through the screws.** A plate made 0.2 mm thinner than a plug's
    flange height, "so the flange always bears", left the board resting on the plug
    0.2 mm up, which the lid's screws would have pressed down, bending the board. Make
    the stack-up nominally exact and let the tolerances fall either way.
  - **Check each screw's length against its stack** (GPiBridge, 2026-10-06): from the
    head's seat, through every part it passes, to the tip, which must stop inside its
    pilot hole with thread enough to hold. The M2 x 10 first specified would have
    bottomed out 0.7 mm early in a 3.5 mm plate; M2 x 8 leaves 1.7 mm of thread and
    1.3 mm to spare. Compute it in the housing script and fail the build on a bad
    length. Size counterbores for the widest head that will be bought (an M2 pan head
    is up to 4.0 mm), as printed.
  - **Measure engraved text's strokes**, not its height. DejaVu Sans Bold at 2.6 mm has
    0.42 mm horizontal bars, under MJF's 0.5 mm guideline for engraved detail.
- **A soft heat pad is a spring: work out its force, and give the board a rest under the part.** A pad of 25 x 25 mm squeezed by a fifth pushes with
  43 N (a 6.2 W/mK type, from its maker's table). The first drawing of a heat strap squeezed its pads by a third, some 220 N on a board of 1.6 mm,
  which bends it. Its foot stood on washers: these set the gap, and break the heat's path. Whole metal sheets with paste set the gap and carry the
  heat. Drawing the strap to scale showed both faults. (a private radio project, 2026-12-31; computed from the data sheet)
- **Check every cover against the placement with a script:** each part's height, and each connector's mating plug. (DroneChirp, 2026-11-26)
  - **Let the script measure the heights; never type in "the tallest part".** EGGdyCurrents' check compared the cover with the USB socket's 3.26 mm and passed for five days, while two JST SH sockets (BM03B-SRSS-TB, 4.25 mm)
    stood through its 3.4 mm of air. Its `tools/parts_height.py` exports the board's parts as glTF and gives each one's height in 5 s; a part without a model fails. (2026-12-29, found by a reader who compared the files)
  - On the pod, the PETG cover's 7.0 mm roof ran 2.5 mm into its 9.65 mm GNSS SMA jacks, and nobody noticed for a
    whole round of release candidates. A checker (`mech/check_cover.py`) that exits 1 on any interference found it in
    minutes.
  - Draw the cover in the board's own coordinate frame. A left-handed .scad was harmless on a symmetric cover and put
    the GNSS notches on the wrong side of the forked board's.
- **A heated zone's cover has to seal.** Slits and connector notches let prop wash through, and about 50 mm^2 open at
  20 Pa costs several watts against a 9 W heater budget. Give every notch a foam wrap and every wall-to-board joint a
  gasket, and list them in the BOM notes. (DroneChirp, 2026-11-26)
- **Rebuild a cover's STLs after every .scad change, before any check reads them.** The pod's props and lugs went
  into its .scad while its STLs and its clearance check stayed a round old. (DroneChirp, 2026-12-01)
- **Include a plugged-in cable's overmold in a housing's collision check.** A hand-turned screw head beside a
  standing USB-C would have blocked the cable. (GPiBridge rev B, 2026-11-21)
  - **And put the whole screw into it, head, neck and thread, tight and backed out, against every solid, the board's connectors too.** The same board's check tested the heads
    against the lid and the cable, and only the shank against the parts. It said "no overlap" while the right-hand head stood 1.5 mm inside the USB-C's shell, one screw of the two whose places had set
    the board's width. The cure turned the connector and laid the board out again. `enclosure/housing_b.py` now tries four kinds of screw and proves itself on the old place of the
    connector. (GPiBridge rev B, found by an outside review, 2026-12-24; before an order)
  - **And check it against the board's own parts.** A mated JST-GH plug reaches 3 mm out over the board, only 0.39 mm above it (JST's "Assembly layout"). An
    0402 capacitor, 0.5 mm high, stood 1.3 mm in front of one header; the footprint's courtyard does not show it. The part is left off.
    (DroneChirp-TXR, 2026-12-24, found by a reviewer's eye; `mech/plug_check.py` now asks it of every connector)
- **A connector's flange hole may be the bore of a hollow rivet: cut the maker's 3D model through it before you write a drill size.** NorComp's 24-pin ribbon plug shows a 3.05 mm hole, too small
  for the M3.5 lock screws of an instrument. Our notes said to open it to 3.7 mm. The model has a steel eyelet there, 3.85 mm outside with a 4.8 mm rim: 3.7 mm leaves a skin of 0.08 mm that tears and
  turns with the drill. 4.1 to 4.2 mm takes the eyelet out whole. (GPiBridge rev B, 2026-12-26, from the model; not drilled yet)
- **A milled shell fits at the shop's default tolerance except for a few named sizes, and those are marked on the drawing.** Choose the nominal sizes so that ISO 2768-m at
  its worst still goes into the cage and round the board. The first draft claimed that for every size, and an outside review showed that a 0.45 mm latch
  post, the seat of a thermal pad and the board's seat cannot live with +-0.1: fifteen sizes now ask for +-0.05 or +-0.1. JLCCNC applies a tighter tolerance only where the drawing marks
  it, and breaks every outer edge by about 0.2 mm unless told not to (its help pages, 2026-12). Compute the worst case of each fit in the script that makes the part.
  (RabbitEars, 2026-12-24; not made yet.)
- **Test the path in by computer, with the parts on the board, not only the finished fit.** The first draft held the board perfectly and could not be entered with the edge jack
  soldered on. The second could, and one of its rails slid over a chip's pin 0.1 mm above the board; its check had moved the cover past a bare board.
  (RabbitEars, 2026-12-24, found by an outside review.)
- **A sliding part's stop is two flat faces, never the end of a slot.** A cutter leaves a slot's end round, a square tab stops 0.1 to 0.2 mm early on the radius, and whoever measures the slot
  measures to the bottom of the curve. Put nut, washer and screw heads into the collision model too: the same cover met the jack's washer exactly where it should have met its stop.
  (RabbitEars, 2026-12-24, found when the corrections were read again.)
- **Look up the washer, not only the screw head, before calling a mounting hole safe.** An M3 hole's ground pad of 6.4 mm covers a pan
  head and a standoff of 5.5 mm across flats. A plain M3 washer is 7 mm: on DroneChirp-TXR it would lie on a 5 V net and six signals,
  with only solder mask between. Its fitting notes now forbid a washer there; the next board gets a wider pad. (2026-12-24)
  **Do it on both sides of the board, and with the corners of a hexagon, not its flats.** A hexagonal metal spacer of 5 mm across the flats, on the
  lower side, would have reached 0.25 mm over a coin cell's 3 V land. That land is the cell's own pole, so no resistor limits the current. A round or
  plastic spacer there cures it. (a private radio project, 2026-12-31; computed from the board file, in review)
- **Before anything is printed, build the whole assembly as solids and test every pair for a clash, cables included; draw the pictures from the same solids.** Every part of each
  board as a box from its own file with a height from a table, connectors and bought modules from their makers' drawings, frame and clamps as drawn, each cable swept along its real
  path with its tightest bend measured. FreeCAD without a window does 200 bodies in half a minute, at each position a hinge allows. On a drone's pod it found, one evening, two antenna panels
  cutting the side plates, a converter inside a Raspberry Pi's memory card, two coaxial leads through each other and a kinked Ethernet lead; none showed in the numbers they were placed by.
  A render that is drawn from other bodies proves nothing. Plant faults: eight, each found. What it cannot see goes beside it in writing: tolerances, fingers, estimated heights.
  (DroneSAR, 2026-12-24; `mech/pod.py`, `mech/prove.py`)
  - **Two boards in one stack may be drawn in different frames** (one as seen from below). Turn it back in one place, where the file is read, and lay socket on header pin by pin before anything
    else is asked: read in the wrong frame, a sound board gave sixteen clashes.
  - **Put every dimension that is only estimated in the settings, and run the check once more with all of them wrong together to the bad side.** A bracket for an aircraft nobody had measured
    yet was drawn on six estimates; with four of them wrong at once it still cleared, so a tape measure will change numbers and not the shape. Name the one that has no slot to take it up
    (there: the drop) as the first to measure. (DroneSAR, 2026-12-25; `mech/x6.py`, `mech/prove.py`)
  - **Beside an antenna, ask what metal stands before its face and behind its feed, at each position the hinge allows.** Nothing touched, and the clash check passed, while a bracket's M3 screws stood 11 to 15 mm
    in front of two patch panels just outside their edge. Moving the bracket 15 mm cleared them. (DroneSAR, 2026-12-25)
  - **Test every cable against every solid.** Of two arms on one mast, one above the other, the upper one's cable has to pass the lower arm and its
    clamp, and a straight line down beside the mast goes through them. A rendering hardly shows it: the cable goes in at the top and comes out below.
    (a private radio project, 2026-12-30; found by such a test)
  - **A cable's way has one home, a list of corners: draw it, measure it and test it from there.** One script drew a cable and another measured it.
    The picture had it through a tube, the length had it on the wrong side, and each looked right alone. (a private radio project, 2026-12-30)
- **A sheet-metal cage has round inner corners.** A box with sharp long edges, sized to the cage's width and height, touches there first. Chamfer the long edges
  (SFP: up to R0.65, so 0.6 x 45 degrees). (RabbitEars, 2026-12-24.)

- **Derive a motion sensor's axes by script from the board file and the mechanics, never by looking at a drawing.** The board that carries it hangs face down in the stack, and "the parts look up" was believed for an hour. The test reads
  the footprint's place, side and turn, the data sheet's axes and the pod's own transform, and compares the result with the table in the firmware; a wrong sign puts metres into a path that is wanted to 3 mm. At the bench,
  tilt the whole pod by hand each way before the first flight. (DroneSAR, `processing/test_motion.py`, 2026-12-29)

## Bending modes under a printed cover

- **Estimate it with the cover on, and model how the cover reaches the frame, not only its mass.** (DroneChirp, 2026-12-01)
  - A printed cover held only by the board (zip ties, ledges) adds its mass and little stiffness. The pod's 143.5 mm
    span went from 87 Hz bare (holes pinned) to 60 Hz with such a cover, inside a multirotor's 50-200 Hz motor band.
  - Tie the cover to the board's own mounting screws (lugs on its ends, or the same standoffs). Its walls then carry
    their own weight as beams, several times stiffer than the board.
  - Then press the board against the cover at mid-span: a post with a silicone pad from each long side. The pod went
    to 137-182 Hz, the ECP5 to 153-197.
- **Don't count on printed ledges gripping the board's edge.** Report the range from "ledges loose" (only the pads
  and screws tie board to cover) to "gripped where the zip ties clamp". Without the pads, the loose case is the bare
  board. (DroneChirp, 2026-12-01)
- **A pod hung from its connector end needs a stiff far-end bracket:** 100 kN/m a hole or more. At 20 kN/m the pod
  lost a quarter of its frequency, and with the far end free it was a 15 Hz cantilever. (DroneChirp, 2026-12-01)
- **The tool:** a Kirchhoff plate with the parts as point masses and the cover's walls as beams read from its STLs
  (DroneChirp's `mech/modes.py`), checked against closed forms. Then tap-test board 1 with the cover on and the board
  held as it flies. Listen with a phone's microphone held off the cover, or a contact microphone under 2 g. Never lay
  the phone on the board: it weighs as much as the board does. (DroneChirp, 2026-12-01)
- **A flat plate that carries a payload under a multirotor rings at the propellers' rate if it is 3 mm thick; make it thicker, not of a better material.** Half a kilogram on a 190 x 270 mm plate held at four feet, computed: 3 mm
  plywood 36-44 Hz, 3 mm glass-fibre laminate 54-65 Hz, 6 mm plywood 102-123 Hz and still lighter than the laminate. An 18 inch propeller turns 44-62 times a second (its blades pass at twice that). Rubber mounts come on top and
  lower it; their stiffness is seldom given, so tap the hung payload and read its motion sensor. (DroneSAR, 2026-12-25; computed, not measured; `sim/x6_plate.py`)

## Outdoor corrosion and wind loads

- **Aluminium bolted to a pad outdoors wants a tin finish.** Gold (ENIG) against aluminium corrodes the
  aluminium in the wet; HASL sits close to it in the galvanic series. (meteor-passive-radar, 2026-12-15)
- **Wind on a flat antenna: two cases.** Face-on (Cd 1.2) is the upper bound. A horizontal plate in a gust 10
  degrees off horizontal sees about half of it (low-aspect-ratio lift slope 2 pi AR / (AR + 2)). Check the
  spine's bending stress for both before choosing the section. (meteor-passive-radar, 2026-12-15)
  **When a flat board loses the partner that braced it, do the wind sum again before anything else.** Two boards slotted together at right angles are
  stiff; one of the same boards alone bends 74 mm at its tip in a wind of 10 m/s (cantilever, drag factor 2, 22 GPa). The electrical argument for
  separating them had been finished long before anyone looked. (a private radio project, 2026-12-30; computed)

## Printed parts

- **Print a shallow bowl standing on its edge.** Lying flat, a dish of 80 mm radius comes out as steps 0.2 mm high, the first
  5.7 mm from the middle; on edge its layers are fine ripples across it. Give it a flat side to stand on, no wider an overhang
  than 45 degrees, and a brim. (EGGdy Currents, 2026-12-24, `print/eggdy.scad`; not printed yet)
- **Weigh the mesh and give its numbers back to the simulation.** Mass, middle and inertia come from the STL's triangles in a
  few lines of numpy; add the magnets and the glue. The simulation then stands up the part that will be printed.
  (EGGdy Currents, 2026-12-24, `print/build.py`)
- **Split a printed shell away from its widest circle,** so that whatever must sit in the middle lies whole in one half, and make
  the joint a cone: it centres itself. Cut the assembly open in a picture before printing: ribs that ran past the cone
  would have kept the halves apart, and every mesh check passed. (EGGdy Currents, 2026-12-24)
- **OpenSCAD 2021 takes minutes over 3D differences of finely curved bodies and seconds over flat ones.** Draw round bodies as half
  profiles, combine those in 2D and turn them once: the build went from over five minutes to 25 s. Its pictures need a
  display; a z-buffer in numpy with a cutting plane does not (`print/picture.py`). (OpenSCAD 2021.01, EGGdy Currents, 2026-12-24)
