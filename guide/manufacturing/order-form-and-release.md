# The order form, the release folder and the fab's review

JLCPCB's order form option by option, the files that are uploaded, and what the fab's own review finds.

## Order-form options

- **A board wanted in February is ordered by mid-January: JLCPCB's Spring Festival break is
  three weeks of calendar, not four days.** Its notices of 2024, 2025 and 2026 follow one
  pattern. The factory and the couriers stop from the day before Chinese New Year to two
  days after. For about a week before and a week after, options are withdrawn (ENIG in
  2026, leaving HASL only; purple, red and yellow mask and 2 oz copper in 2025;
  multi-colour silkscreen and parts pre-order in 2026). The last "confirm" date with a
  stated ship date for Standard PCBA was 15 to 16 days before New Year. "Confirm" is the day
  the order's data is complete and in production, after review, payment and any questions,
  not the day of upload. Count back from the day the board is wanted: 3 to 5 working days
  of courier, the last ship date, 15 days, then a week for questions. For New Year on
  6 February 2027 that is an order placed by about 14 January. The notice itself has come out 5
  to 26 days before New Year, too late to plan by: look at https://jlcpcb.com/news in the
  first week of January, and plan by last year's. (read from JLCPCB's three notices while
  planning three holiday boards, 2026-12-23; the 2027 dates are a projection, to be
  corrected here when the order has been placed)

- **`FABRICATION_NOTES.txt` follows JLCPCB's order form line by line, and a release that does not is refused** (Jason, 2026-10-09: "To minimize
  error when I upload (over and over as we make changes)"; 2026-12-24, with a file of paragraphs beside the form: "It's current format is very
  error prone. If it goes line by line, saying what should be selected, I'm less likely to mess it up ... Make both of these pass criteria").
  - **The check:** `tools/order_form/check_order_notes.py` in this repository. Copy it, call it from `make_release.py`, and stop on any fault. The rule had
    stood here for eleven weeks without one: on 2026-12-24 none of the 15 `FABRICATION_NOTES.txt` in the boards' release folders passed. Seven
    had no form at all, and the best four had three faults each.
  - The file opens with the form as a list, field by field in the order the web form shows them,
  each with the value to pick and, where it is not the default, why. Values that come from
  the board are computed (dimensions, layers, the smallest via's option, the sides that
  carry parts, the assembled quantity), never typed. JLCPCB's form as of 2026-10-09 (ECP5
  `mfg/make_fab.JLC_PCB_FORM`, `JLC_PCBA_FORM`), brought up to 2026-12-24 (`check_order_notes.py --form` prints it):
  - **PCB:** Base Material, Layers (High Precision PCB 6, 8...), Dimensions, PCB Qty,
    Product Type (Industrial/Consumer electronics, Aerospace, Medical). PCB Qty reads Panel Qty for a panel.
  - **PCB Specifications:** Different Design, Delivery Format, Panel Format (columns and rows, for a panel), PCB Thickness, PCB Color,
    Silkscreen, Material Type (FR4 TG135 default, TG155 and others), Surface Finish (OSP
    new and default, ENIG; ENIG adds Gold Thickness 1 U" / 2 U").
  - **High-spec Options:** Outer Copper Weight, Inner Copper Weight, Specify Layer Sequence,
    Specify Stackup, Impedance Control (shown once a stack-up is chosen: No requirement /
    +-10%), Impedance Test Report, Via Covering (Tented, which the form may upgrade to Via Plugged for free: say
    "Tented or Plugged" in the order notes when either is fine, as it is unless a via must
    stay open; CostasLink rev A, 2026-10-17), Min via hole size/diameter (0.3/(0.4/0.45) default down to
    0.1/(0.2/0.25)), Board Outline Tolerance, Confirm Production file, Mark on PCB (Remove
    Mark / 2D barcode), Electrical Test, Gold Fingers, Beveling (opened by Gold Fingers: No, 30 or 45 degrees), Castellated Holes, Press-Fit Hole, Edge
    Plating, Blind Slots, UL Marking, Backdrill, Humidity Indicator Card, PCB Remark.
  - **PCB Assembly:** PCBA Type (Economic / Standard), Assembly Side, PCBA Qty, Edge
    Rails/Fiducials (Added by JLCPCB: two 5 mm rails, 158 x 119 becomes 158 x 129),
    Confirm Parts Placement, Stencil Storage, Fixture Storage, Parts Selection; Advanced
    Options in rows: Bake Components, Photo Confirmation, Board Cleaning, Conformal Coating,
    Packaging, Special stencil, Depanel boards & edge rail before delivery, Solder Paste,
    Flying Probe Test, Nitrogen reflow soldering, Function test, Assembly remark. Then Stencil.
  - **Bill of Materials (the next page):** BOM, CPL, and for a panel the menu "Single Piece" / "Complete File".
  - **Going back to the PCB tab from a later page clears the whole form.** Jason lost every setting on 2026-12-24 when a remark was to be added after the
    placement preview. So the notes hold both remarks before the form is opened: ask for each part that has no drawing at the assembler (a balun, a DSBGA) then, not at the preview.
    The second time through, set "Complete File" again: the default is "Single Piece". (RabbitEars)
  - **A remark is one line of 200 characters at most.** The PCB Remark box cuts the rest off: it stopped a remark of 307 characters at
    "Please keep the o". Write it as one line between double quotes, since a wrapped one carries its line breaks and indents into the box. What the form has a
    field for goes in that field (Board Outline Tolerance, Beveling), and the remark keeps what it has none for. The Assembly remark's own limit has
    not been read; keep to 200 there too. (RabbitEars, 2026-12-24, Jason's screenshot)
  - **What the assembly must do goes in the Assembly remark; the PCB Remark is for the people who make the bare board.** Ours asked for places left empty and for
    the USB socket's shell in the PCB Remark, and said No to the other. (EGGdy Currents, 2026-12-24, found in review)
  - **The HRO TYPE-C-31-M-12's four shell legs stand in plated slots with no paste** (KiCad's footprint): the reflow does not solder them. Ask for it, and look when
    the boards come. GPiBridge's cart had the fee for it, Hertz to Heart's, same socket, did not. (EGGdy Currents, 2026-12-24)
  - **A panel whose BOM and CPL name every board's parts is a "Complete File".** Left on "Single Piece", JLCPCB repeats the data for each
    board of the panel: every quantity of a panel of two was doubled, and the parts page reported 8 ONET8501P short with exactly the 8 needed in stock.
    Put the expected quantity of three or four dear chips in the notes. JLCPCB's help: "If your files already contain
    complete panelized data, select this option". (RabbitEars, 2026-12-24, Jason's screenshot)
    Different boards on one panel, each there once, are a "Complete File" too: "Different Design" counts them, and with that at 9 the form shows
    no Panel Format row. (HertzToHeart, 2026-12-24, Jason's screenshot)
  - **The stack-up rows of a 4-layer order are not those of a 6-layer one.** On 2026-10-09 a 4-layer panel's form had "Impedance Control: Yes", which
    opened the stack-up list and then the tolerance row, and a "Tooling holes" row before Edge Rails/Fiducials; a 6-layer order the same day had
    "Specify Stackup". The check then prints a NOTE for Specify Stackup, not a FAIL. Write the rows the form shows, and one line that says what
    to pick if it shows the others. (OWLternatingCurrent's order; EGGdyCurrents, 2026-12-24) By 2026-12-24 the 4-layer form had changed: "Specify Stackup" (No),
    no impedance row while that is No, "Via Plating Method" after Via Covering, no "Tooling holes" row, and Epoxy Filled & Capped greyed out. (HertzToHeart, Jason's screenshots)
  - **A panel with its own rails, fiducials and tooling holes is "Edge Rails/Fiducials: Added by Customer".** The default adds two 5 mm rails more: the
    form then shows 70.4 x 80 for a panel of 70.4 x 70. (RabbitEars, 2026-12-24)
  - **Every dialog the form raises gets its own line in the table**, with the answer and why
    (Jason, 2026-10-09). JLC06161H-7628 raises a Reminder: "The actual thickness of this
    stackup is 1.5544mm (tolerance +-10%), not 1.6mm ... Do you still want to select this
    stackup?" The answer on ECP5 is Yes: no connector clamps the board edge, the
    extrusion's slots take it, and the impedances depend on the outer prepregs only. A board
    with an edge-clamp connector (an edge-launch SMA that straddles the board, a card-edge
    finger) must check that connector's thickness range before answering.
  - **When JLCPCB's engineers write back about impedance, read the stack-up in their picture, not only the widths they ask about.** They proposed 12 mil for 12.6, which did no harm,
    on JLC06101H-7628; the order said JLC06101H-7628A. The e-mail did not mention it, and the board would have been 0.05 mm thinner in a connector that wants 1.0 +-0.1. Approve the one,
    ask for the other, and name the fallback in the same reply so that the order does not wait twice. (RabbitEars, 2026-12-25)
  - **The release compares the impedance table with the filled copper: width, gap and stack-up name** (`tools/impedance/check_impedance_table.py`, copy it to the board). RabbitEars' table
    said 0.25 mm of gap where the pour stood at 0.20; the line was 1 ohm low and the paid order waited for an answer. (RabbitEars, 2026-12-25)
  - **Impedance Control is its own field** (2026-10-09), separate from Specify Stackup.
    +-10% binds JLCPCB to the impedance and obliges an impedance table or diagram in the zip
    (which net, layer, width, target); without the table the order waits on an engineering
    question. Five boards chose +-10% without one until 2026-12-24 (RabbitEars, DroneSAR, BenchRF, BenchPower, ECP5-white-rabbit): the check above now looks in the zip. "No requirement" still holds width and spacing to +-20%, and a specified
    stack-up fixes the dielectric. Choose +-10% only for a line long against its edges, and
    then generate the table from the router's widths. ECP5: No requirement (SMA feeds 8 mm,
    MDI 20 mm; the 70 mm HDMI pairs are 0.1-0.127 mm, not drawn to an impedance).
  - **A 0.15 mm via hole costs about $56 on 5 boards of 158 x 119 mm** (2026-10-09): the
    0.15mm/(0.25/0.3mm) option $38.14, plus the 4-Wire Kelvin Test ($17.89) and FR4 TG155
    ($3.81) that JLCPCB then selects by itself. Use it only where the BGA's fan-out needs it.
    The rest of that PCB page: engineering $33, board $13.20, ENIG 1 U" $19.00, stack-up
    JLC06161H-7628 $33.08, confirm production file $1.05: $159.17 for 5.
  - **JLC06161H-7628 as JLCPCB's Layer Stackup dialog lists it** (2026-10-09): 1 oz outer,
    0.5 oz inner; 0.035 / 7628 0.2104 / 0.0152 / core 0.4 / 0.0152 / 7628 0.2028 / 0.0152 /
    core 0.4 / 0.0152 / 7628 0.2104 / 0.035 = 1.5544 mm. It is a "special stackup" that
    Economic PCBA does not support. The other 6-layer 1.6 mm choices: -3313, -7628D, -1080,
    -2116A, -1080A, -3313C, -1080B, -3313E, -1080C, -2116B, -2116, -7628B, -3313D, -2116C,
    -7628A, or No requirement. Copy the dialog's layers into the board's stack-up
    (ECP5 `pcb/board.py` had the middle prepreg 0.0076 mm thick until build 35).
  - **Mark every value that differs from JLCPCB's default** (Jason, 2026-10-09: "so that I
    don't accidentally pick up on the Default setting in a late-night or
    office-hours-is-about-to-start rush"). In the notes (plain text) such a line starts with
    `>>` and names the default to avoid; in any Markdown table that shows a default beside
    the value to set, the value to set is **bold** and the default plain. Keep the value
    exactly as the form spells it.
  - The defaults are not the board's: OSP finish and a 0.3 mm minimum via on ECP5, whose
    vias are 0.3 mm across with 0.15 mm drills, would both have been wrong. The form changes;
    when Jason sends a screenshot, update the lists and the date.
- **Re-read the order form each time Jason sends a screenshot, and change `FORM` in `tools/order_form/check_order_notes.py` first** (Jason,
  2026-12-01: "present the ordering options in exactly the order that JLCPCB presents them here. This will minimize
  error").
  - The 8-layer (High Precision) form of 2026-12-01 runs: Base Material, Layers, Dimensions, PCB Qty, Product Type;
    then PCB Specifications (Different Design, Delivery Format, PCB Thickness, PCB Color, Silkscreen, Material Type,
    Surface Finish, Gold Thickness); then High-spec Options (Outer and Inner Copper Weight, Specify Stackup, Layer
    Stackup, Impedance Control, Impedance Test Report, Via Covering, Min via hole size/diameter, Board Outline
    Tolerance, Confirm Production file, Mark on PCB, Electrical Test, Gold Fingers, Castellated Holes, Press-Fit Hole,
    Edge Plating, Blind Slots, UL Marking, Backdrill, Humidity Indicator Card).
  - It has no "Specify Layer Sequence" row. Choosing a 0.15 mm via raises a notice and selects the 4-Wire Kelvin Test
    by itself.
  - Material Type there offers FR4 TG155, FR4 TG170 and Shengyi S1000-2M TG170; no TG135.
  - DroneChirp's `mfg/fab_notes.py` FORM table holds this order; update it, and its FORM_ORDER_DATE, from each new
    screenshot.
- **Surface finish: ENIG, 1 U" gold**, for any board with a BGA or fine-pitch parts, parts on
  both sides or through-hole parts: OSP is flat too, but each reflow and the wave or hand
  soldering consume it, it keeps months rather than years, and test pads under it do not
  probe well. 2 U" gold is for gold fingers and other wearing contacts.
- **Order number.** (Superseded: since May 2026 JLCPCB prints none by default and asks
  for no `JLCJLCJLCJLC`; choose "Remove Mark", see "No order number".) Before then,
  JLCPCB printed its order number on the silkscreen wherever it liked
  unless the board carried the text `JLCJLCJLCJLC` and the order form said "Remove order
  number: Specify a location"; then it landed there. The marker then went on the back, in a
  band the enclosure hides (ECP5 build 31: the top slot band on B.SilkS), and the
  fabrication notes Jason pastes said so.
- **No order number.** Since May 2026 JLCPCB adds none by default and asks that
  "JLCJLCJLCJLC" not be put on the silkscreen: choose "Remove Mark".
- **JLCPCB's order page: "Specify Stackup: No" is the JLC04161H-7628 construction.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - The impedance page lists "No requirement" for 4-layer 1.6 mm as the same layers: 0.2104 mm of 7628 prepreg and a
    1.065 mm core.
  - So a board drawn for JLC04161H-7628 needs no choice there. Jason could not pick one on the RF-MOD quote.
  - Set "Min via hole size" to the board's smallest via (0.25 mm holes: 0.25mm/(0.35/0.4mm)).
  - "Via covering" now offers Plugged by default, and Tented is greyed out. Plugged suits a design drawn for tented
    vias only if no via stands nearer than 0.35 mm to an opening of the solder mask; one with a via hole in a pad is ordered as in
    "A via hole in a pad is ordered Epoxy Filled & Capped, never Plugged".
  - **So "the standard process, nothing to order" has to be on the maker's form of today.** A board's notes asked for tented vias and forbade plugged
    ones; 789 of its 1,571 vias stand nearer than 0.35 mm to an opening of the mask, the nearest at 0.08. Such an order is questioned, or changed
    without a word. Count the vias that break the rule, write what is needed and why ("every via stays covered as drawn; if you can only plug, tell us
    first"), add a picture, and ask before the order. (a private radio project, 2026-12-31; counted in the plotted files; the form as this guide
    recorded it, not looked up again)
- **Say in the PCB remark that every plated hole is a via, when it is so.** JLCPCB asked a week after payment whether 187 holes of 0.2 mm, open in the mask on both sides, "could be processed as vias
  without compensation and filled with epoxy". The form already said Epoxy Filled & Capped. The answer is yes, with "and capped" said again; a hole taken for a component's would likely get a larger drill and stay open. (RabbitEars, 2026-12-31)
- **A via hole in a pad is ordered Epoxy Filled & Capped, never Plugged** (DroneChirp-TXR RC2.1, 2026-12-01: 12 via
  holes cut ordinary pads and 146 sat in exposed pads; the release first said Plugged).
  - JLCPCB's Plugged is solder mask in the hole, and its own rule keeps a plugged via 0.35 mm from any mask opening, so
    a plugged hole in a pad is outside its process. Open or tented, the hole wicks the pad's solder.
  - Filled and capped (epoxy, then plated over) leaves the pad flat copper. It is the form's default on six layers and
    more, and free on 6-20 layers (JLCPCB's news, 2026-11-30); four layers pay for it.
  - On four layers, where the filling costs, holes in a chip's exposed pad can stand between the stencil's windows instead: take the
    windows from the footprint's paste pads and put the vias on the lines between them. A plain grid had put all six under the
    LP5036 in the middle of a window. `tools/board_check.py` in Hertz to Heart fails on a hole under a window. (2026-12-24)
  - Count the holes in pads from the board file (each pad's own shape against the drilled hole, either face, any net)
    before choosing the covering: DroneChirp's mfg/fab_notes.py via_covering() does it.
  - KiCad's board setup can say (capping no) (filling no) while the design counts on both, and the Gerber files carry neither. Let the release fail unless the form's line and the remark
    both say it whenever a hole stands in a pad. (DroneSAR-D, 743 such holes, found by two reviewers, 2026-12-25)
  - **This rule stood here, and two boards laid out by two authors both reached a review with open holes under paste.** One had 36 holes of 0.33 mm
    under a 2.9 W amplifier, every one under a window of the stencil: the holes take 4.9 mm³ of solder, and 1.0 mm³ of paste was printed there, half
    of it metal. A rule that only a reader applies is not applied: let the release lay the paste layer over the drill file, and fail on a hole under
    paste that no remark orders filled. (a private radio project, 2026-12-31; found in review of the files, nothing built)
  - **Count the solder that the holes take, and order them by a list of places.** On a second board 30 holes of 0.25 mm in one heat pad hold 1.9 mm³,
    and the stencil prints 0.65. The order now asks for filled and capped holes and lists all 108 places under nine chips; a second reader held the
    list against the drill file. (a private radio project, 2026-12-31; volumes computed)
  - **Read the notes on the maker's land drawing too, not only its dimensions.** "Plugged with epoxy from top side" (Mini-Circuits' drawing 98-PL522)
    and "avoid paste over the holes" (the TS8541L switch's sheet) are in no footprint file. Hold each such note against the text that goes to the
    board maker. (a private radio project, 2026-12-31; read)
  - **Then ask at every hole in a pad what the mask file does, and whether the notes say the same.** One board's notes said "open on layer 4 or
    filled"; its lower mask had no opening there. That keeps the solder in, but a hole closed at one end traps gas and flux. (a private radio project,
    2026-12-31; found in review)
  - **Another way on four layers: strips of solder mask over the holes, and solder in the windows between.** Mask 0.10 mm past each hole's wall, no
    paste within 0.12 mm of it. Under a 2.9 W amplifier nine windows left 54 % of the land for solder and 16 holes in it: 114 K above the air at the
    pad, instead of 110 with 36 open holes. Two conditions: the maker must tent these vias (a plugged one is too near to the open copper), and the
    solder that is left must be enough ([weigh it](fab-package-and-order.md#paste-layer)). KiCad's stock footprints named `_ThermalVias` have open
    holes; make your own. (a private radio project, 2026-12-31; computed on the board's own copper)
- **A part that overhangs the outline needs a panel request in the order** (DroneChirp-TXR RC2.1: six SMAs 4.6-6.2 mm
  past three edges of a T; "Edge Rails: Added by JLCPCB" alone would have let a rail or a tab land on a jack). (DroneChirp-TXR RC2.1, 2026-12-01)
  - Put the rails on the pair of opposite edges that needs the smaller routed gap. The gap is the overhang plus 1 mm
    along any edge a part overhangs, and 2 mm elsewhere.
  - Tabs (at least 4 mm wide) go only where nothing overhangs within 1 mm, and never on a narrow bridge beside a slot.
  - **Say it in the PCB Remark first:** the order record that comes with the production file held only that one. BenchRF asked for rails on the short edges in the Assembly remark, in a text in the
    zip and in a drawing; JLCPCB's file had V-cut rails on both long edges, through the lands of 22 edge jacks, and the record had the PCB Remark in Chinese and not a
    word of the Assembly remark. (BenchRF, 2027-01-01, found in the production file) BenchPower, same batch, the same: rails and V-cuts under an XT60 and eight USB sockets. Its zip had `yg/` in lower case and no `4te.json`.
  - Send the rest too: a paragraph in the Assembly remark, the text in the Gerber zip, and a drawing. Then check the
    production file's panel against the drawing before confirming. DroneChirp's mfg/fab_notes.py panel_plan() computes
    it from the courtyards.
  - Measure the overhang from the courtyard as well as F.Fab: an SMA jack's footprint had one dot on F.Fab, so the script that wrote the remark
    named the cages at the top and missed thirteen jacks, eleven of them past the bottom edge by 7.5 mm. (ECP5-white-rabbit, 2026-12-24, found in review)
  - Jacks past two **adjacent** edges leave no pair of opposite edges free. JLCPCB's help pages (read 2026-12-24) put 5 mm rails on
    two opposite sides by default, and add them to a board under 70 x 70 mm for Standard PCBA. "Rails on the south and west edges
    only" was a request outside the form, on a 100 x 58 mm board. Its four end-launch jacks now go on by hand, and the release stops
    if a placed part's pad comes within 0.2 mm of the outline. (DroneSAR-C, 2026-12-24, found in a review of the order's files)

## Release folder and upload files

- **Fill zones in the file you ship.** GPSDO's committed board had **no pours**: zones
  were filled into a copy for DRC, and the original went to the gerbers (GPSDO r29 #18).
  Count `filled_polygon` in the shipped `.kicad_pcb` and fail on zero.
- **The gerber job file states a stack-up and a finish, and a generated board states KiCad's defaults.** An impedance-controlled
  six-layer board's release, not yet ordered, had a stack-up in its `.gbrjob` that nobody had chosen, against the one in its notes. Write the real
  one into the board file, and have the release compare the job file's layers, thickness, finish and revision with the design's.
  (BenchRF, found by an outside reviewer, 2026-12-23)
- **Upload files:** gerbers zip, BOM (one line per LCSC code), CPL (KiCad native), CPL
  JLC-corrected, assembly notes to paste, and a cost estimate. Write `release/` so that
  Jason uploads exactly that folder.
  - **CPL file names** (Jason, 2026-10-08): `<board>_cpl_jlcpcb_upload.csv` is the one he
    uploads, with JLCPCB's rotations and positions; `<board>_cpl_kicad_native.csv` is
    KiCad's own numbers, for reference. The names say which file goes to JLCPCB, which
    `_cpl.csv` beside `_cpl_jlc_corrected.csv` (GPSDO, Icepi) or `_cpl_native.csv` (ECP5)
    did not. Every board of the time was renamed to it; a plugin's `CPL-<board>.csv`
    (SyzygyRadioDrivers) is renamed after each run.
- **Rehearse the release while the board is still being routed.** Give the release script a switch that takes the unrouted board, skips the rule check and writes to a
  scratch folder. Codes, stock, footprints, rotations, notes and cost need no tracks. The rehearsal found two crashes in the script and two parts with no
  rotation, hours before they could have held up the order. (ECP5-white-rabbit, 2026-12-24)
- **The day-of-order stock check must know what has been bought ahead.** Six scarce parts had been paid for and lay in the account, and the release script would still have asked the public shelf for them and failed: 4 of one were
  left there a day later, where the order takes 6. The script holds a list of code and quantity, counts those as in hand and leaves them out of the cost. (ECP5-white-rabbit `mfg/make_release.py`, `AHEAD`, 2026-12-31, found in review)

## Fab review

- **Fab review.** JLCPCB may return a "gerbers_Y11" set to confirm. Compare it with what
  was sent: hole counts, NPTH, outline (Lorenz P11).
- **A pad that runs to the board's edge** (an end-launch SMA's centre pad, CostasLink-FMC 2026-11-26) breaks the
  copper-to-edge rule on purpose. Give DRC a rule for that footprint's pads alone, never a relaxed board-wide
  clearance; say in the order's notes that the pad meets the routed edge by design; and look at it, with the part's
  pads on the other face, in JLCPCB's preview before paying. State the board thickness the connector's slot needs (`guide/mechanical/`).
- **Reading JLCPCB's "Confirm Production file" zip** (CostasLink, 2026-10-17, the full
  worked case in `CostasLink-PYNQ-Z2/mfg/PRODUCTION_FILE_CHECK.md`).  The zip
  (`<name>_Y21.zip`, about 17 MB) holds `ok/`: their CAM layers named `tl bl l2 l3`
  (copper), `ts bs` (mask), `to bo` (silk), `drl`, `ko` (outline with rails), `vcut`, `sk`
  (the tented vias), `qrt qrb` (QR places), all RS-274X in inches 2.6; `YG/`: the upload
  echoed back (check it is byte-identical to the release zip); and `YG/4te.json`, the order
  record in GBK (`iconv -f GBK`: layers, thickness, copper, finish 沉金 = ENIG, 过孔塞油 =
  tented vias, 不加客编 = no order number, the rails remark).  Check it by rendering, not by
  reading: `pip install --target <scratch> gerbonara`, `GerberFile.open(...).to_svg(force_bounds=
  panel frame)` for theirs and ours (ours offset so the outline sits at the panel's board
  position), inkscape to PNG at 20 px/mm, threshold, numpy diff, erode 2 px to drop the
  polygon-conversion slivers, label what survives and match it to pads with pcbnew.  Expect
  exactly: non-functional pad removal on the inner layers (through-hole pins with no
  connection on that layer lose the annulus; connected ones keep it), the rails with their
  V-cuts, tooling holes, fiducials and QR places outside the outline, plated drills 0.13-0.15
  mm over finished size, vias unchanged.  Anything else on the board itself is a question for
  them before confirming.  The record carries no stack-up field; that is read off the order
  page.  Do not commit the zip (`*_gerbers_Y*.zip` is ignored); commit the check.
  - **To refuse the file you have a box of about 500 characters and one zip.** Put every change into the note itself, and into the zip a drawing of wrong and right, a text
    (English and Chinese) and the uploaded Gerbers unchanged, in case the upload replaces them. (BenchRF, 2027-01-01)
  - **A script does it in 15 seconds with shapely alone:** BenchRF's `tools/production_file.py` compares layers, holes, filled holes, rails and edge lands, and holds
    their copper against the circuit. In a six-layer file with impedance control the artwork is *not* the upload: tracks are 0.025 mm wider and the 50 ohm lines 0.038, which we
    read as the etching allowance, and a V-cut edge has its copper drawn back to 0.40 mm. This record does name the stack-up. It compares every pad,
    ring and mask opening by its own size as well: via rings had grown by 0.05 mm a side inside. (BenchRF, 2027-01-01)
  - **Look for thin rings too: an eroded picture hides them.** JLCPCB had turned all 256 pads of a 0.8 mm BGA from free ones (copper 0.32 mm, mask opening 0.47) into ones that the mask covers
    at the edge (0.42 and 0.345). Two comparisons passed over it, because both first rub out differences thinner than some 0.04 to 0.1 mm. Widen your own shape by the usual growth plus 0.005 mm, take it
    from theirs, drop only specks under 0.0002 mm2, and do the same the other way round; then count by part. Usual growth a side in a six-layer file without impedance control: 0.0125 mm outside,
    0.010 inside, 0.013 for the mask. (a private radar receiver board, 2027-01-01, found in the production file)
  - **A customer panel of mouse bites, 4 layers, came back right:** GPiBridge's `tools/production_file.py` compares one, and plants twelve faults into a copy to show that it would see them. Harmless there:
    0.65 mm holes in the slots' corners, inside the cut; the mask opened 0.1 mm along every cut and 0.125 mm round unplated holes, over no copper; a masked-over plated hole opened at the hole alone.
    Which holes are plated stands only in the ODB++ job (`ok/*.tgz`, `steps/edit/layers/drl/tools`), not in `drl`. Their layers may end in clear polarity: a fault planted at the end needs `%LPD*%` first. (GPiBridge, 2027-01-01)
  - **For a board that must last through many changes of temperature, ask beforehand that BGA pads stay as drawn.** A pad free of the mask stands more of them than one under its edge, say the makers of
    FPGAs. For two boards on a bench it does not matter. (the same file; what JLCPCB answers is not known yet)
