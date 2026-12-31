# The JLCPCB package and the order

What the fab can make, paste, panels, hand-soldered parts, the BOM and its cost. The order form, the release folder and the fab's review are in [`order-form-and-release.md`](order-form-and-release.md).

## JLCPCB capabilities and limits

- **JLCPCB options that constrain a design** (read on their capability and help pages,
  2026-10-07, for the Halloween board; re-check, they change):
  - **Colour decides the assembly service.** Economic PCBA does 4-layer boards in green
    only; purple, black or any other colour on 4 layers means Standard PCBA, whose
    smallest single board is 70 × 70 mm. Smaller boards go on a panel, or ride as
    break-away tabs on a bigger one.
  - **An assembled panel stays inside 250 × 250 mm.** JLCPCB accepts bigger "at the
    customer's risk": it warps through two reflows, and an engineering question follows.
    Plan a multi-design panel inside it from the start; turn a tall board 90° if that
    is what fits (OWLternating Current: 323.6 × 154.2 mm became 245.2 × 223.2 mm).
  - **Standard PCBA loads a feeder for every Extended code, up to a ceiling of $132.33:** ECP5's
    cart had it for 49 codes (2026-10-08), BenchPower's for 75, and BenchRF's
    36 cost $93.00 (2026-12-28): $2.58 a code below it. So merging Extended codes saves
    the fee on a board with few of them, and nothing on one with 75.
  - **Locating posts.** JLCPCB's own drawing of a part can put its posts somewhere other
    than the maker's land pattern does (the MSK12C02 slide switch: 0.30 mm further from
    the pins). Make each hole take both, and check every NPTH post against their drawing.
  - **2 oz outer copper** on multilayer boards: the solder-mask dam needs 0.20 mm
    between pads (0.10 mm at 1 oz), and the minimum track and gap is 0.15-0.16 mm (design
    to 0.2 mm). Inner copper is 0.5 oz unless ordered; 2 oz inner has been tied to the
    JLC3313 stack-up, which changes every impedance.
  - **Measure the mask dam between an RF pad and a ground land on the plotted gerbers**
    (DroneChirp-TXR's B8666 SAW, 2026-12-09). Since the June 2025 LDI upgrade JLCPCB opens the
    mask 1:1 with the pads, and the bridge minimum is 0.10 mm (green, 1 oz; 0.13 black or white).
    A small RF part whose maker's land leaves 0.06-0.10 mm between a signal pad and a ground bar
    has no dam, or one a few microns over the rule, and one solder bridge shorts the filter. Read
    the F.Mask and F.Paste flashes back, find the narrowest signal-to-ground dam, and if it is
    within about 0.02 mm of the minimum make the lands solder-mask-defined (a negative pad mask
    margin, the paste margin to match) down to the part's own terminal size. That leaves the
    copper, and any EM-verified line into it, unchanged. The B8666 went from 0.1025 to 0.125 mm.
    From the board file, before anything is plotted: each pad's shape grown by its own mask margin, and the distance between every
    two neighbours of different nets. DroneSAR-C's narrowest is 0.130 mm, at a 1 x 1 mm switch of 0.35 mm pitch whose pads carry
    0.03 mm; at 0.08 mm its pins stand in one opening, which is the fault the check is proved with (`tools/mask_check.py`, 2026-12-24).
    **A narrower dam is not made narrower, it is taken away:** JLCPCB "will automatically remove the solder mask dams to form a single gang opening" (its page on solder mask, read 2026-12-26).
    A ball grid is where it bites. TI's 0.4 mm pitch, 0.23 mm lands and an opening 0.04 mm wider (TI draws up to 0.05) leave 0.090 mm, so all 12 balls of eight chips would have stood in one
    opening. The same capabilities page asks 0.09 mm from an opening to the next track, and that was 0.068. With 0.015 mm both hold (BenchPower, `tools/plotted.py`, before the order).
  - **Lead time:** a 4-layer board takes 2-5 days, Standard PCBA at least 4 more, and
    parts not in stock 9-15 days of global sourcing. To the US, DHL and FedEx Express
    are for corporate accounts; individuals get UPS Express Saver (DDP, 4-5 business
    days). Plan on about two weeks from order to door.
  - **Duty:** DDP pre-collects a flat 35 % on PCBs and assembly, 40 % on 3D prints.
    JLCPCB's own table (news page, March 2026; tariff FAQ updated September 2026): PCB 35 %,
    SMT 35 %, a stencil ordered on its own 90 %, CNC and sheet metal 40-90 % by material.
    They set the rate "based on the product type and material", not on the usage Jason
    picks at checkout, and "reserve the right to replace the HS code to match the actual
    product". The field is the form's **Product Type**: Industrial/Consumer electronics,
    Aerospace or Medical; every board of Jason's so far is Industrial/Consumer electronics.
    So the usage choice is a truthful description for the declaration, and
    no truthful choice is cheaper than another: pick the board's real primary use (Jason's
    boards are all research, teaching or hobby; the Halloween board is a child's
    decoration), never a category picked for an exemption (ECP5 P38, 2026-10-08).
    The menu itself is **Product Description** on the page Quote & Order. Under "Reserch\Education\DIY\Entertainment" it has DIY Hobby Circuit Board 902300 (models
    for demonstration only), Development Board 847330, Programmable Controller 853890, Video/TV Game Player 950450 and Others. (Jason's screenshot, 2026-12-24)
  - **JLC3DP** prints SLA, MJF, SLS and FDM (8001 resin is clear or translucent) but
    nothing glow-in-the-dark; JLCCNC mills acrylic (polished edges on request) but
    nobody in the group laser-cuts it.
- **Count holes per square metre before the order:** JLCPCB charges extra above 150,000 (its help page of 2026-12, which shows the amount only as a
  picture). A board stitched with ground vias gets there easily: BenchRF has 2,968 on 200 x 74 mm, 200,000 a square metre. Print the figure in the
  order's notes and read the charge off the cart. (BenchRF, 2026-12-23; not ordered yet)

## Holes and slots

- **A hole under another part's body: tent its ring on that side.** The USB-C's slots and peg hole lie under the
  GPIB plug's standoff plate, which rests on the back. With the back ring under mask, solder that runs down the slot
  cannot stand proud and tilt the plug. (GPiBridge rev B, 2026-11-21)
- **JLCPCB's slot rules:** no unplated slot under 1.0 mm wide, and a plated slot should be at least twice as long as
  it is wide. A connector peg's slot drawn by its maker can fall under both: use a round hole the peg fits. (GPiBridge rev B, 2026-11-21)

## Paste layer

- **Paste:** check the paste layer. Every pad that needs solder has an opening; test
  pads, fiducials and edge contacts usually do not; a large exposed pad gets a
  window-pane pattern (about 50-70 % coverage) so the part does not float (Rosenberg).
- **A library footprint can be right in copper and wrong in paste.** KiCad's Samtec FMC footprint matches the
  drawing but has pad-sized paste apertures; Samtec asks for larger ones so the solder charge touches paste.
  Check the paste layer of every connector with solder charges or balls against the maker's stencil drawing. (CostasLink-FMC, 2026-11-25)
- **A part marked do-not-fit still has paste in KiCad 10's gerbers.** 32 LED lands meant for a hand and an iron would have come back
  with solder humps. Plot the paste from a copy of the board with those openings removed, and give the variant that fits them its own gerbers.
  (EGGdy Currents, outside review, 2026-12-24, `without_paste` in `mfg/make_release.py`)
- **No paste on the lands of a part that goes on by hand after the oven.** An end-launch SMA jack's five lands carried paste, 120
  lands a board. Reflowed with no part on it, the paste stands as a dome on each land, on an edge that must enter the jack's 1.73 mm
  slot at up to 1.70 mm of board. Take the paste layer off those pads in the footprint; copper and mask stay. Found in a review of
  the order's files, not at the fab. (BenchRF, 2026-12-24)
  - The same for a part that is not fitted. An unfitted 0 ohm that selects a regulator's 1.6 V step had paste on both lands: bridged,
    the amplifier's 5.0 V rail is 6.6 V. Two reviewers found the paste; neither could know what the resistor did.
    The generator takes the paste off every part marked not fitted or left out of the position file, puts it back when
    one becomes fitted (CostasLink-FMC's did not, 2026-12-28), and a check fails on any
    that has it (`tools/mask_check.py`, proved with paste put back). (DroneSAR-C, 2026-12-24)
- **Where paste is printed onto holes in a pad, the order's remark names those holes by diameter and count.** A QFN-24's centre pad
  had nine 0.25 mm holes under its nine paste windows. They are pads of the footprint, so the drill file listed all 252 as component
  holes (`ComponentDrill`), apart from the 3,231 vias, and the remark asked to fill "the vias". Left open, each drinks part of its
  paste. The remark now says "every plated hole of 0.20 and 0.25 mm, 3,483", and the order's notes say to look for the centre pads'
  holes among the filled ones in the production file. By eye: lay the paste layer on the drill file. Found in the same review.
  (BenchRF, 2026-12-24)
- **Weigh the solder under a heat pad against the stencil drawing in the part's own data sheet.** Windows cut to keep clear of holes had left 26 % and
  67 % of what the makers draw, and no check asked. For a flat case half of the land may do. A case on bent leads holds its pad 0.05 to 0.15 mm above
  the board, and the solder has to bridge that: it needs the whole amount. (a private radio project, 2026-12-31; computed from the paste file, found
  by a second reader)
  - **Two ways out:** windows round the holes with ribs of 0.20 mm for the stencil (96 % reached), or no holes in the land where the part has little
    heat to lose (0.05 W: one window, 88 %).
  - **Put every part with a hidden joint on the X-ray list,** not only the hottest one. A chip whose middle pad is its only ground comes first.
  - **A land that agrees with its drawing says nothing about its paste.** On a sister board the openings under a 28 W transistor printed 68 % of the
    drawn volume, and those under three switches 71 %. A pad that stands on a copper slug needs more, not less: the slug's top may lie 0.05 mm low,
    and 68 % leave 0.043 mm of metal. KiCad's own footprint of a SOIC-8 with a heat pad prints 62 %. (KiCad 10.0.7; a private radio project,
    2026-12-31; computed from the makers' stencil drawings)
  - **Count only the paste that lies under the part's own pad, and write the stencil's thickness into the notes.** 106 % on the board's copper were 94
    % under the part; the rest can bead beside it. Without the thickness no volume is known. (a private radio project, 2026-12-31; computed from the
    maker's drawing, found by a third reader)
- **Make the hand-solder list from the circuit, not from the position file.** KiCad leaves a footprint marked "exclude from position
  files" out of its export, so a list filtered from that export held the header and not the three shield frames, which were then in no
  list of the release. Both reviewers of the order's files missed them there. (DroneSAR-C, 2026-12-24)

## Panels and two-sided assembly

- **Two-sided assembly at JLCPCB means Standard PCBA, whose smallest board is 70 x 70 mm.** A smaller one goes on a panel, or as a
  single PCB to which JLCPCB adds two V-cut rails (and takes them off, if asked). V-cut wants copper 0.4 mm from the cut, no ceramic capacitor near
  it, and an outline that may be 0.4 mm off: else draw a panel with mouse bites, and say where tabs must not go
  (connector mouths, a peg near the edge). (GPiBridge rev B, 2026-11-21, 2026-12-27)
- **JLCPCB counts panels, not boards:** so do the form's quantities and the assembly minimum. A 2 x 3 panel makes
  the smallest order 30 boards, 12 assembled; count stock and cost from panels. (GPiBridge rev B, 2026-11-21)

- **Compare what stands off the board's edges with where the notes put the rails.** The notes of the board before said "rails on the long edges"; the new board
  had two right-angle SMA jacks 7.5 mm over one of them. List every body past the outline by edge, choose the rails from that list, or write in the
  assembly remark which jacks go in after the rail is off. (a private radar receiver board, 2026-12-23, found in the author's review)
  - **"Added by JLCPCB" alone leaves them free to join the rails with a V-cut: compute from the board whether it may.** DroneSAR-C's notes said "any two opposite edges",
    looking only at bodies past the outline. Its pour ends 0.30 mm from the outline (a V-cut wants 0.4), the lands of its hand-soldered edge jacks run to 0.0 mm, and 0402
    capacitors stand 0.64 mm from one edge, where a breaking tab bends them. The release now measures copper to each edge, names the two edges, asks for tabs
    and a routed gap in the Assembly remark, and lists the stretches without tabs in a text in the zip. (DroneSAR-C, 2026-12-24, found by a sister board's reader)
- **Every sentence of the notes that describes the board comes from the board file.** A fixed sentence announced "long mask openings" over the RF lines; the layout had
  given them up before and the mask layer held only the fiducials. A fab engineer stops such an order with a question. (the same board)
  Let the script that knows the board write the notes, and check the mask against them: one set of notes called the holes under the chips open, and
  the mask had closed them. (a private radio project, 2026-12-31; found in review)
- **Make the whole order package while the board is on hold, under names that cannot be uploaded by mistake.** While a hold file stands, the release script writes to
  `mfg/draft/`, puts DRAFT_DO_NOT_ORDER in every file name and heads the notes with the reason. Rotations, stock and cost were then settled before the last blocker
  was, and four faults came out of it. (the same board)
- **A small plug-in board with parts on both sides and gold contacts has to be ordered as a panel, and the panel decides whether it can be bevelled.** JLCPCB assembles both
  sides only from 70 x 70 mm, bevels only a piece of 50 mm or more, and cannot bevel contacts that stand inside a V-cut panel. "Panel by JLCPCB" does not
  serve: "we panel those PCB with rectangle and round shape only", with V-cuts (their page Instructions for ordering, read 2026-12-24). Put the contacts of all boards on one
  open outer edge, rails on the other three, mouse bites where no pad is within 1 mm. Two boards on a panel make the smallest assembled order four. The
  board file can be copied at text level (KiCad 10 names nets by string), so nothing is filled or routed again: `RabbitEars/gen/panel.py`.
  (RabbitEars, 2026-12-24; ordered that day, not built yet.)

## Through-hole and hand-soldered parts

- **Nothing hand-soldered, except a host socket that costs more than a few dollars to
  have fitted.** Every part is assembled by JLCPCB, through-hole included (SMAs, RJ45, DIP
  switch, 2.54 mm headers at their own lengths, Pmod sockets) (ECP5 P26: "I don't want to
  hand solder anything"). The exception (GPSDO rev B's J4001; CostasLink Prompt 15, Jason:
  "if it costs more than a few dollars to have JLCPCB solder the raspberry pi connectors,
  I'll do that myself. I'd like them to do SMAs and small-pin headers"): a 2x20 socket on
  the BACK, alone there, makes the order two-sided (a second setup, a second stencil, its
  feeder: about $38 before duty, $51 with it), so it goes in `hand_solder_bom.csv` with its
  LCSC code to order loose, and the order is one-sided. Price it every time; when nothing
  else is on the back and the saving is more than a few dollars, Jason solders it.
  A strong preference, not a law (Jason, 2026-12-22; "Weigh a rule by what it records" in `AGENTS.md`): to save the last
  penny he will solder more. The
  same list carries what ships loose (jumper shunts, with each jumper's position).
- **Through-hole parts: have JLCPCB fit them** (Jason, 2026-10-06, ECP5: "even if it costs
  extra"; the one exception is the back-side host socket of "Nothing hand-soldered, except a
  host socket that costs more than a few dollars to have fitted"). JLCPCB's THT labour is a
  per-order fee (about $3.58, Icepi jlcbuild J1) plus a
  per-joint rate, and every USB-C's soldered shell legs already put the per-order fee on the
  order, so after that each through-hole part costs only its joints and its code. The SMAs, the
  RJ45, the DIP switch, the 2.54 mm headers and the Pmod sockets go in the BOM and CPL like
  everything else, and the cost estimate counts their joints (ECP5 `mfg/make_fab.py`).
  - **Order each header at its own length, not as a strip to snap** (Jason, 2026-10-08, ECP5
    build 33's preview). A 1x40 / 2x40 strip (C2337, C29952) is what JLCPCB stocks and draws,
    so the preview showed every jumper as a 100 mm bar centred on its pin 1, running across
    the board and off its edges, and nobody can check a placement in that. GPSDO was built
    from strips, but the exact parts are stocked, cheaper per header (about $0.02 against
    $0.13), and fit the footprint by pin number like any other part: XFCN PZ254V-11-02P
    C492401, -03P C2937625, -04P C2691448, -06P C492405 (one row), PZ254V-12-16P C492425,
    -18P C492426 (two rows). Their drawings' origin is the middle of the pins, so the
    release's datum shift moves the CPL point there from KiCad's pin 1.
  - A header's "value" is the jumper's name (TERM, RAILS): check its code for the pitch, not
    the name.
  - Say which through-hole parts are keyed (SMA, RJ45, DIP) and which the preview must show
    pointing the right way (SMA barrels off the edge, Pmod openings off the edge).
- **High voltage beside a hand-soldered pin needs far more room than the board maker's least distance.** Logic tracks ran 0.175 mm from the 50 V pins
  of two plugs that are soldered by hand or by a selective machine, and holes on 50 V stood 0.16 mm from a 3.3 V track and from slow control lines.
  The rules check was clean. One small bridge of solder there puts 50 V on a logic line and destroys what hangs on it. Give the 50 V nets a distance
  class of their own before the router starts: 0.5 mm, and 1 mm round the hand-soldered pins, were the reviewer's proposal. (a private radio project,
  2026-12-31; measured on the board file in review)
  In the cured layout those pins have their 1.0 mm, and the pairs closer than 0.5 mm on the bottom fell from 42 to 7. (a private radio project,
  2026-12-31; measured on the board file by a second reader) What was left is worth two rules:
  - **An exception in a distance rule needs a layer.** The rule let copper come closer within the outlines of seven small chips, on both faces of the
    board. On the far face there is no chip, and a 50 V via stands 0.19 mm from a 3.3 V track there.
  - **After a cure for distance, measure the places that it was not meant to change.** Beside a chip's low-voltage pin the 50 V pours came from 0.25
    to 0.15 mm, because the new rule allows it.
  - **Both are cured as drawn: split such a rule by face and by kind (pin, track, via, pour).** The 50 V keep 0.5 mm on the outer faces and 1.0 mm at
    hand-soldered pins. Closer is allowed only at named chips, and only on the face where these stand. A pour keeps 0.25 mm from their pins: pin to
    pin has to be close, pour to pin has not. The split found 27 places, and all were moved. In KiCad 10.0.7 the exception has `(layer "F.Cu")` and
    `A.memberOfFootprint('U1')`; beside `A.intersectsCourtyard('U1')` it needs `A.Type != 'Zone'`, or a whole pour counts as inside the courtyard. (a
    private radio project, 2026-12-31; checked on the board file, nothing built)

## BOM and cost

- **BOM.** One line per LCSC code. "51R1%" and "51R" mapped to one part produced
  JLCPCB's "multiple lines matched to the same part" (GPSDO P32).
- **Annotated BOM.** Price per item and for N boards, stock with the time of the query,
  Basic/Extended/consigned, and a note for anything to look at (GPSDO P23).
- **Landed cost.** The US has no de minimis exemption any more. JLCPCB pre-collects duty
  under DDP, which they band at 35-90% of the goods' value. Price boards with shipping
  and duty.
- **Cost estimate:** board, parts, setup, stencil, Extended fees, SMT and THT joints,
  shipping and duty, for 1, 2, 5 and 20 boards. Note the quantity break where
  panelising pays (Icepi P31).
  - **Itemise it as JLCPCB's cart does, and calibrate every line on a real order** (ECP5,
    2026-10-08: 5 PCBs, 2 assembled, $616.06 in the cart; 2026-10-09 with every option set:
    $727.90, PCB $159.17, PCBA $566.41, depanel $2.32; the model gives $615.97 and $727.89).
    JLCPCB's components line ran 0.66 % above the API's prices on both, unexplained; BenchPower's
    (2026-12-28, 110 codes, $439.71) is the API's to the cent, with no markup: the larger of parts
    needed + `lossNumber` and `leastPatchNumber`. That cart (200 x 150 mm, one side, $790.67) also shows the
    stack-up fee ($33.08) not growing with the board, 0.2 mm holes at $20.51 plus the 4-wire test
    ($18.66), and no fixture. Fixed per order: 6-layer engineering $33, confirm production file $1.05, Standard PCBA setup $51.50
    and stencil $16.54 (both sides), hand-soldering labour $3.61, PCB assembly fixture
    $16.54, packaging $0.51, special components $0.12, depanel $2.32. Scaled: the 158 x 119
    6-layer ENIG board $2.64 a PCB; feeder loading $2.70 per Extended code (49: $132.33);
    SMT $0.0017 per pad plus $1.50 a board; through-hole $0.0157 per joint; X-ray $1.65 a
    board. Components: JLCPCB buys the parts needed plus each line's attrition (the API's
    `lossNumber`, 10 extra 0402s) and at least a feeder's minimum (`leastPatchNumber`), at
    that quantity's price break. Ask Jason how many will be assembled: he orders 5 PCBs and
    assembles 2.
  - Calibrate against JLCPCB's cart. GPiBridge (5 boards, 2 assembled, 4 layers, ENIG,
    60 x 25.5 mm): $24.80 PCBs + $60.56 assembly; GPiBridge Lite $25.85 + $40.18
    (2026-10-06). The estimate was about $5 low on each: it left out the through-hole
    labour that the USB-C's soldered shell legs bring. ENIG is most of the PCB price at
    this size.
  - **Three buckets, from the generator** (CostasLink, 2026-10-09, `mfg/cost_estimate.py`): JLCPCB (the
    boards, the assembly fees as the ECP5 cart calibrated them, their parts with attrition, 35 % duty,
    shipping), Digi-Key (the consigned lines plus tax, shipping and the shipment on to Shenzhen) and
    "other" (the bench and the field: attenuators, pigtails, antennas, power banks).  Say which lines
    are the cart's, which the API's and which a model with a range, and where the money could move
    (an Extended code merged, a consignment avoided) before Jason asks.
- **What an 8-layer, impedance-controlled order costs at JLCPCB (a real quote, DroneChirp-ECP5, 2026-12-01).** Read
  by Jason from JLCPCB's form. Screenshot: `DroneChirp-ECP5/docs/images/jlc/jlc_8layer_price_quote_2026-12-01.png`;
  the stack-up dialogs are beside it.
  - **The order:** 5 bare boards, 80 x 235.5 mm, 8 layers, 1.6 mm, FR4 TG170, ENIG 1 U", 1 oz outer / 0.5 oz inner,
    stack-up JLC08161H-7628, impedance control +-10 %, Epoxy Filled & Capped vias, smallest via 0.15 mm hole on a
    0.25/0.3 mm pad, Confirm Production file, flying-probe test.
  - **The price:** **$277.57** (desktop price from $272.57), built in 7-8 days, plus UPS DDP $30.40 for 0.51 kg.
  - **The line items:**

    | Item | Cost |
    |---|---|
    | Engineering fee | $99.00 |
    | Stack-up fee | $50.40 |
    | Min via hole size | $37.76 |
    | Impedance control | $33.08 |
    | Surface finish | $18.80 |
    | 4-wire Kelvin test | $17.79 |
    | Board | $15.60 |
    | Material (TG170) | $4.09 |
    | Confirm Production file | $1.05 |
    | Via covering (filled and capped) | $0.00 |

  - **The levers:**
    - The 0.15 mm hole costs $37.76, and it forces the 4-wire Kelvin test ($17.79): about $55 an order. On 8 layers holes of
      0.2 mm or more avoid both, so use 0.15 mm only where a 0.8 mm-pitch BGA's fan-out needs it. **On 4 layers 0.25 mm already costs**
      (the next rule).
    - The board area itself is cheap; the fixed fees dominate at 5 pieces.
  - **Two more things the form says:**
    - JLC08161H-7628 and -3313 are "special" stack-ups that don't allow economic PCBA (Standard PCBA only);
    - filled-and-capped vias are free on 8 layers, as on 6.
  - Assembly (PCBA) is on top of this.
- **Every different design on an assembled panel costs a whole set-up fee, and a word in the silkscreen makes a different design.** Nine hearts
  that differed mostly in their sayings came to $592.45 where the model said $228.47, and Jason did not order: "This is too expensive for me to order today".
  - **Assembly:** the "Panel" line is the set-up fee times (designs - 1): Standard $25.56 for one side and $51.12 for both, Economic $8.18
    (JLCPCB's assembly price page, updated 2026-10-22; the cart's 8 x $25.75 = $206.00 agrees). Three boards' scripts had it as a flat $8.21.
  - **Bare panel:** a second line, also called "Panel", $16.54 for each design beyond the first: $132.33 for nine, $16.54 for two (GPiBridge, 2026-12-28).
  - **What counts:** "if the traces/silkscreen/ solder mask in your PCB is different, as long as it can be separated" (their page "different design in your PCB files").
    So copies of one board, and what makes each its own is added by hand afterwards.
  - **Make the build prove that the copies are copies.** Part numbers in the silkscreen are enough to make eight equal boards eight designs, and so is one track that a router
    laid differently: route one and copy it, print no designators, and compare copper, mask, silkscreen and holes of every copy with the first (leave out the mouse bites: each copy has
    its own neighbours). `tools/board_check.py` in Hertz to Heart does; a via moved by 0.02 mm and one changed letter were both caught. What differs in the parts alone (a zener's
    value, places left empty) stays in the BOM; whether JLCPCB's assembly calls that one design is not known yet, so say it in the Assembly remark. (2026-12-25)
  - **Decide the number of designs before the art,** and have the cost script print the total for fewer: `cost_md()` in Hertz to Heart's `mfg/make_release.py`.
  - **Count the parts on the side that has fewer.** Four LEDs were all that stood on the top of a board with two designs, and they made it a two-sided
    assembly: set-up, "Panel" and stencil all double, about $62 before duty. Solder such a handful at home, or move it. (EGGdyCurrents, 2026-12-24)
  - (HertzToHeart, 2026-12-24, Jason's screenshots of the quote)
  - **Two boards that differ only in mirror image or in a slot cost a second smallest order.** With a price per area and a smallest order of three,
    one design that serves both places halved the first bill, from $3,050 to $1,514. Ask early whether the two can be the same. (a private radio
    project, 2026-12-30; computed from one maker's public price)
- **On 4 layers a hole under 0.3 mm costs about $43 an order.** Choosing 0.25mm/(0.35/0.4mm) added $19.55, and the form then selects the 4-Wire Kelvin
  Test ($18.95) and FR4 TG155 ($4.21) by itself; 0.3mm/(0.4/0.45mm) adds nothing. Draw the vias with 0.3 mm holes from the start: changed afterwards, a 0.45 mm via keeps
  a ring of only 0.075 mm, and holes come too close. (HertzToHeart, 5 panels of 163.8 x 222 mm, 2026-12-24) Try it all the same, with the pours filled again
  before the check: on EGGdyCurrents 377 holes went from 0.25 to 0.3 mm with no via moved and nothing but the ring to accept.
  The router's via is not the only place: Raspberry Pi's RP2350 footprint and regulator layout bring 0.25 mm holes of their own (17 there), and one is enough to pay the whole fee.
  Set the board's least hole (`min_through_hole_diameter`) to 0.3 mm, so that DRC stops the next one. (EGGdyCurrents, 2026-12-25; tried with one via and one pad put back to 0.25: both caught)
  Then look at the paste: holes that stood between the stencil's windows under an exposed pad now reach under them, eight of them on Hertz to Heart's LP5036, and DRC says nothing. Put the windows between the holes, but not under a PowerPAD TSSOP: it stands off the board, and TI prints over its vias. (EGGdyCurrents, 2026-12-26)
- **Look up every part's moisture level: it decides "Bake Components" either way.** RP2350 (QFN-60) and LP5036: level 1, No. WS2812B-2020-V6: 5a,
  24 hours out of its bag: Yes, about $8. "Within 168 hours" is level 3. (HertzToHeart, BenchPower, ECP5-2ADC-2DAC, 2026-12-26)
- **A release script that skips parts with no LCSC code silently drops consigned parts.** List consigned parts in the
  BOM and CPL with JLCPCB's code where one exists (even at stock 0) and a consignment CSV beside them. List hand-fitted
  mechanical parts separately (mfg/make_release.py). (DroneChirp-TXR rev B, 2026-11-23)
- **Make a release in a side folder, and let it take the old one's place only when every check has passed.** A script that empties `mfg/release/` first leaves
  half a release behind when it stops, and files from two runs look like one. Here a code that JLCPCB gives only to the customer's own account
  (a sent-in part that is not in the public list) would have stopped it half-way. Name such a part, pass it over, and say that its pin 1 must be looked at by hand.
  (ECP5-white-rabbit, 2026-12-24; dry runs with an invented code and with a wrong one: the first is named, the second leaves the old release untouched)
- **A press-fit part needs "Press-Fit Hole: Yes" and its hole sizes in the PCB remark.** JLCPCB's plated holes are +0.13/-0.08 mm, its press-fit holes +-0.05 mm
  (0.55 to 2.0 mm, multilayer ENIG boards, "Mention the specific holes in PCB Remark"). TE's SFP+ cage 2007198-1 asks for 0.95 +-0.05. Let the script count
  the holes from the board, and fail if another part shares their sizes. (JLCPCB's capabilities page and TE's drawing, read 2026-12-24; ECP5-white-rabbit)
