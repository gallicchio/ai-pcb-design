# Manufacturing

Read before making the JLCPCB package, and again before the order is placed.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Fill zones in the file you ship](order-form-and-release.md#release-folder-and-upload-files)
- [A via hole in a pad is ordered Epoxy Filled & Capped, never Plugged](order-form-and-release.md#order-form-options)
- [Two-sided assembly at JLCPCB means Standard PCBA, whose smallest board is 70 x 70 mm](fab-package-and-order.md#panels-and-two-sided-assembly)
- [Check a CPL rotation by overlaying their drawing on your pads, posts included](cpl-rotations-and-preview.md#cpl-rotations)
- [`FABRICATION_NOTES.txt` follows JLCPCB's order form line by line, and a release that does not is refused](order-form-and-release.md#order-form-options)
- [A footprint's rotation reading is not a part's: simulate every part with JLCPCB's own drawing](cpl-rotations-and-preview.md#rotation-predictions-and-preview-checks)
- [Jason: check the BACK in JLCPCB's preview too](cpl-rotations-and-preview.md#rotation-predictions-and-preview-checks)
- [Compute the preview before Jason sees it](cpl-rotations-and-preview.md#rotation-predictions-and-preview-checks)
- [A generated board may store its bottom side the other way round](cpl-rotations-and-preview.md#rotation-predictions-and-preview-checks)
- [Part positions: JLCPCB places THEIR origin](cpl-rotations-and-preview.md#cpl-rotations)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Basic parts where good enough: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#jlcpcb-stock-and-search)
- The upload-readiness pass (ECP5 P31: "is there anything that might block a successful run if I uploaded the board now?"), read from the release, not from me: [verification/gates.md](../verification/gates.md#the-numbered-gates-1-to-33)
- 2 oz copper changes the rules: [power/power.md](../power/power.md#current-in-copper-vias-and-connectors)
- A long part between diagonal jacks stands at 45 degrees: [teaching/teaching-boards.md](../teaching/teaching-boards.md#lab-module-tiles)
- "In stock" is not "free to order": [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#jlcpcb-stock-and-search)
- KiCad's solder-mask bridge check finds only openings that overlap: [kicad/kicad.md](../kicad/kicad.md#drc-connectivity-and-net-classes)
- Aluminium bolted to a pad outdoors wants a tin finish: [mechanical/housings-and-printed-parts.md](../mechanical/housings-and-printed-parts.md#outdoor-corrosion-and-wind-loads)
- The dot on a part is not always at pin 1: [silkscreen/silkscreen.md](../silkscreen/silkscreen.md#polarity-and-pin-1-marks)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [cpl-rotations-and-preview.md](cpl-rotations-and-preview.md) | CPL rotations and the placement preview | 26 | 38 KB (~9k tokens) | 2026-12-29 |
| [fab-package-and-order.md](fab-package-and-order.md) | The JLCPCB package and the order | 31 | 30 KB (~8k tokens) | 2026-12-31 |
| [order-form-and-release.md](order-form-and-release.md) | The order form, the release folder and the fab's review | 18 | 29 KB (~7k tokens) | 2027-01-01 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [CPL rotations and the placement preview](cpl-rotations-and-preview.md)

**[CPL rotations](cpl-rotations-and-preview.md#cpl-rotations)** (22 rules, newest 2026-12-28)

- JLCPCB's engineers ask about polarity before production
- The parts page before the preview: compare every row with the BOM by a script, and do not mind "N parts detected, N + k confirmed"
- Check a CPL rotation by overlaying their drawing on your pads, posts included
- A pad fit cannot see the body: draw a through-hole part's body from the maker's drawing, and compare the centre of JLCPCB's whole drawing with your courtyard's
- CPL rotations: KiCad's zero and JLCPCB's zero differ by a property of their drawing of each LCSC part
- Part positions: JLCPCB places THEIR origin
- Parts rotations and datums need the same table
- Fit JLCPCB's drawing to every footprint before trusting a rotation table
- Fit a datum on single pads, and drop a pad that is drawn differently
- A pin-number fit cannot see which way a symmetric part faces
- Check the upload itself, not only the table
- A seller's photograph can be a mirror image: settle a connector's polarity from two sources, one of them the maker's drawing
- "Capacitor_SMD:" does not mean "not polarised."
- Read the maker's land pattern, not only JLCPCB's
- The preview's bodies, read back
- Fail the release for a two-pad part with a direction until the "+" in JLCPCB's drawing, placed by the upload file, lies on our "+" pad
- When JLCPCB's symbol leaves a polarised part's pins unnamed, read its drawing's silkscreen
- A wrong package with the right pin order passes a pin-number fit; JLCPCB's preview showed it
- The MSK12C02 datum depends on the footprint
- A renamed copy of a footprint loses every rotation reading keyed on its name
- JLCPCB's LED drawings: the polarity mark decides, never the pad numbers
- Rotation corrections read on top do not cover the back

**[Rotation predictions and preview checks](cpl-rotations-and-preview.md#rotation-predictions-and-preview-checks)** (4 rules, newest 2026-12-29)

- Predict the corrections from JLCPCB's own drawings
- Preview checkerboards: JLCPCB's preview shows an "unknown part" checkerboard where their library has no drawing, so those rotations cannot be read there
- A footprint's rotation reading is not a part's: simulate every part with JLCPCB's own drawing
- Lay JLCPCB's drawing of every chip down by the numbers of the upload file and compare pin for pin; a correction kept per package is not enough

### [The JLCPCB package and the order](fab-package-and-order.md)

**[JLCPCB capabilities and limits](fab-package-and-order.md#jlcpcb-capabilities-and-limits)** (2 rules, newest 2026-12-28)

- JLCPCB options that constrain a design
- Count holes per square metre before the order

**[Holes and slots](fab-package-and-order.md#holes-and-slots)** (2 rules, newest 2026-11-21)

- A hole under another part's body: tent its ring on that side
- JLCPCB's slot rules: no unplated slot under 1.0 mm wide, and a plated slot should be at least twice as long as it is wide

**[Paste layer](fab-package-and-order.md#paste-layer)** (7 rules, newest 2026-12-31)

- Paste: check the paste layer
- A library footprint can be right in copper and wrong in paste
- A part marked do-not-fit still has paste in KiCad 10's gerbers
- No paste on the lands of a part that goes on by hand after the oven
- Where paste is printed onto holes in a pad, the order's remark names those holes by diameter and count
- Weigh the solder under a heat pad against the stencil drawing in the part's own data sheet
- Make the hand-solder list from the circuit, not from the position file

**[Panels and two-sided assembly](fab-package-and-order.md#panels-and-two-sided-assembly)** (6 rules, newest 2026-12-31)

- Two-sided assembly at JLCPCB means Standard PCBA, whose smallest board is 70 x 70 mm
- JLCPCB counts panels, not boards
- Compare what stands off the board's edges with where the notes put the rails
- Every sentence of the notes that describes the board comes from the board file
- Make the whole order package while the board is on hold, under names that cannot be uploaded by mistake
- A small plug-in board with parts on both sides and gold contacts has to be ordered as a panel, and the panel decides whether it can be bevelled

**[Through-hole and hand-soldered parts](fab-package-and-order.md#through-hole-and-hand-soldered-parts)** (3 rules, newest 2026-12-31)

- Nothing hand-soldered, except a host socket that costs more than a few dollars to have fitted
- Through-hole parts: have JLCPCB fit them
- High voltage beside a hand-soldered pin needs far more room than the board maker's least distance

**[BOM and cost](fab-package-and-order.md#bom-and-cost)** (11 rules, newest 2026-12-30)

- BOM: One line per LCSC code
- Annotated BOM: Price per item and for N boards, stock with the time of the query, Basic/Extended/consigned, and a note for anything to look at (GPSDO P23)
- Landed cost: The US has no de minimis exemption any more
- Cost estimate: board, parts, setup, stencil, Extended fees, SMT and THT joints, shipping and duty, for 1, 2, 5 and 20 boards
- What an 8-layer, impedance-controlled order costs at JLCPCB (a real quote, DroneChirp-ECP5, 2026-12-01)
- Every different design on an assembled panel costs a whole set-up fee, and a word in the silkscreen makes a different design
- On 4 layers a hole under 0.3 mm costs about $43 an order
- Look up every part's moisture level: it decides "Bake Components" either way
- A release script that skips parts with no LCSC code silently drops consigned parts
- Make a release in a side folder, and let it take the old one's place only when every check has passed
- A press-fit part needs "Press-Fit Hole: Yes" and its hole sizes in the PCB remark

### [The order form, the release folder and the fab's review](order-form-and-release.md)

**[Order-form options](order-form-and-release.md#order-form-options)** (10 rules, newest 2027-01-01)

- A board wanted in February is ordered by mid-January: JLCPCB's Spring Festival break is three weeks of calendar, not four days
- `FABRICATION_NOTES.txt` follows JLCPCB's order form line by line, and a release that does not is refused
- Re-read the order form each time Jason sends a screenshot, and change `FORM` in `tools/order_form/check_order_notes.py` first
- Surface finish: ENIG, 1 U" gold
- Order number: (Superseded: since May 2026 JLCPCB prints none by default and asks for no `JLCJLCJLCJLC`; choose "Remove Mark", see "No order numb
- No order number: Since May 2026 JLCPCB adds none by default and asks that "JLCJLCJLCJLC" not be put on the silkscreen: choose "Remove Mark"
- JLCPCB's order page: "Specify Stackup: No" is the JLC04161H-7628 construction
- Say in the PCB remark that every plated hole is a via, when it is so
- A via hole in a pad is ordered Epoxy Filled & Capped, never Plugged
- A part that overhangs the outline needs a panel request in the order

**[Release folder and upload files](order-form-and-release.md#release-folder-and-upload-files)** (5 rules, newest 2026-12-31)

- Fill zones in the file you ship
- The gerber job file states a stack-up and a finish, and a generated board states KiCad's defaults
- Upload files: gerbers zip, BOM (one line per LCSC code), CPL (KiCad native), CPL JLC-corrected, assembly notes to paste, and a cost estimate
- Rehearse the release while the board is still being routed
- The day-of-order stock check must know what has been bought ahead

**[Fab review](order-form-and-release.md#fab-review)** (3 rules, newest 2027-01-01)

- Fab review: JLCPCB may return a "gerbers_Y11" set to confirm
- A pad that runs to the board's edge
- Reading JLCPCB's "Confirm Production file" zip
<!-- index:end -->
