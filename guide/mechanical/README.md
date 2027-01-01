# Mechanical

Read as soon as the board has a connector, a header, a cable, a mounting hole or a housing: at placement at the latest.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Dual-row headers, and right-angle ones above all, are worked out from geometry, never from pad numbers](mechanical.md#dual-row-and-right-angle-headers)
- [Read the maker's drawing of every connector, whatever library its land pattern came from](mechanical.md#connector-drawings-and-footprints)
- [Prefer SMA, then MMCX, to U.FL wherever one of them fits; most of all where a cable attaches in the field](mechanical.md#field-rf-connectors)
- [Take a mezzanine connector's orientation on the back from a board a fab has built](mechanical.md#connector-drawings-and-footprints)
- [SMA jacks are spaced for a torque wrench, not for fingers](mechanical.md#field-rf-connectors)
- [A mounting hole's foot is a keep-out for other nets' copper on both outer faces](mechanical.md#board-outline-holes-and-cable-room)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Every connector that follows a standard, against the standard's drawing, from the placed pads: [verification/gates.md](../verification/gates.md#checks-no-board-ships-without)
- Every footprint against the part that will stand on it, and none passed over: [verification/gates.md](../verification/gates.md#checks-no-board-ships-without)
- pcbnew's Flip() onto the back mirrors y, whatever its enum says: [kicad/kicad.md](../kicad/kicad.md#pcbnew-from-a-script)
- JLC3DP prints SLA, MJF, SLS and FDM (8001 resin is clear or translucent) but nothing glow-in-the-dark; JLCCNC mills acrylic (polished edg: [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#jlcpcb-capabilities-and-limits)
- Check what an assembly order traps before saying a jig is optional, or required: [bringup/at-the-bench.md](../bringup/at-the-bench.md#hand-assembly-and-rework)
- "Pmod pin k is pad 2k-1" is true of KiCad's numbering only: [standards/interface-standards.md](../standards/interface-standards.md#pmod)
- When a carrier leaves room, the pod's shape is a design variable: [standards/interface-standards.md](../standards/interface-standards.md#syzygy)
- The carrier's real mechanics, measured: [standards/interface-standards.md](../standards/interface-standards.md#fmc-modules-and-their-carriers)
- An isolation gap is measured in the finished box, not on the bare board: [power/inputs-and-mains.md](../power/inputs-and-mains.md#input-protection-and-mains)
- Before choosing a cure for heat (fan, fins, straps), ask at which step the degrees are lost: [simulation/power-and-thermal-models.md](../simulation/power-and-thermal-models.md#thermal-models)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [housings-and-printed-parts.md](housings-and-printed-parts.md) | Housings, covers and printed parts | 25 | 17 KB (~4k tokens) | 2026-12-31 |
| [mechanical.md](mechanical.md) | Mechanical: connectors, cables, enclosures and the outline | 39 | 39 KB (~10k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Housings, covers and printed parts](housings-and-printed-parts.md)

**[Housings and collision checks](housings-and-printed-parts.md#housings-and-collision-checks)** (14 rules, newest 2026-12-31)

- Enclosures: Design for a real one and check it against its drawing
- A soft heat pad is a spring: work out its force, and give the board a rest under the part
- Check every cover against the placement with a script
- A heated zone's cover has to seal
- Rebuild a cover's STLs after every .scad change, before any check reads them
- Include a plugged-in cable's overmold in a housing's collision check
- A connector's flange hole may be the bore of a hollow rivet: cut the maker's 3D model through it before you write a drill size
- A milled shell fits at the shop's default tolerance except for a few named sizes, and those are marked on the drawing
- Test the path in by computer, with the parts on the board, not only the finished fit
- A sliding part's stop is two flat faces, never the end of a slot
- Look up the washer, not only the screw head, before calling a mounting hole safe
- Before anything is printed, build the whole assembly as solids and test every pair for a clash, cables included; draw the pictures from the same solids
- A sheet-metal cage has round inner corners
- Derive a motion sensor's axes by script from the board file and the mechanics, never by looking at a drawing

**[Bending modes under a printed cover](housings-and-printed-parts.md#bending-modes-under-a-printed-cover)** (5 rules, newest 2026-12-25)

- Estimate it with the cover on, and model how the cover reaches the frame, not only its mass
- Don't count on printed ledges gripping the board's edge
- A pod hung from its connector end needs a stiff far-end bracket
- The tool: a Kirchhoff plate with the parts as point masses and the cover's walls as beams read from its STLs (DroneChirp's `mech/modes.py`),
- A flat plate that carries a payload under a multirotor rings at the propellers' rate if it is 3 mm thick; make it thicker, not of a better material

**[Outdoor corrosion and wind loads](housings-and-printed-parts.md#outdoor-corrosion-and-wind-loads)** (2 rules, newest 2026-12-30)

- Aluminium bolted to a pad outdoors wants a tin finish
- Wind on a flat antenna: two cases

**[Printed parts](housings-and-printed-parts.md#printed-parts)** (4 rules, newest 2026-12-24)

- Print a shallow bowl standing on its edge
- Weigh the mesh and give its numbers back to the simulation
- Split a printed shell away from its widest circle,
- OpenSCAD 2021 takes minutes over 3D differences of finely curved bodies and seconds over flat ones

### [Mechanical: connectors, cables, enclosures and the outline](mechanical.md)

**[Connector drawings and footprints](mechanical.md#connector-drawings-and-footprints)** (16 rules, newest 2026-12-31)

- Check footprints at 1:1
- A square pin needs a hole for its diagonal
- Keep lines, pads and pours of other nets 4 mm from an M3 hole's middle on both outer faces
- A row of sockets in the middle of a long edge needs a foot under it
- A connector's pad row faces the way its rotation says, not the way its name suggests
- Connectors point out: Check the 3D render, not the footprint's rotation (ECP5 P2: an RJ45 faced into the board; Icepi P16: SMAs sideways)
- Flush at the edge, or a little past it
- An end-launch connector clamps the board's edge, so its slot is a board-thickness requirement
- Read the maker's drawing of every connector, whatever library its land pattern came from
- No track of another net under a connector's metal shell, on the side it sits on
- Metal under a connector can be live, so look at photographs of its underside
- A check of the metal under connectors lists the parts it leaves out, each with its reason, and stops at one it does not know
- A plated hole whose inner pads are removed has planes at the via clearance from its wall
- Read the drawing for the board it assumes, too
- Take a mezzanine connector's orientation on the back from a board a fab has built
- Group the connectors of all boards by the maker's part number, and compare the sizes that each file gives

**[Dual-row and right-angle headers](mechanical.md#dual-row-and-right-angle-headers)** (3 rules, newest 2026-12-30)

- Gender and orientation of anything that plugs in
- Dual-row headers, and right-angle ones above all, are worked out from geometry, never from pad numbers
- Write x and y of pin 1 and pin 2 into the outline file, not a sentence, and let a script compare the two ends of every cable

**[Field RF connectors](mechanical.md#field-rf-connectors)** (4 rules, newest 2026-12-26)

- Prefer SMA, then MMCX, to U.FL wherever one of them fits; most of all where a cable attaches in the field
- SMA jacks are spaced for a torque wrench, not for fingers
- An edge jack is tightened with two wrenches, and the board's papers say so
- A jack used in service is an SMA even when it is not an antenna

**[Board outline, holes and cable room](mechanical.md#board-outline-holes-and-cable-room)** (16 rules, newest 2026-12-31)

- Between upright connectors, draw what plugs in, not the connectors
- Cables: Leave room for fat plugs beside each other: USB next to HDMI next to RJ45 (ECP5 P14)
- Holes: M3 mounting holes in the corners, clear of headers (GPSDO P4: a hole through the 2x20 header)
- A memory card that flies: a hinged-lid socket, tape across the lid, and a recorder that survives a dropout
- 3D models: Every part has one; missing ones were noticed every time (Lorenz P2, ECP5 P2, Icepi P39)
- A board that grows past its host is fine
- A mounting hole's foot is a keep-out for other nets' copper on both outer faces
- A board's mass can be bounded from its 3D model before anything is bought
- Between two edge jacks that face each other, leave twice the jack's reach, twice the plug's length and twice the cable's bend: about 60 mm between the boards' edges fo...
- Where a send and a receive cable join two boards, see that the pair stands in the same order on both
- A board that lies on a metal plate needs pockets in it under through-hole pins and notches under end-launch jacks
- Choose the edge that a plug sits at from the whole box, every copy of the board included
- A slot that opens at the board's edge is not standard everywhere: read each maker's page before it carries a design
- When a slot gets wider, check what was to be soldered across it
- A distance carries its two end points in its name
- Count the box's height into the cables before ordering them
<!-- index:end -->
