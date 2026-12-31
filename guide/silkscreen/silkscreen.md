# Silkscreen and board text

## The board explains itself

The board should be usable without the schematic. It must be obvious how *not* to make a
mistake with an input level or a plug direction (GPSDO P7).

## Identity and part names

- **Identity:** the board name; "by Jason Gallicchio and Claude"; the URL; the date; and
  "rev A", the least prominent of these (Lorenz P1, P5, GPSDO P10). Add a QR code with
  its URL printed under it when there is a web page (Lorenz P2, P4).
  - The date is the day the file was built, written by the build, never typed in.
- **ICs.** Name them by function and part number ("MPY634 multiplier", "op-amp
  LF412"), along with the component values (Lorenz P1, P3).
- **Prose on the silkscreen.** Left-justified, broken at sentence boundaries, and
  checked for grammar (Lorenz P3, P4).

Where there is room, print in this priority:
1. **The date,** YYYY-MM-DD, or at least YYYY-MM. It is the revision mark people can read; "revB" alone is worse,
   and the day needn't be exact, since he won't send two versions to JLCPCB in one month. Stamp the release
   build's date. (Jason, DroneChirp, 2026-12-01) **When the board file is corrected after its order, change the mark in the same commit:** RabbitEars' ordered boards short the
   host's 3.3 V to ground in the cage and the corrected ones do not, and until 2026-12-29 both files said "rev A" and neither board had a word on it. The circuit may keep its letter: sheets "A", board "A.1".

2. **The board's name.**
3. **"Jason Gallicchio".**
4. **The github URL.** Don't repeat the board name right beside the URL, which already contains it.

The licence only if room remains. Put the text in empty places, on top (beside slots, by the FPGA) and especially on
the back; there it may be rotated 90 degrees to run along the long axis if that allows longer lines. Move, shrink or
drop passive reference labels to make room. Vias poking through the text are acceptable if it stays readable. RF connector labels (function, IN/OUT, limits) still come first. (DroneChirp, 2026-12-01)

**That order is what to keep when room is short, not the order on the board** (Jason, CostasLink-FMC Prompt 55,
2026-12-02): "When I said that the date should have the highest priority, I meant that if there was not enough room,
the date should [be] on the board. If there is enough room, it doesn't mean that it should be the top thing or the
biggest thing. If there is enough room, like over the FMC connector, the name of the board should be first and
biggest, then my name, then the date, and finally the github address." So: with room, name (largest), "Jason
Gallicchio", date, URL, top to bottom; short of room, drop from the bottom of the priority list above, the date last.

## Connector labels

- **Connectors.**
  - Names are **big**, right next to the connector they name, never between two
    connectors (ECP5 P2, memory).
  - Every connector that leaves the board is labelled with what it is for and its
    limits: "±1 V MAX", "15 V DC, 1 A MIN" (ECP5 P2, GPSDO P13).
  - The label sits by **that** connector, not the neighbour's (GPSDO P17).
  - A U.FL tap's name stands beside the tap and its designator is not printed: "J107"
    reads as a jumper, and nobody finds the jumper (ECP5 P26).
  - A connector that is one of a pair says which way it goes ("TRIG A" with "OUT" on a
    small line over its level; "ANT" with "TX+RX" under it).  A limit may hold a newline:
    KiCad prints it on two lines, the placer reserves the longest line wide and both tall
    (CostasLink Prompt 35: "TRIG OUT A" did not fit before the next chip).
  - **One relation per row, enforced** (CostasLink Response 15). Jason: "There should be
    a big-font silk screen right next to the connector, so it's obvious what it's for. For
    example, "TRIG A" seems fine, but "TRIG B" is between two SMAs and off to the side ...
    If there are SMAs in a row, their labels should all be in the same relative
    orientation ... This consistency requirement needs to be enforced."
    - A row: connectors of one footprint in a line. The SMAs along one edge are one row
      however far apart; taps and test pads a few millimetres apart are one.
    - Every name in a row stands on the same side of its own connector, at the same gap,
      centred on its signal pin the same way, at the same angle and size. Its limit
      follows the name the same way, or is printed once for the row when all share it.
    - Rev A's first try put "TRIG B" above its jack, between two jacks, while "TRIG A"
      sat right of its own. Its test pads' rails alternated above and below. Its window
      monitors had three names above and one below. All three fail the rule.
    - Big: 1.5 mm for an SMA, 1.0-1.2 mm for a tap or a pad. Long names on a tight pitch
      (rails on 4 mm pads, four U.FL at 5.5 mm) stand turned, one column per connector.
    - Decide each row's side in the placement plan and reserve its strips **before** the
      small parts are placed (CostasLink `gen/placement.py` `LABEL_ROWS`, `HEADER_LABELS`).
      A label laid after placement finds the room already taken, and rev A's first build
      dropped five SMA names silently. A name with no room means moving a part. Never
      move the one label off the row's relation.
    - A reserved strip moves the small parts placed by rule, and the move cascades. One
      strip over a selector's middle pin pushed one capacitor and reshuffled seven of the
      TX synthesizer's parts. The synthesizer's rail then failed to route. Measure every
      moved part against the pin it serves. Pinning a moved part back changes the placer's
      order and shuffles its neighbours instead, so move the strip that caused it. A
      selector's function name can go below the jumper as well as above.
    - The labeller takes the planned side at a smaller size before any other side at a
      bigger one. J502's name at 1.2 mm on an unplanned side took the room planned for
      JP101's labels. Labels placed later (part names, designators) keep 0.8 mm from a
      connector's name, and 2 mm along its line: "VCXO" beside "REF OUT" read as one name.
    - Check it on the written board, independently of the placer, and fail the release on
      it (CostasLink `tools/label_check.py`, run by `make_release.py`). Every name must be
      present, at least 1.0 mm tall (SMA) or 0.9 mm (tap, pad), and its own. Judge
      ownership from the name's near end, where a reader ties it to a part, with no
      other body nearly as near. Each row must hold one relation. A limit left off is a
      named exemption with its reason, printed on every run.
- **Card slots.** A microSD on the back, inboard, says which way the contacts face
  ("contacts toward the board") and where the card goes in ("card slides in here")
  (ECP5 P26).
- **Ports named for the student.** "USB USER", not "USB FPGA": a name that says whose
  port it is keeps the one cable out of the wrong jack (ECP5 P26).
- **A tap's name says what it carries, and sits tight against the jack** (GPSDO rev B:
  `IN` and `SQ` on each channel), on the side away from any jumper. A first try that
  let the name range 8 mm put it on a 3-pin header's edge, where it read as one of the
  jumper's settings.

## RF connector labels

**On a crowded board, label the RF connectors first** (Jason, DroneChirp, 2026-11-26)

- "Cosmetic silk screen issues are fine on this tight board. Most important for the silk screen is labels on the
  SMAs: what they are, whether they are inputs or outputs, and what voltage or power limits they need to respect." (Jason, DroneChirp, 2026-11-26)
- Derive each limit from the parts (DC blocks, bias tees, the first active part's absolute maximum, attenuator
  ratings). Keep the label table with its sources in the harness document. (DroneChirp, 2026-11-26)
  - **The limit is the lowest along the chain, each referred back to the jack, not the first part's.** A receive jack was marked +20 dBm because its amplifier survives 30. The mixer two
    parts on takes 15, with 19.6 dB of gain before it: -4.6 dBm at the jack, and the label now says -10. An outside review found it. (DroneSAR-C, 2026-12-24)
- If an enclosure hides the silk, emboss the same labels on the enclosure beside each opening. (DroneChirp, 2026-11-26)
- **How they were placed on CostasLink-FMC (2026-11-26, `gen/jack_labels.py`).** Eleven SMAs, seven of them in a
  grid with ICs packed between.
  - **Keep each label short:** name, direction, limit ("DET A IN / -2..+5V", "TRIG0 / OUT 5V",
    "RX IN +16dBm MAX / DC FEED 15V"). The terminations and the reasons go in a table in the design notes. 3 by
    16 mm blocks found no room; 3 by 6 mm blocks did.
  - **Search a 0.5 mm grid around each jack, both orientations, and score each spot:**
    - distance from its own jack, 8 per mm;
    - pads, 15 per mm² (JLCPCB clips silk off pads, so this costs a stroke, not a joint);
    - large bodies (over 6 mm²: an IC or a connector hides whole letters), 40 per mm²;
    - small passives, 4 per mm²;
    - any jack, other labels and the board's own texts: never.
  - **A label must be 2.5 mm nearer its own jack than any other**, or a reader cannot tell whose it is. A 1 mm
    margin left "TRIG1" at a corner between two jacks.
  - **Where the parts leave no room beside a jack, the label stands off and a silk arrow points to the jack.**
  - **Reference designators give way:** any a label covers is hidden, and the jacks' own (J1000 …) are hidden
    too, since the label says more. The board's name went to the back.
  - **Silkscreen DRC is often set to ignore** (it was here). The placement's own measures and a render are then
    the check.
- **Writing a limit on the board checks the circuit behind it.** REF IN's "+7 to +13 dBm" was false at the
  worst-case Schmitt thresholds with the input biased at half the rail: it needed +8.1 dBm. A 12k/10k divider fixed
  it, a value change on the routed board. (CostasLink-FMC, 2026-11-26)
  **A printed rating is a result like any other: name the sum it comes from, and check the print when the sum changes.** A board said 20 W, typed
  before its heat was computed; the sum gave 16. (a private radio project, 2026-12-30; computed)
- **A printed limit must hold in every state the board can enter by itself, not only in the one it is used in.** BenchRF's jacks were to say
  "+30 dBm", the through rating of its switches. A fault, a reset, a new setting or a pulled USB cable turns every switch off, and the same signal
  then ends in the chip's own 50 ohm (absolute maximum +22 dBm) or in a 1/16 W 0402 load. The board said +18 dBm, and +30 stands in the manual
  with its conditions. Walk each limit through: idle, reset, fault, unplugged, every command. **Then ask which part sets it, and which is next:**
  the owner did, and a 0.105 W thin-film 0402 at 10 cents gave 2 dB more, up to the switches' own rating, where a stronger load gains nothing.
  Print it from one constant: the lid still said +30 after the board had been corrected twice. (BenchRF, 2026-12-23; an independent review found it after
  the author had corrected the same text once)

## Header pin labels

- **Header pins.** Every pin is labelled next to itself: the top row's labels above it,
  the bottom row's below. Never all on one side, which makes people probe the wrong pin
  (GPSDO P29, Icepi P30, and again ECP5-2ADC-2DAC rev A's J602 RAILS: the rail names
  above the all-ground row, the rails on the far row; several wrong readings on
  2026-11-17, REVB 25). A strong preference, not a law (Jason, 2026-12-22; "Weigh a rule by what it records" in `AGENTS.md`):
  where a very tight board has no room for the names, say where they are printed instead.
  - U.FL taps and test points go where a plug and its cable can't reach fine-pitch pins, with
    "power off to fit" beside them: fitting a pigtail to a powered ECP5-2ADC-2DAC board shorted something near
    its ADC and left both channels compressing at full scale (REVB 27, 2026-11-17).  Bring-up rule: the board
    powered off for any U.FL work (Jason).
  - A header with a ground row: the named signals go on the row beside the names, the
    ground row on the far side.  A check that the release runs should flag any 2xN
    header whose labels all sit on one side of it.
  - Rotate the labels with the header (GPSDO P17).
  - Name the colours and signals of screw-terminal wires at the screw (GPSDO P13).
    - Centre each label under its pin, in the strip just outside the
      terminal's outline.
    - Reserve that strip before placing the terminal's own resistors, and keep
      the designator out of it.
    - A placer that slides a label sideways to clear a part makes it read as
      the neighbouring pin's. Rev A's `red` sat nearer GND than VCC
      (GPSDO r45).
- **Every pin of every connector, even at 1.25 mm pitch** (GPS adapters P2: "It would be
  nice if all pins of each connector could be labeled, again even if the labels are small";
  "the github page ... even if it's very small"):
  - 0.9 mm text in a column beside the pads, one label per pin, centred on its row;
  - the back of the board repeats them with the pin numbers and longer names. It is free
    room when every part is on top: "2 TX: FC TO GPS";
  - the URL goes on the front even at 0.8 mm, and on the back with the QR code.
- **Name UART lines by whose they are.** Pixhawk, CubePilot and ArduPilot label a GPS port
  from the flight controller's side (pin 2 TX); Holybro's GPS tables label the same wires
  from the GPS's side (pin 2 "RX (in)"). Print "FC TX" and "FC RX", say so on the board,
  and map connectors by pin number, never by the words.
- **Print a test header's names next to the pins they name.** This is the J602 of "Header pins", which has the
  layout and the rule. What it adds: J602 is RAILS, 2 x 9; the first meter walk went where the names pointed, and
  every pin read -2.507 V (ground against +2V5); print "GND" by the ground row too. A note on the silkscreen
  elsewhere ("top row = GND") does not undo what the names' position says. (ECP5-2ADC-2DAC board A, 2026-11-16)
- **Plan the pin names beside the plugs before routing.** Six names in 0.8 mm letters need 2.0 to 2.7 mm between the pins and the next part; twice
  parts had to move by 1 to 2 mm for them. (a private radio project, 2026-12-30)
  Look at a picture after every part that is moved for a word: six parts moved by 1.2 mm stood on the USB pair afterwards, and the rules check would have said
  so hours later. (a private radio project, 2026-12-30)

## Jumper and test-point labels

- **Jumpers.** Say what each does, **right beside it**, on every copy: a legend's "1-2 =
  50R" asks the reader to find pin 1, which a fitted shunt hides, and a column of tiles
  turned 180° puts the same choice at the other end (GPSDO rev B: `50R` and `PARK` beside
  each header's own pins, a tick at the common one). A 2-pin jumper's "50Ω IN /
  hiZ OUT" or "x1 IN / x10 OUT" next to its pins, a 3-pin selector's two choices beside
  its two outer pins with a tick through the centre pin between them. Two selectors
  stacked with "PD" and "NOISE" between them label neither (ECP5 P11, P26). Fail the
  build when a jumper's label lands more than a few millimetres from it. A jumper that
  cannot select what its label says is a bug Jason will find.
  - Take each choice's text from the net on that pin, never from the drawing's left and
    right. CostasLink's two sign jumpers printed "Q-" at pin 1, and the netlist puts Q_P
    there (found in Response 15). Two selectors with the same choices also need
    different names ("SIGN B1", "SIGN B2"), or the board cannot say which is which.
- **Test points.** Labelled at the pad with the rail or the expected reading ("3V3",
  "In 10 MHz 0.7-8 Vpp"). If a legend is used, it must be legible and aligned, and the
  letters unambiguous (an "I" read as a "1": GPSDO P29, P13).

## Labels beside what they name

- **A label that finds no room for its arrow, with another connector as near, stops the build.** "IN4 -2..+5V" stood nearer to a 5 V output's jack than to IN4, and the placer had dropped the arrow in silence. A shorter
  label under its own jack was the cure. (CostasLink-FMC `gen/jack_labels.py`, 2026-12-29)
  **And a word that finds no room must not wander.** A script moved a plug's name to the nearest free place, below a test pad, whose name it then
  seemed to be. Give each word a farthest distance, try narrower letters before a new place, and let the build say when nothing fits. (a private radio
  project, 2026-12-30; seen in a render)
- **Test a label's place against the board's outline, not against its bounding box.** CostasLink-FMC rev C is a T: three designators were printed in the air beside its tongue, because the
  placer asked only whether they lay inside the box round the whole board. Deflate the outline polygon by 0.3 mm and ask it for the text's corners and the middles of its sides. A gate then reads
  every visible text of the finished board the same way (`gen/pin_marks.py` on_board, `tools/marks_check.py`). (2026-12-26, found in a review; KiCad's DRC said nothing)
- **In a row of equal jacks, ask of every label which jack is nearest.** Four equal edge jacks and a small test jack stood 10 to 17 mm apart on one edge; the placer had put each name where there was room, and the names
  of two of the three antenna jacks stood nearer to a bare amplifier's test jack (6 mm from it, 15 from their own). The build now stops when a jack's name is nearer to another jack than to its own, or more than 4 mm away. (a private radar receiver board, 2026-12-26, seen on the picture of
  the board after several reviews had passed it)
- **Region labels** sit **inside** the box, under its top edge, never in the line: a
  name cut into a line that two boxes share reads as either box's, and "ADC B IN" ended
  up halfway between ADC A and ADC B (ECP5 P14, P26). A label for a box must not look
  like a label for one part inside it.
- **A legend paragraph sits beside what it explains**, wrapped to the room there: the
  headers' paragraph above the box the headers live in, the USB paragraph under the
  FTDI. "The largest free area" put them in the middle of the board (ECP5 P28).
- **No label in another unit's box, checked on the written board** (GPSDO rev B,
  2026-10-10; Jason: "one of the most confusing things from last time was when labels for
  one unit showed up in another unit's box").
  - A placer check that only covers parts with a home box misses parts that live in a
    tile but belong to another sheet. Rev B's in-tile heaters had no home, and eight of
    their designators sat in the NEXT unit's box.
  - Give such a part its tile as home, and keep a homeless label out of every unit box.
  - Then read every F.SilkS text off the written board with KiCad's own text boxes and
    find each one's owner: a designator's footprint, a free text by the placer's record
    of who placed it. GPSDO's `pcb/check_unit_labels.py` does this in every build; with
    `--stamps DIR` it draws one picture per unit, labels coloured by owner, for the
    look by eye.
- **A designator prints only where its own part is the nearest one**, or it goes to
  F.Fab. A last-resort search for "any clear spot inside the box" had walked 236 of
  GPSDO rev B's names up to 9 mm, beside other parts (R251's name under the heater R2002,
  so the heater read as R251). A name by the wrong part is worse than none, inside a unit
  as much as across units.
- **Label a thing where it is, never somewhere else by its designator** (Jason, op-amp board,
  2026-10-24, to go in this guide in as many words: "if you can label something where it is relevant,
  it's *much* easier for humans to read than labeling it somewhere else with its reference
  designator. I don't want to have to read something on the top and say to myself, 'Okay, now
  which switch is SW3?', nor do I want to see a switch (or group of switches) and say to myself,
  'Okay, now where is the function of this described?'"). A switch's function goes in a box
  round the switch; a connector's limits beside the connector; a stage's name in the stage's
  box. A legend band that says "SW3: ..." is a failure of layout, not a solution to it. Plan the
  room for the words when the part is placed, as for connector names.
- **A 0.25 mm occupancy grid cannot judge a 0.15 mm line.** Two boxes that only touch
  round onto the same cell; test thin silk lines against the exact boxes of the texts
  already placed (ECP5 P26: no centre-pin ticks were drawn at all, and the plot could
  not show it).

## Tile and jack labels

Jason read the five boards' renders and could not tell what most tiles did or which jack was which.  What fixed it (AMOD and RF-MOD, 2026-10-28):

- **A label in the gutter between two boxes belongs to neither.**  The jack names sat centred in the 1.5 mm gutter
  above or below each jack, so "OUT A  REF IN  IF" under one tile read as that tile's when two of the three belonged
  to the tile below.  Put a jack's name ON its own tile's frame line, beside the jack, and break the frame round it
  (a legend in a fieldset): a name inside a frame's line reads as that frame's, and the neighbour's frame across the
  gutter stays unbroken.  Any tile text that sits on the frame breaks it the same way.  Clear the jack's legs: their
  pads reach 3.64 mm from its centre, so the name's box stops 0.22 mm short of that. (AMOD and RF-MOD, 2026-10-28)
- **Say what a tile is in words, not by its chip.**  "QPL9547", "GALI-84+", "AD8318" mean nothing to a reader without
  the datasheet; "LNA QPL9547", "GAIN", "POWER METER" do.  The top frame line, right of the top-left jack's name, is the
  one strip every tile has free: put a short title there, slid left from the right end until it clears pads, bodies,
  drawn wires and the neighbours' names (0.8 mm along, 0.5 mm across the gutter).  Put the ranges and levels (RF
  0.4-2.5 GHz, LO 0 to +6 dBm, IF DC-200 MHz) inside the tile where they fit. (AMOD and RF-MOD, 2026-10-28)
- **Never print a document's section numbers on copper.**  The tiles carried the tutorial sections they serve
  ("4.06 5.02"); the tutorial is renumbered as it grows and the board cannot be.  Name pages by title in the
  handbook, nothing on the board. (AMOD and RF-MOD, 2026-10-28)
- **A jack's name says whose port it is.**  "AUDIO IN" beside "MIC OUT" left Jason asking "whose in?"; "SPEAKER IN"
  names the thing the signal goes to.  On a tile with two channels, name each jack by its channel's device or function,
  never by a generic signal ("AUDIO", "SIGNAL", "RF" alone when the tile has two RF ports). (AMOD and RF-MOD, 2026-10-28)

## Polarity and pin-1 marks

- **Never drop a library's silkscreen by a crude test.** ECP5's writer dropped every footprint
  silk line that came within a square the size of a pad's longer side, which removed nearly
  all outlines and the SOD-123's cathode line (0.2 mm from its pad), so JLCPCB's viewer and
  anyone holding the board had no cathode end to check D501 by (2026-10-08). Clip against
  the pad's real outline plus the fab's silk-to-pad clearance, and count each footprint's
  silk lines in and out of the writer.
  **A fix here does not reach the writers already copied from it.** A private radar receiver board's writer was copied before this rule and
  still had the square: three diodes without a cathode bar, and a 47 uF can whose "+" lost one stroke, seen only in the pictures of
  JLCPCB's preview, on the day of the order. Its release now fails unless every two-pad diode, LED and polarized capacitor has a line
  across the part at pin 1's end, or two strokes that cross. The first version of that check counted any ink that was longer at one end, and
  passed the faulty board: try such a check on the board that had the fault. (2026-12-28)
- **A mark that somebody will solder by gets a gate on the finished board, not in the library.** A writer copied from the last board
  removed all top silkscreen from footprints, for the art's sake. 32 LEDs to be soldered at home had no cathode mark; a reader found
  it. The bar was then added to the footprint, the build passed with DRC clean, and the board still had none: only the render showed it.
  The build now stops at any LED without its bar on the placed board (EGGdy Currents, 2026-12-24).
- **Pin-1 marks.** Add one only where the pad pattern is symmetric under a half turn
  **and** the library prints nothing. A second dot next to the library's triangle is one
  more dot to confuse with JLCPCB's purple one (Lorenz P5, Icepi jlcbuild). Oscillators
  and crystals with only an "L" for a cue need a big dot (GPSDO P35).
- **The dot on a part is not always at pin 1: compare the printed mark with the place of the dot on the maker's drawing, not only the pin numbers.**
  On a limiter (RLM-33+) pin 1 is at the upper left and the index dot at the lower left, beside pin 6. The board's triangle stood at pin 1, which is
  right, and a person who looks for the dot there finds no position that fits and may turn the part by half a turn: input and output exchanged. Say it
  in the assembly notes, and print a dot where the part has its own. (a private radio project, 2026-12-31; read, in review)
- **Where a generator drops a footprint's mark for lack of room, it tries a dot for every part left with none, not only for those it dropped
  one from.** DroneSAR-C's replaced a filled mark that lay over a neighbour's pad and searched 1 mm round pin 1. Nine parts in the densest RF
  corners went out with no mark: a 1 x 1 mm switch, two amplifiers, two baluns, an RF switch, three diodes. Some footprints never had one; a
  diode's cathode bar is a line, not a filled shape, and was not counted as a mark lost. Searched to 1.5 mm, and taking a place only where
  pin 1 is the nearest pad of the part, all nine found room. Found by an outside review of the order's files. (DroneSAR-C `gen/silk.py`, 2026-12-24)

Jason asked for enough pin-1 and diode-direction marks on the silkscreen to avoid rotation trouble at assembly. The
audit that answered it (`CostasLink-FMC/gen/pin_marks.py`, `tools/silk_marks.py`, a release gate) (CostasLink-FMC, 2026-11-27):

- **Ask which parts can go on turned round, from the pads.** A part whose pads look the same after a turn of 90, 180
  or 270 degrees about their middle fits either way, and only a mark tells (QFN, DFN, TSSOP, SOIC, six-pin SOT, a
  four-pad oscillator, a balun, a diode). A part whose pads do not (SOT-23, five-pin SC-70, a connector with two
  different pegs) cannot be put down turned. 80 of 98 multi-pad parts needed a mark. (CostasLink-FMC, 2026-11-27)
- **Measure the mark as the board house prints it**: the footprint's own silkscreen less every mask opening on
  that face, compared with itself turned by each of the pads' symmetries. What is left where the turned drawing
  has nothing is the mark; it must be at pin 1 (nearer pin 1 than pin 1's images) and big enough to print. (CostasLink-FMC, 2026-11-27)
- **Then ask what is printed over it.** Every one of the 80 library marks survived the pads; 67 had a reference
  designator's text across them, because every reference stood where the library puts it on a board with room for
  half of them. "Cosmetic silkscreen is fine" had hidden a functional fault: a mark under text is no mark. (CostasLink-FMC, 2026-11-27)
- **Keep text off drawn mask openings as well as off pads.** The bare strip for a shield's solder line took the top off "DC IN 11-15V 3A" and a quarter of three designators: the label
  tools knew pads only. A check measures each text's ink against every opening on its face, pad or drawn, and fails at 3 % lost (`tools/marks_check.py`). (CostasLink-FMC rev C, 2026-12-26, found in review)
- **References give way, marks do not.** Each reference goes beside its own part where it covers no mask opening,
  no mark, no other part's courtyard and no other text, the turnable parts' first; one with no such place is not
  printed (the placement file and the fabrication layer still carry it). A library mark under 0.1 mm2 (the 0.3 mm
  triangle of a 2 mm package) gets a 0.5 mm dot at pin 1 as well, placed clear of every courtyard and nearer its
  own pin 1 than any other marked part's pad, so it cannot be read as a neighbour's. (CostasLink-FMC, 2026-11-27)

## Trimmer direction marks

- **Clockwise is more resistance; say what that does.**  Jason (2026-10-25): "I generally do
  want clockwise 'screwing in' to increase the resistance.  Sometimes that corresponds to
  decreasing the relevant gain, which might be counter-intuitive."  Bourns' 3362 data sheet
  marks terminal 3 CW (the wiper reaches it turning clockwise); wire every trimmer as a
  rheostat between 1 and 2 with 3 tied to the wiper, and put a short arc over the top of
  each knob and trimmer ending in an arrowhead at 12 o'clock with the effect beside it
  ("↑R ↑P", "↑R ↓I", "↑TARGET").  Newstroke has ↑ ↓ → ↻ ↷ (not ⟳), so the arrows are
  plain silk text.  `check_circuit` asserts the 1-2 wiring; `gen_pcb` refuses an arc that
  comes within 0.5 mm of a drawn wire, since DRC does not mind ink over ink. (PID motor board)
- **The arc needs 5 mm of clear board above the part.**  A 3362P's wiper is on top, so
  its tie to terminal 3 wanted to leave upward through the arc; run it under the body
  instead (pin 2 across to pin 3's column and down: the one wire the part hides), feed the
  ends from the sides, and give the stage the height (the D stage's feedback row went up
  1 mm and its return row down 0.5 mm).  Radius 5 from 238 degrees: a 10 o'clock start
  lands on the wire that feeds terminal 1, and anything lower than 4.1 mm above the centre
  overlaps the trimmer's own silk box (DRC silk clearance 0.15 mm). (PID motor board, 2026-10-24/26)

## Text sizes and clearances

- **Overlap.** Nothing overlaps anything: silk on silk, silk on pads, silk over the
  edge. A label that will not fit goes to F.Fab, not on top of something.
  - The checks must cover labels as well as components (ECP5 P14).
  - Report both lists every build: labels outside their part's box, and parts outside
    their box. A part on one side of the line with its label on the other is "never
    good" (ECP5 P26); grow the box or move the part.
  - Leave out "MountingHole" and its reference (Lorenz P2).
- **Printable sizes.** At least 0.8 mm text height and 0.15 mm line width at JLCPCB.
  KiCad checks text height but **not the width of graphic lines**: stock footprints draw
  0.12 mm (GPSDO r29 #23).
- **Look at the real thing.** Judge silkscreen from KiCad's own rendering
  (`kicad-cli pcb export svg`, rasterised), not from a quick matplotlib plot that draws
  text at a third of its size: the plot said "fine" where the print overlapped (ECP5
  P26).
- **Keep the fab's silk minimum in mind from the first text**: this board's rules say 0.8
  mm; thirty labels written at 0.75 all came back as `text_height` errors. (PID motor board, 2026-10-24/26)
- **The silk needs 0.15 mm from everything, and a tile's frame line is 0.6 mm wide.** Right-justify
  names at the frame's inner edge minus 0.25; keep 0.5 mm above and 0.7 mm below an 0.8 mm text
  line; a tented via under a label is no fault, an exposed pad is. (AMOD-P and AMOD-A, 2026-10-25)
  But small letters over a tented hole can print broken, and rules that look at pads and mask openings pass them. One line in the plot check, the distance
  from each hole to the ink, lists them: move the word where there is room. (a private radio project, 2026-12-30; found in the plots, not seen on a printed board)
- **Place free text by search, not by coordinates.**  A raster of each tile at 0.1 mm (bytearray rows; `find(1, i0,
  i1)` tests a box in C) marked with every pad, courtyard, footprint silk item, drawn wire (with its half-width) and
  placed text, plus 0.22 mm; KiCad's own box for each text (`PCB_TEXT.GetBoundingBox()`); candidates sorted by
  distance from where the tile asks.  A block that does not fit drops its last lines with a warning, so the build
  says what the silk lost.  Tented vias are not obstacles.  KiCad's DRC (`silk_overlap`, `silk_over_copper`) is the
  check.  Of 56 tiles, about 15 had no room for their ranges; their titles and jack names fit. (AMOD and RF-MOD, 2026-10-28)
  On a board of 1,052 parts, 178 texts and 358 designators took 10 s: places tried in rings round the part, a list of the boxes taken, and a report of
  what found no room (three, which were shortened). (a private radio project, 2026-12-30)
- **A change of case changes the silk's clearances.**  Two 0.8 mm lines 1.3 mm apart cleared each other in capitals and
  collided once "Clipper" and "pass" had descenders.  Allow 1.5 mm between line centres in mixed case.  About ten
  characters of 0.9 mm text fit a one-cell tile's top frame beside its jack: name tiles to fit (Attenuator, Balun, Preamp). (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
- **A letter with a descender changes the silk's clearances.**  A second case of "A change of case changes the
  silk's clearances", with the number: lower-case p and q hang 0.15 of the text size below the line and met the line
  under them on three tiles; DRC found each. (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **A tiny board's silkscreen is planned with the parts.** LED columns 1.0 mm apart cannot each carry a 0.8 mm
  label with clearance; at 1.08 mm they can. A footprint's own silkscreen drawn for a bigger board (the plug's
  54.7 mm flange) is dropped when the board shrinks inside it. (GPiBridge rev B, 2026-11-21)
- **No word under a shield's rim, and no via under a coin-cell holder's contact on the other side.** Both places look free in the layout program; a
  render showed them. (a private radio project, 2026-12-30)
  Nor under any part: once it is soldered nobody reads that word, and for KiCad text over a body is no clash. Test every word against the outline, on
  the fabrication layer, of every body larger than 3 mm2. Ten designators stood under their own chips. (KiCad 10.0.7; a private radio project,
  2026-12-30)

## Back side as a manual

- **The user's instructions go on the back** where the back is bare: how to cable the
  alternatives (one antenna or two), which 5 V source is which, the jumpers' defaults
  (CostasLink Prompt 35).  Silk over tented vias and tracks is allowed; never over pads, and small letters keep off holes where
  there is room ("The silk needs 0.15 mm from everything").
- **The back silkscreen is the students' manual.**  Jason (2026-10-25): "Students will *not* read
  the documentation in the README.md, but they might read this silkscreen."  Use the back's
  room: one item per line (each switch position its own line, a second column for the
  options), inputs, outputs, trimmer directions, a start sequence, warnings; a wide column is
  fine if it buys one idea per line.  URLs with https://.  Name class-foreign words in class
  terms ("fader (motorized potentiometer)").  Skip what the front shows. (PID motor board)
- **After a review of the circuit, read the printed manual again, line by line.** A review found that an input with its 50 ohm off is still 560 ohm, and corrected the program and the guide. The back of the
  board went on saying "high impedance by software"; a look at the final render caught it, after the order files were made. (ECP5-white-rabbit, 2026-12-26)
  So too after a simulation has disproved some advice. (a private radio project, 2026-12-30)
- **The back of a board of building blocks is its manual.**  Jason (AMOD-and-RFMOD Prompt 18): "When someone is
  screwing things into the board, it's far easier to read the silkscreen in front of them than it is to look up stuff on
  github and try to make sure they are looking at the correct list for the correct board."  Under each tile, on the
  back: its number and title, then its input limit, its load, its supply and switch, and the one thing that breaks it;
  where there is room, a small plot of the response to expect.  Keep the panel's lines in the board's source (a dict per
  board) so the handbook and the silk cannot disagree about which tile they describe. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **The warnings that prevent damage go on the front as well.**  The back is read while cabling, but the front is what
  faces you when the board is on the bench.  "PULSES ONLY", an LNA's input limit and "start at mV" for a laser driver
  went onto the front, an LNA's noise figure making room. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **Mirrored text: let KiCad measure it.**  `SetMirrored(True)` on B.SilkS; a left-justified mirrored text extends to the
  left of its anchor on the board, so it reads left-aligned from the back.  Take each line's box from a `PCB_TEXT` with
  the same settings, not from a character count: 0.8 mm text runs 0.65 (lower case) to 0.79 (digits) mm a character.
  At 0.8 mm, lines 1.5 mm apart: 1.4 mm collided once a line had parentheses. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **Look at a board in the attitude in which it will hang, not as it was drawn.** The word "UP" stood beside a correct arrow; turned into place, the
  word was upside down on one face and right on the other. A text on the back face takes the same angle as the one on the front to read the same way
  once the board is turned. (KiCad 10.0.7; a private radio project, 2026-12-30; seen in a render turned by 90 degrees)
- **Budget a line's length by the free space, not by the tile.**  On a 20 mm cell with jacks at two opposite corners
  the free space is about 10 mm wide: 13 characters at 0.8 mm.  Longer lines forced a panel into scattered pieces or
  into no room at all; shortening them ("IN < -20 dBm", "+22 dBm BURNS") placed every panel.  A QR code and its caption
  take most of a cell's back: the panel there gets 7 mm. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **Place a panel in reading order and prefer compact to clear.**  A greedy nearest-free-spot placement of a panel's
  parts put lines above their own title.  Place each part below the one before; try one block, then two, three, four
  parts; for each split try clear of tracks and vias, then of tracks only, then over them.  A block over a tented track
  reads; a panel in four scattered pieces does not. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **A plot on the back runs mirrored.**  Draw the x axis reversed in board coordinates so it reads left to right from the
  back; the y range in the line above the box ("0 to -60 dB"), the x ends below it, nothing inside but the curve; drop
  to a smaller size when the two x labels would meet.  Plot what the tile does: a clipper's OUT against IN, not its
  (flat) frequency response. (AMOD and RF-MOD boards' back panels, 2026-10-28)
- **Pin names on the soldered side, where the probe goes, are mirrored columns.** Two names a row on the inner side, in the order of the two pins as
  seen from below, fit where one on each side ran over the edge. (a private radio project, 2026-12-30)
  A two-row plug's box hides the top, so its names go on the bottom, where the pins stand open. For pins 1 mm apart print one line that counts them:
  "1 TX 2 GND 3 RX". (a private radio project, 2026-12-30)
