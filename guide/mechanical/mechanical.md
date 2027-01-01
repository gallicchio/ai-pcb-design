# Mechanical: connectors, cables, enclosures and the outline

## Connector drawings and footprints

- **Check footprints at 1:1:** print the placed board at 1:1 (measure the outline with a
  ruler) and lay the real parts on it: the idiot-proof check for anything Jason buys in
  hand, especially connectors and mechanical parts. Ribbon cables mirror (Rosenberg).
- **A square pin needs a hole for its diagonal.** A pluggable terminal's 0.8 mm square pins are 1.13 mm corner to corner; the library's 1.2 mm hole for a similar maker's
  part leaves 0.03 mm a side after plating, and the drawing asks for 1.4 mm. Read the hole off the drawing of the part you buy, not off the footprint's name.
  (a private radar receiver board, 2026-12-23, found in the author's review)
- **Keep lines, pads and pours of other nets 4 mm from an M3 hole's middle on both outer faces.** The screw's head is not the limit, the washer or the column's foot is. One check for tracks, pads, vias
  and fills, with a planted fault of each. (DroneSAR-D, `tools/ground_check_d.py`, 2026-12-25)
  - **Look at the inner planes too, and give the hole a clearance of its own, 0.5 mm.** KiCad's rule left a 12 V, 20 A plane 0.2 mm from an unplated M3 hole's wall: JLCPCB's least, with a steel
    screw going in. `pad.SetLocalClearance` on the hole's pad does it on every layer. (BenchPower, 2026-12-26, measured on the board file; BenchRF the same day: 3.3 V at 0.2 mm at all
    seven holes, ground on the layers above and below it, passed by eight reviews. The plotted-file check now asks 0.5 mm of every unplated hole over 3 mm)
  - **A plated part hole wants 0.3 mm to the inner planes, and a pin without inner rings gets a via's 0.2.** JLCPCB's page (2026-12-29): "Inner layer PTH pad hole to copper clearance 0.3 mm",
    "Inner layer via hole" 0.2. With the unused rings removed, KiCad keeps the plane at the board's least hole clearance and reports nothing: SMA pins stood at 0.20 on six layers of two boards. A rule
    `hole_clearance (min 0.35mm)` on `A.Pad_Type == 'Through-hole' && A.Hole_Size_X >= 0.6mm && B.Type == 'Zone'`, layer inner, does it. (DroneChirp-ECP5 and -TXR, measured on the board files, KiCad 10.0.7)
- **A row of sockets in the middle of a long edge needs a foot under it.** A 1.55 mm board held at corner screws 191 mm apart bends 2 to 4 mm there under 10 N on a plug, 700 to 1100
  microstrain; ceramic capacitors are at risk from about 1000. An estimate, a simple beam with 50 to 80 mm of the board helping: strain = 6 F L / (4 w t^2 E). Every other check looked at the holes and none at the span
  between them. Without a case: rubber feet as high as the columns, named in the bring-up's list. (BenchPower, 2026-12-26)
- **A connector's pad row faces the way its rotation says, not the way its name suggests**: the HRO
  USB-C at rot 270 faces -x (GPiBridge's left edge); on a right edge it is rot 90.  Turned the wrong way
  its pads lie past the board edge, outside the routing grid, and the ground fan-out divides by zero.
- **Connectors point out.** Check the **3D render**, not the footprint's rotation (ECP5
  P2: an RJ45 faced into the board; Icepi P16: SMAs sideways).
  A script can ask it too, from pads and not from the footprint's turn: the mouth is on the far side of the shell's posts from the signal pins, so the
  posts must lie nearer the edge. It stopped a first placement whose RJ45 and XT60 both looked inward. (DroneSAR-D, 2026-12-24; `jacks()` in its `mech/pod.py`)
- **Flush at the edge, or a little past it.**
  - USB-C must sit where its drawing says, so a fat moulded plug can seat.
  - For the **HRO TYPE-C-31-M-12 (C165948)** the board edge is 5.79 mm past the upper
    shell tab, with the mating face 0.99 mm past the laminate. Do not let a
    silkscreen-to-edge DRC rule move a connector; trim the silkscreen instead (Lorenz
    R10).
  - Behind an end plate, faces must stand past the board edge by the plate's thickness
    (ECP5 R9).
- **An end-launch connector clamps the board's edge, so its slot is a board-thickness requirement**
  (CostasLink-FMC, 2026-11-26). Amphenol 132322's slot is 1.73 mm for a 1.57 mm board, and JLCPCB's "1.6 mm" is
  ±10 %, up to 1.76 mm: write the thickness and its tolerance on the order, and try a jack on the bare boards before
  assembly. The body stands 9.5 mm past the edge (count it in the panel or enclosure); its ground pads are on both
  faces, so both faces get paste and the part is checked in JLCPCB's placement preview (`guide/manufacturing/`). The pin and pads lie
  where the maker's recommended layout puts them; the launch under them is the board's (`guide/rf/`).
  Each board thickness has its own part number with the same look: Cinch's 142-0701-881 is for 0.79 mm. (a private radio project, 2026-12-30)
  Choose the board's thickness and the jack together: that version's slot is 0.94 mm, and at the assembler's parts store every one looked up had no
  stock. (a private radio project, 2026-12-30; from the drawing and a stock query)
  0.8 mm is a standard thickness at two makers, but their dielectrics differ (0.711 mm at 4.27 against about 0.73 mm at 4.5): solve the 50 ohm line for
  both. (a private radio project, 2026-12-30)
- **Read the maker's drawing of every connector, whatever library its land pattern came from.** Rev B's vertical
  USB-C (HRO TYPE-C-31-D-06) was drawn from JLCPCB's land pattern with four surface pads for its shell legs. HRO's
  drawing shows through-hole legs, 0.95 mm long, in plated slots: the connector would have stood on its legs with its
  contacts 0.95 mm above their pads. JLCPCB's data had the slots; the script that read it knew only round drills.
  A slot in EasyEDA's SVG is a `polyline` with `c_padhole="1"` (its stroke the width, its two points the centre line). (GPiBridge rev B, 2026-11-21)
  KiCad's own library can be behind the maker as well: its XT60PW-M has 2.7 mm holes and 0.6 mm slots, where Amass's
  2025 drawing asks for 2.9 (+0.1) and 0.8 x 1.9: a 20 A connector that might not have gone in. (BenchPower, 2026-12-23)
  **And the body, not only the holes:** a footprint copied from an earlier board drew the barrel jack's outline 2.35 mm
  from where XKB's drawing has the body. Its courtyard was wrong with it, so no check saw that each jack stood 0.7 mm
  into the next terminal's place. Giving every connector a plain 3D body made from the drawing's numbers, and looking
  at the render, found it in a minute. (BenchPower, 2026-12-23)
  **Hold the written number against the drawn one:** the HR911130A's drawing writes 13.25 mm between its outer lamp pins and draws 12.70. Measure a real part before the order.
  (DroneSAR-D, 2026-12-25) With no part at hand, look for a sister: KiCad's HR911105A, the same maker's jack on the same posts and shell tabs, has these pins at +-6.625 and
  +-4.085, as written. Two boards had copied the drawn ones, 0.28 mm off in holes of 1.0 mm. (ECP5-white-rabbit, 2026-12-25)
  **A built board is the best gauge: search public code for the part number, then find one with a photograph of the part soldered in.** `gh api -X GET search/code -f
  q='<part> extension:kicad_mod'` (and `kicad_pcb`) gave 80 files for this jack; the 58 whose pins could be read all had the written numbers, but files copy each other and prove little alone.
  One repository shows the jack seated on its board, and that board's holes are 1.02 mm at the written places: pins as the drawing's view from below has them, 0.4 mm off, could
  not have gone in. (DroneSAR-D, 2026-12-25)
- **No track of another net under a connector's metal shell, on the side it sits on.** A USB-C socket's grounded shell
  lies on solder mask, and mask is paint: an all-off line and two status lines ran under four of them, where one
  scratch would have held the whole unit off. Give the router a keep-out there and check it with a script.
  (BenchPower, layout review, 2026-12-23)
  - **Under a USB-C socket it cannot always be avoided:** the two pairs of 5 V pins and the doubled data pins are joined under its front edge (GPiBridge, built and working, has D- there).
    A patch of ink over them, inside the pads' openings and the two pegs, is then the second layer; the check asks the plotted copper less the plotted ink. (BenchRF, 2026-12-26)
  - **Vertical coaxial jacks count too, and on a routed board a square of silkscreen ink is the cure that moves no copper.** Under fifteen
    grounded SMA and barrel jacks 54 tracks and vias of 13 other nets ran bare under mask, the 12 V bus among them. An ink patch over them,
    cut out round every pad by the fab's ink clearance, is a second layer (`tools/shell_ink.py`, a check and the fix; CostasLink-FMC, 2026-12-24).
    **Count the jack's own signal too.** That check skips the nets of the jack itself, and a line that leaves an MMCX jack on the face the jack stands on runs under its own grounded base: five of six bench jacks on a
    reviewed head had it. Measured from pin to shell with an ohmmeter, a fault there is found before power. (DroneSAR-C, `tools/under_metal.py`, 2026-12-26)
    On the next board looked at all nineteen jacks had it, thirteen SMA and six MMCX: the SMA's drawing, too, shows a 6 mm metal block that lies flat, with a round window of 4.2 mm for the insulator. The pins
    go through the board, so where the back is free the line can leave there and come up by a via beside the block: 19 vias, no part moved (ECP5-white-rabbit, 2026-12-26).
  - **An SFP cage's side walls and rear corners too.** TE's drawing of the cage (C-2007198, sheet 3) hatches the strips where only the chassis's ground may be. The connector's supplies crossed them on the front
    of two cages, 3.3 V under the wall of a grounded box; a check of the cage's mouth alone passed. Ground pour on the strips, the supplies below on an inner layer. (ECP5-white-rabbit, 2026-12-26, found in review)
    **Go round all four sides, and through the connector's drawing as well.** The same cage has a tab in the middle of its rear end, which stood over the module's 3.3 V on both cages, and the 20-pin connector's
    drawing (TE C-1888247, sheet 3) hatches strips round its two posts, where nine nets ran. Four reviews had passed both. `tools/check_board.py` (`tabs`, `posts`) asks each
    hatched area of the filled copper and fails the older board. (ECP5-white-rabbit, 2026-12-31, found by an outside review)
  - **"Not on the ground net" is not "not touching ground".** A network jack's shield had been taken off the ground net, to keep two earths apart. Its
    flat rear tabs still lay over 1.6 mm² of ground copper with only lacquer between, and over the edges of four pins' lands, which have none. Lay the
    areas that the maker's drawing keeps clear over the finished copper and measure what is left, lands included. (a private radio project,
    2026-12-31; measured on the board file by a second reader; that a tab touches is inferred)
    **The cure as drawn, and a check that asks it of the part and not of the place.** The maker's areas stand in the board's script as areas without
    copper, tracks and vias, 0.3 mm larger all round. Run on the old board first, the check gave the reader's 1.62 mm², and then the same fault at a
    second jack of that type: four tracks, where two readers had not looked. Where the maker's own drawing leaves no room, say so: the
    holes of four pins stand at the edge of the area. Their lands got the least ring that makers take, a strip of polyimide tape goes under the
    shield, and a step with an ohmmeter names these pins. A footprint written from a list of pads has no such areas by itself (KiCad 10.0.7). (a
    private radio project, 2026-12-31; checked on the board file, nothing built)
- **Metal under a connector can be live, so look at photographs of its underside.** An upright DC jack (XKB DC-012-5A-2.0) stands on the rivet of its centre pin and on that pin's flat
  foot, a strip 3.5 mm wide and 0.4 mm proud of the plastic, at the 12 V input. The layout had ground pour, a ground via and a signal under it, with mask alone between them and every
  plug pushed in pressing on it. The maker's drawing shows the foot only as an unlabelled step in the side view; the distributors' photographs of the back show it at a glance. Every gate
  had passed, since all of them took the metal under a connector for ground. The cure is a pour of the foot's own net under it, wider by the play of the pins in their slots, on that
  face, and nothing else there. `tools/shell_ink.py` now lists such feet and fails on another net's copper. (CostasLink-FMC rev C, 2026-12-26, found in review)
- **A check of the metal under connectors lists the parts it leaves out, each with its reason, and stops at one it does not know.** DroneSAR's check named its exceptions in a comment, and one was
  wrong: "the Ethernet jack's plastic lies on the board". In the HR911130A's side view the jack rests on two plastic ribs and on a metal strip at its mouth; the walls and a tab by each post end 0.25 mm above
  the board, and the drawing's tolerance is 0.25 mm too. Eight lines left under the back wall and one of them ran under a tab, with mask alone between. The cure is ink over the lines, with no change of copper: ground
  only under the strip, and silkscreen under the walls where anything else crosses. JLCPCB's part record has photographs of both faces (`imageList`). (DroneSAR digitizer, 2026-12-26, found in review; read in the
  drawing, no jack measured)
- **A plated hole whose inner pads are removed has planes at the via clearance from its wall.** All thirteen SMA centre pins, holes of 1.30 mm drilled some 0.15 mm larger, had ground and 3.3 V planes 0.17 mm from the
  hole, and DRC was silent, since the board's least hole clearance is made for vias. Give plated holes of parts a rule of their own, 0.3 mm, and planes 0.35. (ECP5-white-rabbit, 2026-12-26, found in review)
- **Read the drawing for the board it assumes, too.** The same drawing is for a 0.8 mm board: on 1.6 mm the legs end
  inside the slots and are soldered from the top only, and a 6.4 mm tall receptacle then wants the housing to take
  the cable's leverage. (GPiBridge rev B, 2026-11-21)
- **Take a mezzanine connector's orientation on the back from a board a fab has built.** The KiCad FMC footprint
  flipped to the back by pcbnew mirrors along the pin rows only (the lesson of "pcbnew's Flip() onto the back mirrors y", `guide/kicad/`, again); the JLCPCB-built
  template (michael-betz/fmc_lpc_template) gave pin 1's side, and the generator refuses to lay copper until six
  pads sit on the standard's coordinates. (CostasLink-FMC, 2026-11-25)
- **Group the connectors of all boards by the maker's part number, and compare the sizes that each file gives.** Two boards' files had one SMA jack
  (132289) reach 12.7 and 11.9 mm beyond the edge. Read the maker's drawing once and correct one file. (a private radio project, 2026-12-30; found by
  a check of fit)
  "The same jack" as a neighbour's was another one, 9.52 against 12.7 mm beyond the edge: read the part number before using a neighbour's dimension.
  (a private radio project, 2026-12-30)

## Dual-row and right-angle headers

- **Gender and orientation** of anything that plugs in. Label header pins 1, 2, 39, 40
  as the mating module prints them, so a module that flips upside down goes in right
  (Icepi P30, P34, P35).
- **Dual-row headers, and right-angle ones above all, are worked out from geometry, never
  from pad numbers** (Jason, 2026-11-16: "There have been several problems with these,
  especially where they are supposed to be 90 degree headers").

  **The record:**
  - **ECP5-2ADC-2DAC rev A's J303/J304** were copied from the IcepiZero Pmod adapter's J3.
    All three are mirrored end to end against the Pmod spec's figure 5, so a bought Pmod
    meets +3V3 on IO1 (REVB 14).
    - **Rev B's build stops on it:** `tools/check_connectors.py` reads the placed board, not the netlist. It compares each net with where the
      standard puts it, seen from the board's edge, and each rail with the name printed nearest its pin. It fails rev A's board in 43
      places, and `--selftest` plants five faults and must catch each by a failure the untouched board does not have. (2026-12-25)
  - **AMOD-A and RF-MOD's plugs** were first laid with KiCad's pad numbering on JLCPCB's
    footprint, which numbers the same part from the other end. Every plug pin k met host
    pin 13 - k (AMOD-P and AMOD-A, 2026-10-25: `guide/standards/`, "Pmod").
  - **OWLternatingCurrent's tree-perch joint** is turned round: pin n meets pin 17 - n
    (REVB 1.9).  Its first suggested fix, turning the tree's own header, could not work: a
    right-angle part turned 180 degrees in place points its pins into its own board.  Only
    the mating part can turn, or the numbering.
  - **The GPS adapters** taught that two side-entry headers on one face of a board meet in
    reverse order (`guide/routing/stackup-pours-and-fanout.md`, "Pin order, swaps and crossings").
  - **PMOD_direct_to_SMA and VerifierPCB** do not say which row holds Pmod pins 1-6.
  - **The IcepiZero AD9226 and AN108 adapters' J2** look like the mirror image of their
    modules' connectors (*uncertain*, from photographs).
    - **Cause:** J2 was drawn as if a module's pin positions did not depend on which face of
      it meets the adapter.
    - **AN108:** "right way up" feeds the module -5 V.
    - **AD9226:** every signal lands on its row partner (`IcepiZeroADCDAC/PIN_AUDIT.md` C1,
      C2).
  - **The ECP5's Pmod sockets** stood a quarter turn round in JLCPCB's placement preview
    (`guide/manufacturing/`).

  The netlist is right in every one of these, so no netlist check can see them. Work
  through the following for every 2-row connector, as code where it can be:
  1. **Name the four ways it can sit.** A 2 x N part fits its outline four ways: as
     intended, mirrored end to end, with its rows swapped, or both (a half turn). For each
     of the other three, say what it does, starting with where power and ground land.
     - **Pmod:** a row swap puts IO1-4 and IO5-8 on each other's lines, which is a labels
       fault. An end-to-end mirror puts 3.3 V on IO1, which damages parts.
     - A right-angle part's opening must face off the edge, but the pad numbering can
       still be any of the four.
  2. **Know which numbering each side uses.**
     - **Zigzag:** 1 and 2 across from each other, odd pads in one row, even in the other.
       KiCad's footprints and IDC use it.
     - **Row by row:** the Pmod spec puts 1-6 in the upper row and 7-12 in the lower.
     - **Other footprints of the same part:** a vendor's or JLCPCB's footprint may number
       from the other end (AMOD-P and AMOD-A, 2026-10-25: `guide/standards/`, "Pmod").
     - Write the mapping as a function in the generator, with its source and a test.
       Derive each pin from the pad's **position relative to the body**, never from its
       number.
  3. **Read the footprint's geometry from the board file, not from memory:** each pad's
     position and the F.Fab body outline.
     - **KiCad's `PinSocket_2xNN_P2.54mm_Horizontal`,** as placed on ECP5 J303 and read
       2026-11-16, at rotation 0:
       - pad 1 at the origin, with the odd pads running +y (south) at x = 0;
       - the even pads at x = -2.54;
       - the housing and its opening toward -x.
     - **The odd column is the upper row,** because it is the row farther from the
       opening, and the upper row's leads bend down farther back.
     - **Turned 180 degrees at an east edge,** pad 1 is therefore at the **south** end.
       That is the opposite of the Pmod spec's figure 5, and it is how J303/J304 went
       wrong.
     - **Any other footprint:** check it the same way. Assume nothing about a header
       (male) from the socket.
  4. **Write down the standard's viewpoint, then compare in the same frame.** Every figure
     has one: a top view of the host, a view into the socket, or the module's component
     side.
     - **Pmod:** figure 5 is a top view of a host socket on an east edge (pin 1 north,
       VCC and GND south). Figure 2 is a top view of a module plug on a west edge (pin 1
       north).
     - Compute your pads in that same frame and compare them position by position.
     - Convert between views with coordinates, never in your head. A view into the socket
       from outside the edge is a different frame from a top view, and getting its
       handedness wrong is exactly the end-to-end mirror.
  5. **Mate the halves in one frame, and say how they meet.**
     - **Edge to edge,** both component sides up (a right-angle socket and a right-angle
       plug): contacts meet at the same position along the edge, upper row to upper row.
     - **Stacked,** a board plugged on face down (a HAT, a shield, the Icepi adapters):
       its socket is on its bottom side, so mirror that footprint properly. Seen from
       above, its pad n must sit over pin n, at 0.000 mm.
     - **A ribbon:** trace pin 1 through the cable as it will be crimped (the stripe and
       the key). Two side-entry headers on one face meet in reverse order.
     - Assert VCC on VCC and GND on GND first, then IO1 on IO1.
  6. **Two halves that agree prove nothing about the standard.** The ECP5 sockets and the
     AMOD plugs mate with each other and both disagree with Digilent's.
     - Check at least one half against the standard's own figure, independently of the
       other.
     - Then mate every partner the board will meet, including a bought module drawn
       from the standard's figure.
  7. **Re-derive a copied connector on every board.** "The same footprint, the same
     mapping as the ECP5's sockets" carried the adapter's mirror onto a built board.
  8. **Put the orientation on the silkscreen.** Print pin 1, and print the names at the
     end where they are ("3V3 GND" at the power end, "IO1" at its end). Then a person
     plugging in, and a reviewer holding the standard's figure, can see it. A label such
     as "PMOD 1-4: IO1-4" in the middle says nothing about which way round it is.
  9. **Check it physically.**
     - Before ordering: print the board 1:1 and lay the real connector and the mating
       module on it ("Check footprints at 1:1", under "Connector drawings and footprints").
     - On a built board, before power: plug in a bought module and buzz its GND to the
       board's GND, and its VCC to 3V3 (under 1 ohm).
  10. **Gate it.** The connector check (`guide/verification/gates.md`, gate 2d; `tools/pin_audit/connectors/`)
      reads the placed pads. For each contact it computes the position along the edge, the
      row and the side; it compares those with the standard's table and mates every pair of
      boards meant to mate. The build fails on a mismatch.

  **A mirrored 2-row connector cannot be undone by re-soldering or by stacking straight
  parts.** Jason (2026-11-16) asked whether the ECP5's and the AMOD plugs' right-angle
  Pmods could be moved to the bottom side, or extended with long double-row pins and
  sockets, to make them standard. Worked out from J303's placed pads in
  `tools/pin_audit/connectors/pmod_rework_options.py` (`.out` beside it), it can't be done:
  - **Moving a through-hole right-angle part to the bottom** keeps every contact's place
    along the edge and its net, and moves the far row to the far side below the board: a
    mirror through the board.
    - J303 moved to the bottom mates a standard module pin for pin only with the module
      turned over, components down.
    - Upright, it still puts 3.3 V on IO1.
    - The as-built socket already takes a turned-over module, with IO1-4 and IO5-8
      swapped in the `.lpf`. So the move gains only the swap, at the cost of desoldering
      two 12-pin sockets from a built multilayer board.
  - **Moving both the socket and the plug to the bottom** keeps them mating each other,
    and each still meets standard parts only turned over: today's situation in mirror
    image.
  - **A chain of straight-through parts** (long double-row pins, sockets on pins, a
    pin-for-pin extender) is invisible upright and acts as one turn when turned over, and
    two turns cancel. So a chain gives either today's mismatch or "power right, IO1-4 on
    IO5-8", never the standard.
  - **The reason:** an end-to-end mirror that keeps the rows reverses the order along the
    row, and turning or sliding rigid straight parts can only produce that together with
    a row swap. Undoing it needs wires that cross.
  - **What does work:**
    - plug the other part in turned over and swap pmod[0..3] with pmod[4..7] in the
      `.lpf` (power lands right);
    - or use a **crossed adapter:** a small board with a right-angle 2 x 6 plug on one
      edge and a socket on the other, rows kept and positions reversed (s to 5 - s). The
      same design makes a rev A host standard for a bought module, and a standard host
      fit an AMOD rev A plug.
    - A crossed 12-wire jumper harness does the same, less tidily.
- **Write x and y of pin 1 and pin 2 into the outline file, not a sentence, and let a script compare the two ends of every cable.** "Pin 1 at the left
  end, in the row nearer the board's edge" described a mirror image of a standard 2 x 7 header: a plug that does not exist. Laid out so, a straight
  ribbon would have swapped the two rows. Give the point where a plugged-in plug ends as well, not only the board's edge, and its height. For a power
  plug the check reads the other board's code: which pin is ground, which the supply. (a private radio project, 2026-12-30; found by a check of fit,
  before the layout)

## Field RF connectors

- **Prefer SMA, then MMCX, to U.FL wherever one of them fits; most of all where a cable attaches in the field**
  (Jason, 2026-11-25: "U.FL cannot be something for in the field, only for bench debugging and only if there's
  really absolutely no room for anything else."). It is a strong preference, not a ban (Jason, 2026-12-22: "a
  strong preference against U.FL in cases where MMCX or SMA connectors can fit. On extremely space-constrained
  boards, I'd accept U.FL.").
  - Any connector a cable attaches to outside the lab (antenna, GNSS, reference, RF out) is SMA, or MMCX where an
    SMA will not fit.
  - U.FL is for a board, or a bench test point, with no room for an MMCX. Write down the reason for each one, and
    tell him. It is rated for 30 matings, and it lets go when a cable is pulled.
  - Check the harness list for U.FL before release.
  - DroneChirp's GNSS inputs use JLCPCB's stocked BWSMA-KWE-Z001. (DroneChirp, DroneChirp-TXR and
    DroneChirp-ECP5, 2026-11-25 and 2026-11-26)
- **SMA jacks are spaced for a torque wrench, not for fingers** (Jason, CostasLink-FMC Prompt 12: "it's difficult
  to tighten the cables with fingers and sometimes impossible with a torque wrench. It's also impossible to add or
  remove one in the middle"). A 5/16 in SMA torque wrench's head reaches about 7.5 mm from the nut's axis and the
  neighbour's cable nut 4.6 mm: 16 mm centre to centre between vertical jacks, 14 mm along an edge where the nuts
  turn past the board. At most two rows, so that every jack has an open side. Rev A's 11 mm "for the nuts and
  fingers" is too close. The generator refuses a board that breaks it (CostasLink-FMC gen/board.py verify_jacks).
  A strong preference, not a law (Jason, 2026-12-22; "Weigh a rule by what it records" in `AGENTS.md`): closer is acceptable on a very tight board.
- **An edge jack is tightened with two wrenches, and the board's papers say so.** The nut turns about an axis in the board's plane. With nothing held against it, 0.56 N m bends a 1.55 mm board
  by about 1000 microstrain beside the jack (an estimate: half the moment each way, 30 mm of the board helping), where ceramic capacitors begin to crack, and the blocking capacitor stands there. Hold the
  jack's square flange with a thin 1/4 inch wrench. A printed case does not hold it: 0.3 mm of play round a 6.35 mm flange is 5 degrees. (BenchRF, 2026-12-26)
- **A jack used in service is an SMA even when it is not an antenna** (the same prompts): detector inputs, trigger
  outputs, reference and 1 pps. Only bench monitors are MMCX; a jack in service is one only where an SMA will not
  fit ("Prefer SMA, then MMCX, to U.FL wherever one of them fits"). Ask what each jack
  is for before shrinking it. (CostasLink-FMC)

## Board outline, holes and cable room

- **Between upright connectors, draw what plugs in, not the connectors.** A fan header stood 2.3 mm from an upright DC jack and 6 mm from an SMA jack's middle. Every body fits and every courtyard is
  clear, but the SMA cable's 8 mm nut leaves 3.8 to 4.4 mm, and fan plugs are 4.8 and 5.8 mm wide. For each connector take the width and height of its plug, and for an SMA the nut's corners
  (9.2 mm across) and a wrench, and test every pair that is in use together. (CostasLink-FMC rev C, 2026-12-26, from the makers' drawings)

- **Cables.** Leave room for fat plugs beside each other: USB next to HDMI next to RJ45
  (ECP5 P14). Space SMAs for fingers and wrenches (for a torque wrench that is 16 mm centre
  to centre between vertical jacks, 14 mm along an edge: "SMA jacks are spaced for a torque
  wrench, not for fingers"), and spread them evenly along one edge (ECP5 P2, GPSDO P2).
- **Holes.** M3 mounting holes in the corners, clear of headers (GPSDO P4: a hole through
  the 2x20 header). Leave a keep-out where cards and plugs slide in, checked in code
  (ECP5 P14, microSD).
- **A memory card that flies: a hinged-lid socket, tape across the lid, and a recorder that survives a dropout.** Vibration does not throw a 0.3 g card out; it breaks a
  contact for a moment, and a card that loses power or a clock edge in a write drops out of its write state. (Asked for by Jason for all flying boards, 2026-12-25. From data
  sheets and arithmetic, **not yet tried in flight**.)
  - **Socket:** hinged lid (Hirose DM3CS-SF, at JLCPCB as C202111): the lid holds the card down along its length. Its data sheet promises no break of 100 ns or longer at 10 to
    55 Hz with 0.75 mm amplitude, which is 9 g at 55 Hz. Motors and blades shake at 60 Hz and above, where it promises nothing. A push-push socket lets the card go when it is
    pressed in once more (TF-01A: 3.4 N, +-1 N), as a cover or a finger may do.
  - **Hold it:** a strip of polyimide tape, 6 to 10 mm wide, over lid and card and down to the bare board on both sides, one end folded into a tab. Better on a board with a
    cover: a rib with 1 to 2 mm of closed-cell foam that presses on the lid, so the card cannot be forgotten loose. No hot glue and no superglue: both creep or fume onto the contacts.
  - **Place it** so that the card slides out sideways, across the up-and-down shaking and the shock of a landing, and leave 10 mm of bare board beside it for the tape.
  - **The recorder:** allocate the file before the flight and write it in order, so a break costs the end and not the file; on an error start the card again and go on in a new
    file; count the errors and send the count down.
  - **Test the very card that flies:** write it from start to end at twice the recording rate and log the longest pause. One good 128 GB card held 12.5 MB/s for 2 h 45 min with
    pauses up to 64 ms (measured on ECP5-2ADC-2DAC, 2026-12-25); another card may not. Then ten minutes on the airframe with the motors running, and again after a hard landing.
- **3D models.** Every part has one; missing ones were noticed every time (Lorenz P2,
  ECP5 P2, Icepi P39).
- **A board that grows past its host is fine** when the host's holes stay put: the Icepi adapter grew 15 mm past the
  Icepi Zero's end for a right-angle Pmod socket, with the module above ending short of it. (RF-MOD and the Icepi Pmod adapter, 2026-10-25)
- **A mounting hole's foot is a keep-out for other nets' copper on both outer faces** (same day). A metal standoff's
  hex corners (5 mm across flats: 2.89 mm out) and the screw's head or washer (6 mm) bear on solder mask round the
  hole. The shipped board had a 3.3 V supply track and two control lines 2.45 mm from a grounded M2.5 hole's centre,
  under the standoff's corners with only mask between. Keep other nets 3.2 mm from the centre on the outer layers: a
  DRC rule ("clearance min 0.9 mm from the 4.6 mm pad, layer outer", matched by memberOfFootprint('H*')) checks it,
  and the router must stamp the same clearance on that pad. Any exact-geometry helper that adds copper outside the
  router's grid must honour an item's own clearance too, not only the nets' classes: one planned via came out
  3.12 mm from the centre that way. (CostasLink-FMC rev B, 2026-12-09) The next board broke this rule although it stood
  here: a 480 Mbit/s pair ran 1.8 mm from the centre screw's hole. A rule that only a reader applies is not applied:
  put the keep-out into the router's input and the check into the build when the holes are placed. (BenchPower, 2026-12-23)
  **Ask it of every hole and of every part, in the build.** A review found a spacer over a coin cell's land; the cure of another finding then set a
  fuse, on the battery's plus, 3.36 mm from the middle of another screw hole. The check that followed looked at all six holes, and found three tracks
  under a washer's edge that nobody had named. The reach of M2.5: 3.3 mm from the middle (washer 6.0 mm, hexagon 5.5 mm across the flats, play), and
  0.5 mm more to a bare land. (a private radio project, 2026-12-31; computed)
  **Everything that presses on the board is such a foot: a plug-in module's screws and spacers, a strap, a washer.** The four M2.5 holes of a
  controller module on a carrier board had no zone at all. Tracks and holes of eight signals ran 1.6 to 2.5 mm from the holes' centres, where a head
  or a spacer of about 5 mm covers 2.5 mm; one of these signals, held at ground, keeps the controller from starting. On a second board the zones had
  been checked for bare lands only, and three tracks under the solder mask passed 3.35 mm from the centres of M3 screws, whose usual washer reaches
  3.5. Check tracks and holes too, on both faces, and write the spacers and the largest washer into the parts list and the assembly text. (a private
  radio project, 2026-12-31; distances measured on the board files in two reviews, the hardware's sizes from general knowledge)
  **Let the check run over every hole of the board, and call a hole that its table does not know a fault.** The table names the metal that sits on
  each hole, with its size and part number. KiCad's rules check had been at zero over that controller module, because the holes stand inside a
  footprint and no rule knew what is screwed there. In the cured layout the check finds nothing. (a private radio project, 2026-12-31; KiCad 10.0.7,
  checked on the board file)
- **A board's mass can be bounded from its 3D model before anything is bought.** `kicad-cli pcb export stats` (KiCad 10.0.7) gives the area and the
  outer copper without the holes. The exported GLB names every part's body, and the volume of its triangles times a density gives a mass between two
  limits. Take the limits for small parts from those whose sheets state a mass (here 1.8 to 5.1 g/cm³), treat bodies that are drawn as plain blocks by
  themselves, and say how many parts have no figure: 97 of 1028 pieces had one. That board came to 109 g bare and 220 to 280 g with its parts. (a
  private radio project, 2026-12-31; computed)
- **Between two edge jacks that face each other, leave twice the jack's reach, twice the plug's length and twice the cable's bend: about 60 mm between
  the boards' edges for straight SMA plugs.** It looks generous and is not: 38.6 mm from mouth to mouth left 18.6 mm after two plugs of 10 mm
  (assumed), a bend of 9.3 mm where the cable asks for 8. A jack that points at a wall with a jack in it needs as much: 33.1 mm to the wall left 3.1
  mm of cable. Set wall connectors in line with the board's jacks, and check the depth as well as the side. (a private radio project, 2026-12-30;
  computed)
  Compute a stiff jumper's length with its bends, as the shortest path with a least radius, and with its length tolerance. The straight distance is
  too short by both bends, and a stiff cable does not give. (a private radio project, 2026-12-30; computed)
- **Where a send and a receive cable join two boards, see that the pair stands in the same order on both.** On one pair of boards it did not, and one
  cable had to arch over the other in a short gap. Before the layout the change costs nothing. (a private radio project, 2026-12-30; found by a check
  of fit)
- **A board that lies on a metal plate needs pockets in it under through-hole pins and notches under end-launch jacks:** put them into the same file
  as the outline. (a private radio project, 2026-12-30; drawn)
- **Choose the edge that a plug sits at from the whole box, every copy of the board included.** The first plan would have needed a ribbon of 190 mm
  where 150 are allowed. (a private radio project, 2026-12-30; drawn)
- **A slot that opens at the board's edge is not standard everywhere: read each maker's page before it carries a design.** OSH Park supports slots
  without plating on the outline at 0.1 inch (2.54 mm) width only, with no guarantee for others or for slots across the edge. Eurocircuits cuts
  profiles with a 2 mm tool. 2.54 mm suits both. (a private radio project, 2026-12-30; read on their pages)
- **When a slot gets wider, check what was to be soldered across it.** From 2.0 to 2.54 mm, the copper on one board moved from 0.5 to 0.8 mm away from
  the board that stands in the slot, and a plain fillet no longer reaches. A check that lays both plotted boards into each other in space found it.
  The joint now takes a 1 mm wire, and the wire's diameter is a design number that the check uses. (a private radio project, 2026-12-30; computed)
- **A distance carries its two end points in its name.** "From mast: 246 mm" was read as mast to board; it meant mast to the nearest element, 66 mm
  farther. `mast_to_rear_edge_mm` cannot be misread. (a private radio project, 2026-12-30)
  A side carries the place from which one looks. "Left of the middle" from one file and "on the boards' side" from another met in one formula with two
  signs. Hold the difference of two drawn lengths against the difference of the two computed ones: a constant error cancels, a wrong sign does not. (a
  private radio project, 2026-12-30)
  **A dimension with a sign, "above" or "below", is written once, and the other file is generated from it.** The height of a copper slug's face
  against the board stood in two files, and one said above where the other said below. (a private radio project, 2026-12-31; found in review)
- **Count the box's height into the cables before ordering them.** Connectors in a box's lower wall, good against rain, make every cable to something
  above the box longer by the box's height. (a private radio project, 2026-12-30)
