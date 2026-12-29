# The JLCPCB package and the order

What the fab can make, the BOM and its cost, the order form, the release folder and the fab's review.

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
    vias that has no via hole in a pad; one that has is ordered as in
    "A via hole in a pad is ordered Epoxy Filled & Capped, never Plugged".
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
- **A part that overhangs the outline needs a panel request in the order** (DroneChirp-TXR RC2.1: six SMAs 4.6-6.2 mm
  past three edges of a T; "Edge Rails: Added by JLCPCB" alone would have let a rail or a tab land on a jack). (DroneChirp-TXR RC2.1, 2026-12-01)
  - Put the rails on the pair of opposite edges that needs the smaller routed gap. The gap is the overhang plus 1 mm
    along any edge a part overhangs, and 2 mm elsewhere.
  - Tabs (at least 4 mm wide) go only where nothing overhangs within 1 mm, and never on a narrow bridge beside a slot.
  - Send it three ways: one paragraph in the Assembly remark, the text in the Gerber zip, and a drawing. Then check the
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
