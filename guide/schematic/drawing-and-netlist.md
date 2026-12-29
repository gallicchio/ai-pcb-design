# The schematic as a drawing and as a netlist

## Flow, sheets and wires

Jason worked with Paul Horowitz. The bar is a schematic drawn so that every question a
reader would ask is answered at the place they would ask it (GPSDO P7, ECP5 P1).

- **Flow.**
  - Signals go left to right and power comes from the top.
  - Series parts are horizontal on the signal line; shunts are vertical, hanging off
    the node.
  - Draw it as the circuit is understood, not as the netlist happens to connect.
- **No disappearing labels.** A label that vanishes and reappears elsewhere is allowed
  only for power and ground. Wire it if you can (Icepi P27: "connect it with a wire
  rather than a label").
- **Sheets.** Jason almost never prints: a big sheet that keeps a long signal path and
  its parallel copies together beats several small ones, and a net label that goes off
  to some other page ("possibly more than one -- who can tell?") is what he dislikes
  most (ECP5 P26). Keep every drawing inside the page's border and out of the title
  block's corner; the generator's margin check fails on either.
- **Repeated blocks** are identical pages or identical tiles, differing only in names, so
  paging through the PDF shows the pattern. A missing 13th copy leaves a blank in the
  same place (GPSDO P4).
- **Net names.** Sensible, especially on long runs and anything leaving a page. Avoid
  names that read like other buses (`FPGA_SCLK_OUT` looked like I²C's SCL, Icepi P16).
- **No four-way junctions.** Fix the ERC warnings that matter, refresh cached symbols,
  and save in KiCad 10's own format (`kicad-cli sch upgrade`) so opening the file asks
  nothing (Icepi P16). The command converts only the file it is given: 12 of 13 sheets stayed in the old
  format until it was run on each (DroneSAR-D, 2026-12-25).
- **Redrawing a generated schematic with wires, the circuit unchanged** (DroneChirp-TXR, Prompt 59, 2026-12-01:
  "connected with wires, rather than plunked down and connected only implicitly with net names ... more like an
  expanded version of a block diagram").  The pod's 824 parts on six sheets went from 280 nets joined by name to 4
  (gnss 114 to 0, control 59 to 1, signal 57 to 3, root 25 to 0, bands 22 to 0, heat 3 to 0) with an identical
  netlist.  Its `docs/SCHEMATIC_STYLE.md` is the generator's side of this section.  What made it work:
  - **Make the invariant a tool before moving anything.**  A canonical netlist compare (`tools/netlist_same.py`:
    components with every field, nets by name as sets of ref.pin, library pins), run after every function redrawn.
    Three things move a netlist without moving a part: references numbered in drawing order (reserve them in the old
    order first), pin 1 and pin 2 of a two-pin part turned round, and net names.  KiCad names a net by its strongest
    label (a local label beats a hierarchical one, the root's beats a sheet's), so a net keeps exactly one local
    label on the sheet that named it and gains none anywhere else.
  - **Count what is being removed.**  The generator prints, per sheet, the nets joined by name: every label name that
    sits on two or more separate pieces of wire.  "Fewer labels" is not the measure; one name on one wire is fine.
  - **A sheet joined by wires fails in ways one joined by names cannot**, and the old checks saw none of them: a wire
    through a symbol's body (two clock lines ran through a capacitor for weeks), a wire through a name or a value, a
    diagonal wire between two points meant to share a row.  Check wire against body and wire against text.
  - **A bus is a rail**: I2C, SPI or an interlock is one wire per line, entered once at the page edge, each chip
    tapping it in its own column.  An interlock rail that turns down the side into every tile reads as what it is.
  - **A crossing a symbol could remove is the symbol's fault.**  A switch that meets its rows in two orders gets two
    body styles of ONE library symbol (KiCad's alternate style, `(convert 2)`), not a second symbol, which would
    change the part's library name in the netlist.  A pin tied to its neighbour (an LNA's PON to its VCC) stands
    beside it on the symbol.  Lines that leave a block and return enter in reverse order, so their loops nest.
  - **Pin names inside a symbol are text too**: five of the pod's chips had a bottom pin's name printed over a side
    pin's.  An empty row above and below the side pins moves the edge without moving them.
  - **The top sheet is a block diagram**: sheets in signal-flow order, every net between them one straight wire
    between facing pins, in captioned bundles; a net no bundle lists is still drawn, in a last one.
  - **A note that says what a line does in reset is a claim about parts.**  "PWM off: 4.7 k holds the set point at
    0 V" was on the heater sheet and in a document; the set lines had no pull-down, and two of them sat on pins the
    ROM bootloader drives.  Check every such note against the netlist: the pull it relies on must be a reference.
  - **Several sheets at once**: one agent a sheet, each in a private copy of the generator with no `.git`, the shared
    helpers frozen, the same baseline netlist; merge by copying each sheet's module back, then run every gate once.
  - **Never run a generator in a tree someone else is working in** to test a shared tool: it rewrote the sister
    board's root sheet in the older file format.  Test in a copy.
  - **When every pin of a sheet reads "not connected" and its parts vanish from the netlist, the sheet did not load.**
    kicad-cli says only "Failed to load schematic".  Here it was `(justify center bottom)`: KiCad has no "center".
- **A schematic drawn from a model can still be drawn by hand** (CostasLink-FMC rev B, 2026-12-01, Jason: "It's
  impossible to use the schematic to follow the TX and RX paths"). The first drawing gave each chip a cell of labelled
  stubs: correct, checked, unreadable. The redraw keeps the model as the source and draws each sheet as a short
  program: place a chip by naming the pin that lands at a point, hang a part from a node, lay a series part on a
  line, wire them; every helper takes the model's reference and reads its value and nets, never types them. Then
  three checks, all of which found real faults in the first hour: the drawing against the model at once, net by net
  with coordinates (a part whose pin lands on a wire that passes, two nets joined at a stub, a net with no name);
  KiCad's netlist of the saved sheets against the model pin by pin; and the PDF's words against one another.
- **Finish a chip after wiring it, not before.** A helper that gives every unwired pin its stub and label must run
  last on each chip: run first, it labels the pin the next line is about to wire, and the two run on top of each
  other (a DAC chain's SDO, a modulator's RF output). (CostasLink-FMC rev B, 2026-12-01)
- **A root sheet as a block diagram follows the signal, and only signals are wires on it.** Three weeks earlier the same board's root had
  the connector's sheet as a hub, the other ten in a column, and all 132 shared nets as wires, their order searched for the fewest crossings:
  correct, and it told a reader nothing, since half its lines were chip selects, the serial bus and status. Now the receiver
  stands top left, the FPGA's side at the right, the transmitter bottom left, and the fast path runs through all three in one colour as captioned
  bundles; housekeeping nets end in flags that name the sheet they lead to, sorted by that sheet; the boxes show the chain inside them.
  - Turn each shared net's global labels into hierarchical ones after every sheet is drawn, and name each net once on the root with a global label
    on a short leader: a net joined only by sheet pins is named "/NAME" by KiCad, and the board's nets are "NAME". Compare the new netlist with
    the old one, names and all.
  - A bottom-edge sheet pin's name wants the left pin's justification, or KiCad draws it outside the box. (CostasLink-FMC, 2026-12-09 and 2026-12-29)

- **Draw a switch matrix's root sheet as its signal flow, from the plan that places the switches.** Boxes for the sheets, inside them the switches and
  jacks as coloured shapes, and one colour an instrument from its jack to every port; the generator reads the throws from the same table as the board,
  so the figure cannot drift. It serves as page 1 of the PDF and as the README's picture. Two equal circuits a page on A3 read better than four on
  a half-empty A2, and the 50 ohm nets are drawn 0.5 mm wide. (BenchRF, 2026-12-23, the owner: "beautiful, easy to read, and ... appropriately
  sized PDF pages")
- **KiCad paints a sheet's filled shapes in an order of its own, and all lines after them.** A small filled dot on a white disc vanished on some jacks
  and not on others: draw the dot as a circle with a stroke as wide as itself. A line that runs under a filled box shows through it: end it at the
  edge. Plot a sheet at 400 dpi and scale it down, or thin and wide wires come out alike. (BenchRF, 2026-12-23, KiCad 10.0.7)

## Symbols and IC drawing

- **Symbols the right way up.** No upside-down GND flags or `+3V3` arrows pointing down
  with upside-down text. No PWR_FLAG left floating in a corner (GPSDO P8, Icepi P15,
  P29).
- **Hierarchical and global arrows** are justified so they do not overlap boxes. They
  point the way the signal goes (bidirectional only when it is), and their names say
  where they go ("…_FPGA") (Icepi P14, P15, GPSDO P10).
- **A sheet pin's name reads inside its sheet box**, as KiCad draws its own (a left pin's
  text runs right).  kisch had them outside, so a net label on the wire beside the pin
  printed the name twice ("double labels", CostasLink Prompt 35).
- **A coaxial jack's pin faces the line.**  Conn_Coaxial has its pin on the left and its
  shield below: an input drawn at rot 0 puts its body under the first series part ("C101
  right on top of the SMA connector"), an output at rot 180 puts the ground on top.  Draw
  an input mirrored (pin on the right, the jack first on the line), an output at rot 0, a
  monitor jack upright with the ground below (CostasLink Prompt 35).
- **Do not split ICs into many sub-symbols.**
  - The power pins stay on the IC; never a separate rectangle that looks like another
    chip (Icepi P15, P16).
  - Big multi-function parts are the exception. The ADC/DAC is drawn as one trapezoid
    per channel plus a common box, with a dashed box around all of them, and so are
    multi-unit symbols such as the PHY and the FTDI (ECP5 P2). A big FPGA is drawn in units, each on the sheet of
    what it serves, its supplies on a sheet of their own, the pins looked up by signal and never typed: twelve units
    left 29 signals of 338 nets passing between sheets by name (DroneSAR-D, 2026-12-25).
  - When a chip is split (dual op amps), its units get a dashed box, and the power unit
    sits under the gap between the two amplifier units with room round it: nothing
    else inside the box, no wire through it (ECP5 P26: a tap's ground sat on an
    OPA1612's power unit, a wire ran through another).
  - A converter is drawn like a MUX: the long side of the trapezoid is the digital
    bus, the short side the analog signal, and the clock comes in from below and turns
    up into the bottom edge like a flip-flop's clock. Control lines (WRT, CLK) come
    from the left, lower than the trapezoid, and turn up into it (ECP5 P26).
  - Each amplifier keeps its "entourage of passives" (feedback, gain, compensation)
    drawn around it, and placed around it on the board.
- **Decoupling.** One capacitor per supply pin, drawn **at that pin**, never bunched off
  to the side. The PCB then places each one at its pin (Icepi P28, P29).
- **Generated symbols: every pin on the 1.27 mm grid** (CostasLink, 2026-10-09). KiCad connects
  wires and pins only where they coincide on the 50-mil grid. A box symbol that centres an even
  number of 3.81 mm-pitch pins puts them at odd multiples of 1.905 mm; the generator's grid-snapped
  wires then miss them by 0.6 mm, and ERC reports 35 "unconnected wire endpoint" stubs of 0.03 mm
  and every ground pin "not connected". Round each pin's position to a multiple of 1.27 when the
  symbol is drawn (the pitch stays; the row shifts by 0.635).
- **A box symbol's rows are not centred on its anchor.** Place a chip by the pin that must sit on a
  line (`part_at_pin(key, ref, pin, x, y)`: compute the pin's offset from the symbol and place the
  anchor accordingly), or every RF line into it bends by a row.
- **Vertical chokes on adjacent output pins need 15 mm of row pitch**: an RF chip's differential
  outputs at 2.54 mm pitch cannot each carry an inductor standing up to a rail flag (the second
  pin's choke and flag text land on the first pin's line, whatever the lines' detours). Give the
  symbol empty rows instead.
- **A root sheet's wiring columns must stay clear of the sheet boxes, and the sheets' pin rows must not
  share a y with another sheet's pin rows that the same wires cross** (CostasLink, 2026-10-09).  Adding
  five signals pushed the pwr-to-sheet columns past a sheet's left edge and put two pwr rows on the
  transmitter's rows: three silent shorts that only the net walk and ERC caught.  Compute the columns'
  extent and the row coincidences in the generator and assert them; route the far sheet through a
  corridor below the others.
- **Adding the pins a symbol lacked must not widen it**: a box symbol widened to take nine ground pins
  on its bottom row moved every block drawn to its right by 25 mm and a monitor jack off the page.  Put
  extra ground pins down a side and join them with one bar to one ground (sch_blocks.side_gnd).
- **The generic schematic block** (a label on every pin, parts in rows) wants: adjacent same-net
  pins joined under one label, the passive rows spaced by the longest net name, the rows started
  under the tallest chip symbol, the notes shrunk when the drawing needs the room.  Its layout
  check (text boxes against each other) catches all of this before KiCad does. (AMOD-P and AMOD-A, 2026-10-25)
- **A single-cell tile's schematic block is small.**  A part-heavy tile (a 16-pin bridge driver, a buffer, two diodes,
  two terminals) left no room for four lines of notes; the overlap check failed until the notes were one line.  Put
  the long explanation in the docstring and the handbook. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **A schematic joined by names needs one cell per part.** Drawing a sheet by pin name (sch_util.pin_to: a stub, then a
  label, a rail flag or a ground) avoids depending on another agent's symbol layouts. But stubs at fixed offsets met
  each other's ends: SAW OUT and the next inductor's pin shared a point, and two parallel stubs merged a label with
  ground. Put each part centred in its own grid cell, about 38 x 33 mm (sch_gnss.Grid). Stand a two-pin part with a
  rail end upright, the rail on top and ground below, and never step a flag sideways onto a neighbour's stub. (DroneChirp-TXR rev B, 2026-11-23)
- **When the schematic is a drawn view of a model, compare the two after every drawing change.** Three drawing
  faults in one evening (neighbouring supply stubs touching, two cells overlapping, cells drawn over a row of loose
  parts) each joined nets in the drawing. Each was reported as "net X is joined in the drawing to pins ..." and
  none could reach the circuit, because the circuit is not the drawing. (CostasLink-FMC, 2026-11-25)
- **Take a pin's direction from the side of the symbol it was put on, not from its position.** Stubs drawn sideways
  from pins on the top of a box crossed their neighbours and joined two rails. (CostasLink-FMC, 2026-11-25)
- **Render every sheet and look at it at a readable zoom before showing it to anyone** (CostasLink-FMC, 2026-11-26).
  A netlist that reads back the same as the model says nothing about how the sheet reads. Three faults were found
  only by looking:
  - the root sheet's 14 sheet boxes in one row, nine of them off the page (lay them out in a grid);
  - a top and a bottom pin in the same column of a short box, their names meeting as "GNDVCC" (make the box tall
    enough for both names);
  - a supply symbol on a side pin rising onto the next pin's label (extend its stub past the labels).
- **A box symbol's corner is where its texts collide.** The names of top and bottom pins read into the body
  vertically and the side pins' names horizontally; at a corner they cross ('OVLO' through 'DVDT'). Leave the side
  rows clear of the vertical names' reach (empty space above the first row or below the last), computed from the
  names' widths, not guessed. (CostasLink-FMC rev B, 2026-12-01)

- **A label whose foot stands where two wires cross joins the two nets.** A net's name moved 1.27 mm along its wire, off a pin's number, landed on the
  crossing with the coil's wire: KiCad then had the converter's switching node and its gate drive as one net, and ERC gave only a warning
  ("multiple_net_names"). Compare the exported netlist with the model after every move of a text too, and treat that warning as an error
  (BenchPower, 2026-12-23).

## Notes, labels and text overlap

- **Notes at the node.**
  - Put voltage ranges, frequencies, rise times and impedances **right at the node**
    they describe, in small boxes with small arrows to the probe point (GPSDO P6, P7).
  - Notes are short columns broken at logical places (after a sentence, before a
    formula), 50-70 characters wide like a newspaper column, never one long line across
    the top of a sheet that needs zooming and dragging to read (GPSDO P7, P8, ECP5 P26).
    Size the box to the text: a box narrower than its longest line re-wraps the line
    ends and strands a word ("to") on a line of its own.
  - Prefer "just in time" notes beside the block they describe over one essay at the
    top: the gain and noise list under the pair of amplifiers it describes, "THS4521
    fully-differential driver at gain 1" right above its block, block titles centred
    on their block (ECP5 P26).
  - A comment that says which of two chips a series resistor belongs beside goes next
    to the resistor, sideways if need be: "I can read small amounts of sideways text".
- **Why boxes.** Explain why a part was chosen ("74LVC1GU04: U = unbuffered; LVC =
  5.5 V tolerant at 3.3 V"), and when to fit each jumper ("50 Ω: fit for all but the
  ZED-F9T"). The best ones answer the question a visitor asks, and name what was not done and its price: "WHY NO DAC", "WHY PAIRS, AND ALL OF
  THEM ALWAYS ON", "WHY NO FILTER IN THE LINE: it would hold the edge back by 0.6 to 1.8 ns". Three to six lines.
- **Frame each section, and give each colour of box one meaning.** Jason, of a generated schematic that was correct and hard to read: "annotated with
  helpful boxes about what each section does and why this is the correct way to do". What thirteen sheets then got (CostasLink-FMC, 2026-12-29):
  - a title that says what the page does, one line under it, and the colours' key;
  - a dashed frame a section, headed by a name and its chain in words ("GAIN: first amplifier -> attenuator -> second amplifier");
  - yellow: what the part is and how its pins are set; blue: why this way; green: the level at one node, with an arrow to it; red: a limit a person can break;
  - a page of the size its longest chain needs (KiCad's paper "User"), not the next A size up with an empty half.
  Writing the reasons is a review: thirteen sheets turned up a jack whose range on the silkscreen was the last revision's, a changeover that restarts the board, and
  a count of parts that was wrong in the notes. **Checks that pay:** no wire through a heading, no part or label on a frame's edge, every arrow ends on a wire or a part. A
  frame's edge through a coil's name passes every overlap check that knows only texts and symbols. Two more found 13 and 22 places on sheets that had passed all of these:
  no wire through a part's name, value or body (a ground pin's stub crossed by the enable line; a line drawn across a resistor), and no net label, frame included, on a part.
- **A box states a fact that no netlist check tests: have a reader who did not write it hold each one against its source.** DroneSAR, 2026-12-29: 24 sheets
  drawn anew, KiCad's netlist the same as the model's, no error, no overlap. Two readers, given only the sheets, the data sheets and the scripts, then checked some 245
  boxes: 40 sentences were wrong or loose, and four older notes had been wrong for days. The kinds, most frequent first:
  - a limit of the wrong sort: the 1 dB point given as the most a mixer bears, a pulse rating as a rating, a typical value as a most;
  - "every", "all", "never": eight rails of which seven are measured; a clock the FPGA "never" gives, except on the bench;
  - a sign or a factor in a rule of thumb: a fast crystal makes distances too long, not short; 3 mm of distance or of path;
  - a value copied from an older page of the project that had never been mended: mend the page as well, or it comes back.
  **What keeps them true afterwards:** levels and tones in a box are computed by the design's own scripts when the sheet is drawn; the lines "IN" and "OUT" under a title
  are read off the sheet's labels, with the other sheet's name; what one bench test proves is cited with its log, not from memory.
  CostasLink-FMC, the same day: 373 boxes, two readers, some 60 corrected, among them a plan told as a fact ("the FPGA sets"), a supposed size ("a resonance in the
  band"), a stale step (46 uV for 95). One led to the bring-up program: a threshold with 35 mV to spare on a good board.
  RabbitEars, the same day: some 270 texts, two readers, some 45 corrected. Three kinds were new, and each looked sourced:
  - silence read as a value: "wakes at 600 mV [ds]", where the sheet only takes 600 mV as its tables' condition and names no reset state. The chip cannot be written to, so
    its output may be half of what the host was promised. Mark such a thing "not in the sheet" and make it a line of the bring-up;
  - the front page's figure at another working point: "95 dB at 1 kHz" is for 20 mA; the curve at our 100 mA says about 80, and 70 at 10 kHz, where the steps are;
  - a number that the drawing takes from the design's own script is only as good as the script: 20 dB of gain, "read from its curve", was 22 at our frequency.
  Ask the readers also for what is missing. Half a rule reads as a whole one: "quiet at this edge" where the host's agreement asks for both edges.
  BenchRF, the same day: about 265 boxes, two readers, 44 points. New kinds: an arrow meant as "looks this way" is read as "points at": draw it towards the thing named;
  a diagram's colours must be the product's own (two instruments stood in each other's LED colours); "every port" that holds for one kind of port only.
  EGGdy Currents, the same day: about 257 sentences, two readers, 35 points. New kinds: a safety bound taken from a milder case ("within 14 C, whatever the firmware does" was
  computed with the fuse already warm; cold it is 16): let the simulation print the bound itself, under that name; and one mode told as what the board always does.
  BenchPower, the same day: 237 boxes, two readers, some 55 points. New kinds: a mechanism told only up to its first step ("the fuse opens within a microsecond and stays open": 30 us later
  it conducts again at its limit, until something else switches it off), and a right limit under a wrong reason ("only three at 60 W" for heat, where the input's 240 W is the reason).
  Hertz to Heart and GPiBridge, the same day: some 250 boxes, three readers, some 75 points. New kinds: what is true of the last revision, or of the sister board the text was copied
  from ("one layer, no via"); a connector said to answer whose receive pin no program reads; a chip's erratum given as the reason for a resistor it has nothing to do with.
  A private radar receiver board, the same day: 265 boxes, one reader, 28 corrected. New kinds: figures from the design script where the firmware programs others (a synthesizer's loop
  drawn for 20 MHz and 6.9 mA, run at 50 MHz and 2.5 mA): hold a chip's settings against the code that writes them; a line said to rest high whose pull-up hangs on a supply that is off
  just then; a feature told as present that the interface could carry and no program does yet.
  Prove that the redraw changed nothing else: `guide/verification/gates.md`, "Prove that a redrawn schematic".
- **Limits at every connector:** maximum DC, Vpp before clipping, Vpp before damage,
  and output ranges (Icepi P15, GPSDO P21).
- **Labels in a row stand alike** (CostasLink Response 15; Jason, of the board's SMAs:
  "their labels should all be in the same relative orientation: for example, all above and
  closest to the thing they refer to or all Southwest and closest to the thing they label.
  This consistency requirement needs to be enforced"). It holds on the sheet as on the board.
  - Parts drawn in a row or a column (jacks, taps, test pads, jumpers, the four copies of a
    channel) carry their names, limits and notes in one relation to each part: the same
    side, the same offset, nearest their own part, never between two of them.
  - Draw every copy with one function, so the relation is the same by construction, and
    have the overlap check report a label nearer another member of the row than its own.
- **Nothing overlaps anything.** No text, reference or value overlaps a symbol, wire,
  box or other text, and everything stays inside the page border.
  - Test wires against other nets' labels as well, the arrow's point included (0.2 mm, and 0.9 mm at the point): the eye found a
    wire touching one, the text checker had passed it (DroneSAR-D, 2026-12-25).
  - Check it in code and by looking at the exported PDF (Lorenz P1, GPSDO P5, P6).
  - The usual offenders: references on vertical R/C, GND flags on decoupling caps,
    notes next to GND symbols.
  - A text's real extent is not its anchor, and the anchor is where the file puts it, not where the generator was
    asked to. `tools/kisch.py` snapped every field to the 1.27 mm grid on writing (an earlier version of this rule blamed
    KiCad, which draws fields off the grid if the file says so: 10.0.7). A reference at -0.6 mm and a value at +0.6 mm so
    landed on one point and touched on every vertical part, while the overlap check read the unsnapped numbers and passed. Write
    text unsnapped, and ask for a gap of 0.2 mm rather than allow an overlap of 0.2 mm (Hertz to Heart, 2026-12-24).
    KiCad draws a reference's glyphs from 0.76 x size before the anchor to 0.23 x
    size after it, a value's from 0.38 x size after the anchor to 1.37 x size after,
    whatever the symbol's rotation (measured on a calibration sheet, ECP5 P26). Model
    that in the generator's overlap check, and test wires against text boxes and text
    against symbol bodies, not only text against text.
  - Then check the exported PDF itself: `pdftotext -bbox` gives every word's box; two
    words whose boxes overlap, or one past the page's frame, fail the build
    (`gen/check_sch_text.py`). The PDF is what Jason reads.
  - **A checker that passes is only as good as its model of KiCad** (GPSDO, 2026-10-10).
    GPSDO's check had passed for weeks with four faults: every text anchored on its
    baseline (KiCad centres one unless told top or bottom); power symbols skipped as
    bodies; a label's direction read from its angle while kigen writes left-pointing
    labels as angle 0 with `justify right`; and one width, 0.82 × height per character,
    when capitals and digits run 0.87-0.99. Fixed, it found fourteen kinds of real
    overlap, among them a pull-up resistor drawn across another pin's wire. Calibrate the
    model against a render whenever the eye sees what the check does not. In the PDF
    scan, a word box includes the font's whole ascent and descent: demand overlap of
    half a line before calling two lines of a note overlapping.
  - Hide every field but reference and value: a footprint suffix ("K1A2") printed in the
    middle of a BAV99 is a question Jason will ask (ECP5 P26).
- **Every IC's box opens with what the part is**: "PE43711, RF digital step attenuator: 0
  to -31.75 dB in 0.25 dB steps", "THS4541, fully differential amplifier", "MAX2871, PLL
  frequency synthesizer (23.5 MHz to 6.0 GHz)", then the detail of its use.  A student
  reads the function before the part number (Jason, CostasLink Prompt 35).  And a sheet
  carries no record of the designer's mistakes ("the OPA2187 first drawn here needed
  4.5 V..."): that is the chat log's job.
- **Comments must not go stale.** A note that names "U112", or a part that is no longer
  there, is a bug. Say "the LM27761 here", and regenerate notes from data (Icepi P27,
  GPSDO r28 #9).
- **Never name a node after a part that exists** (op-amp board). The diff pair's output was labelled
  "C2" on the sheet and on its probe loop, while the board also has a 10 µF bypass called C2. Name nodes
  by part and pin, "Q2 C", "Q3 E", "Q1 B", on the schematic labels, the loop values and the handbook
  alike, and keep the one spelling everywhere, because the netlist names are what the board's wire table
  and the circuit checker match on.
- **Make the schematic checker say which line drew the wire.** Record `file:line` of the caller for
  every wire segment (`inspect.stack()`), and print it beside each touch/overlap message; with a
  `sch_where.py SHEET X Y` that lists the parts and wires near a point, a collision takes one look
  instead of a page of arithmetic (CostasLink: 108 problems to 0 in an hour).
- **Every wire states what is on it** (CostasLink, 2026-10-09, Jason's Prompt 3: "looking at the schematic,
  one can instantly see what the levels, DC offset, frequency, and bandwidth are at every wire or pair of
  wires").  A distinct colour of note (blue, sch_util.sig) beside every signal wire: frequency | level in
  dBm and mV | bandwidth | DC offset or common mode, for the stated operating point (the bench link); the
  strings come from one module (gen/levels.py) fed by the budget's JSON, which the block diagrams also read,
  so sheets, diagrams and plan never disagree.  Yellow stays for explanation.  Place the boxes last and run
  the overlap checker filtered to them: a box across a supply cap's ground or a monitor jack is the usual
  miss.  A crash in the schematic generator must exit with a code the build does not accept as "overlaps".
- **Place, then check, then look** (CostasLink, 2026-10-09, Jason: "The text boxes in your schematics are
  overlapping with each other and with components in many cases... Look visually if nothing else").  A
  checker that reports overlaps is half the job; the generator must also PLACE: notes are deferred until
  the sheet is drawn, then each is put at the nearest clear spot against the checker's own geometry
  (texts, symbol bodies incl. their fields, wires, the page) within a small radius of where it was asked
  for (sch_util.flush_notes), and the report names what could not be cleared.  Part labels have fixed
  offsets, so their collisions are geometry: capacitor rows need 10.16 mm, not 7.62, and 15.24 with a pull-up among them; two parts on one
  node line need their texts on opposite sides; a pull-up next to a supply bar's flag is a resistor up to
  the bar, not a second flag; KiCad's diode symbols lie down (rotate them up, cathode where the rail is).
  Then render every sheet and zoomed crops of each flagged spot and look, because the numbers miss a
  label 0.4 mm into a ground symbol and a switch drawn with its signal through its own body.
- **A shunt hanging down from the upper of two stacked rows runs through the lower row** (CostasLink,
  2026-10-09, Response 8: a 300 dpi crop showed the IN- line through the body of the IN+ summing node's
  shunt resistor; the touch checker tests pins, not bodies, and the earlier look at the sheet was too
  coarse to see it).  Stand such a part on a loop ABOVE its row (up 5.08, the resistor lying along the
  top, its ground hanging from the far end), and crop the PDF at 300 dpi round every two-row block
  before calling a sheet clean: a 4000-pixel render of an A2 sheet is 7 pixels per millimetre.
- **A net that leaves its tile needs a board-wide name.**  "DO" inside one tile is that tile's local net; the same name
  in the tile that reads it is a different net, and ERC is happy with both.  Name cross-tile nets globally from the
  start (`/ENC_DO`). (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Check the checker's text geometry.** kisch's overlap estimate ran every rotated label upward. KiCad runs a
  right-justified 90-degree label downward, so the checker flagged correct labels and missed wrong ones. It is fixed
  in tools/kisch.py. (DroneChirp-TXR rev B, 2026-11-23)
- **pdftotext's word box is about 2.6 times the font's size** for KiCad's stroke font. Two lines of one note overlap
  as boxes by 40 % of a box, a reference stacked on its value by 56 %: an overlap test on boxes must ask how close
  the boxes' centres are (glyphs meet under about one font size, 0.35 of a box), not whether the boxes touch. (CostasLink-FMC rev B, 2026-12-01)
  **Ask it about boxes too:** a word that stands in no note and comes nearer than 0.3 mm to one. No pair of words overlaps there, so the check above passes, and the eye sees a chip's name run into a note.
  The page's sheet file, named at the bottom right, has every note's place and size. (CostasLink-FMC `tools/sch_text_check.py`, 2026-12-29: two in 23,736 words)
  **Ask the generator about everything that is not a pair of words:** a wire or a pointer's arrow through any text (net names too, not only references and values), and a ground symbol that touches a body.
  The PDF's words had passed; these found 12 crossings and 33 such grounds on ten pages. (BenchPower `laid_out()` in `gen/sch.py`, each with a planted fault: `gen/draw.py --planted`, 2026-12-29)
- **A mirrored symbol has its left pins on the right.** A helper that finishes the free pins by the library's side then draws their grounds back over the pin names, and the netlist is still right. (BenchPower, 2026-12-29)
- **Keep the symbols' IDs in a file (reference to UUID) before redrawing a sheet.** The board's footprints name them, so with new IDs an unchanged board fails its parity check. With the file, ten pages could be laid out anew after
  the board was ordered: same nets, same parts, same board file. (BenchPower `gen/symbol_ids.json`, 2026-12-29)
- **Record a label's text where KiCad draws it, in every direction** (same day). The schematic generator's note
  placer keeps notes off every recorded text. A global or hierarchical label pointing down was recorded above its
  point, by the rule written for labels pointing left and right. So a chip's note was placed across the flag, and
  the PDF's word-overlap check, which keys on how far two words' boxes overlap, passed it once and failed it on a
  later run. Check all four directions against the exported PDF. (CostasLink-FMC, 2026-12-10)
- **Do not round a label's place to the grid.** Reference and value were asked for 0.3 mm above and below a part's middle; the writer rounded both to 1.27 mm, so
  they fell on each other on every resistor, and the overlap check, which used the places asked for, saw nothing. Texts need no grid: write them as asked, and let the check read the
  numbers that go into the file. (CostasLink-FMC, 2026-12-29)
- **The overlap check catches wide symbols.** A ferrite bead's or GDT's body is wider than a resistor's, so the
  default "text to the right" lands on it: give those fields explicit positions. (meteor-passive-radar, 2026-12-15)

## Checks every schematic gets

- **The checks every schematic gets** (Rosenberg). Run them from the netlist in the build
  (`guide/verification/gates.md`, gates 13-14), and read their lists:
  - **One-pin nets** fail, except a deliberate test pad: a label typed once is an
    unconnected pin.
  - **One name per rail.** "VCC" on one sheet and "+5V" on another, or "GND", "DGND" and
    "AGND", are three nets that look like one. Print every power net with its pin count
    and the sheets it appears on.
  - **One ground net, poured as one plane,** even when a datasheet draws AGND and DGND
    apart: a split makes return currents detour round it. The exception is real
    galvanic isolation (the Lorenz board's isolated DC/DC).
  - **Copied blocks** bring their net names with them; a repeated name silently merges
    two nets.
  - **Inductive loads** (relays, solenoids, motors, PCB coils, electromagnets) each have
    a path for their current when the switch opens: a freewheel diode, a bridge's body
    diodes, or a clamp rated for the peak current (`guide/power/`).
  - **A comparator or logic input on a connector** gets a series resistor sized to the
    input clamp's current limit at the worst signal a student can plug in (TLV3501:
    10 mA; 1 kΩ for a 10 V generator). An AC-coupling capacitor is a short at the
    signal's frequency, not a limiter (ECP5 CLK IN, build 31).
  - **Polarized parts** the right way round, and every capacitor rated above the
    worst-case voltage across it, with margin.
  - **Coupled windings:** transformer and coupled-inductor dots, and common-mode chokes
    wired common-mode.
  - **A single coil can have a direction too.** The RP2350's core regulator misbehaves with its coil the wrong way
    round (hardware design guide, "inductor"): the dot goes to the 1.1 V end. A two-pin part with a dot is a polarized
    part: make its direction a check on the netlist. All three on one board were turned, after the pad numbers had been
    copied and the drawing had not. When the turn is put right, look at the copper again: the pour that led to the old
    pad now ends on the other one. (BenchPower, layout review, 2026-12-23)
  - **No floating inputs:** unused logic inputs, op-amp sections (wired as grounded
    followers) and ADC channels go to a defined level.
  - **Values.** "10" typed for "10k" is a classic. Assert each design equation against
    the values the netlist really carries (gain, cut-off, divider ratio, LED current,
    time constant), as the Lorenz board's 147 assertions re-derive its equations.
  - **Each equation's inputs: the guaranteed figure, at the operating point, through what
    the next stage really sees** (CostasLink's design review, Prompt 18; four reviewers found
    one each):
    - the datasheet row for the operating frequency (the ADL5611's 6 GHz P1dB, 16.0 dBm, sat
      in a 5.8 GHz budget whose row says 12.8);
    - the minimum or maximum, not the typical (the THS4541's input range is VS+ − 1.3 V
      guaranteed, VS+ − 1.2 V typical; the HMC536's isolation and P0.1dB were printed on the
      silkscreen at their typicals);
    - a supply's drop at every series part's maximum resistance from the lowest supply the
      board is promised (a PTC's R1max, a FET's RDS(on) max, the bead), and a pin's bias
      current through the divider that biases it (the ADL5375's 2 × 41 µA lifted a 0.5 V
      divider to 0.61 V);
    - a detector's gain as its load sees it: a switch that passes one leg of a pair against
      mid-supply passes half the differential swing (CostasLink's Kd was 2× too high, the loop
      ran at 2.05 kHz and ζ 0.48).
  - **Ratings:** every part within its voltage, current and power at the worst-case
    input and temperature (`guide/parts/`).
  - **Options where unsure:** an empty footprint for the alternative, and a configuration that
    software can set rather than a jumper (`guide/bringup/`, "Remote first"; `guide/planning/`, "Think five steps ahead").
  - **The drawing:** few wire crossings, sheets in order from input to output, and a
    block diagram first when there are many sheets. Rosenberg allows labels for buses
    and MCU I/O; Jason's rule above (wires, not labels) stands.
- **ERC passes a sheet from which parts are missing.** A driver's sheet was drawn with none of its 36 LEDs, since the loop looked them up under the wrong key; each output
  had its label and stub, and KiCad 10.0.7 reported nothing new. The picture showed it, and a check that walks the design's own table
  (output, name, colour, fitted or not) through the netlist now does. Plant the fault "a part left out" in that check. (HappyBFieldDay, 2026-12-26, `tools/net_check.py`)
- **Check that every footprint named exists, at the time the sheet is drawn.** One eFuse's package has no footprint
  in KiCad: better to know on the first day. (CostasLink-FMC, 2026-11-25)

## Pin checks and netlist walks

- **Pins.** Check every pin of every generated symbol against the datasheet's pin
  **figure**. ECP5 found, all with checks passing:
  - an FDA's output pair swapped, making positive feedback;
  - a mini-HDMI with type-A numbering;
  - a SOT-23-6 EEPROM numbered like a SOIC;
  - a bit-reversed DAC port;
  - a TCXO's ground drawn as an enable;
  - a photodiode whose LCSC footprint has pad 1 = anode where KiCad's symbol has pin 1 =
    cathode;
  - three header pin-name lists printed in reverse;
  - a three-die LED (HL-AF-5060S22OC) whose generated symbol called pins 4-6 the anodes:
    the datasheet's circuit and JLCPCB's drawing ("+" at pins 1-3) both say 1-3, and the
    pumpkins would never have lit (OWLternating Current). Check every diode's anode
    against the datasheet **and** JLCPCB's drawing of the LCSC part.
- **Trace every path** with a netlist walk (`trace_paths.py`): signal paths end to end,
  power from the input to every pin, every configuration and strap pin, every clock.
- **A filter drawn by hand is checked by its nets, not its picture** (CostasLink, Prompt 31).  Both
  ADS1115 "10 k / 100 nF" input filters had the capacitor hanging from the SOURCE end of the line, so
  100 nF sat on the fast arms' outputs; the blue box said 160 Hz and five reviewers read the box.  For
  every RC at a chip's pin, assert in the netlist that the capacitor is on the pin's net and the
  resistor between the pin and the source (`tools/net_check.py` can walk it); a fresh-eyes review with
  the netlist as ground truth found it in an hour.
- **Read every page of a BGA's ball map.** An eMMC symbol stopped at ten VSS balls; the eleventh was on the next page. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Mini-Circuits' AT224-1A case numbers its pins 1, 2, 3, 4, 6.** KiCad's centre-tapped transformer symbol
  numbers 1-5. Renumber the symbol's pins in the generated library (primary dot 6, primary 4, secondary dot 1,
  centre tap 2, secondary 3) so the netlist meets the pads. (meteor-passive-radar, 2026-12-15)

- **Tie a strap to the supply its limit is written against.** An ADC's output-enable was strapped to the digital 1.8 V while its
  absolute maximum is the analog 1.8 V plus 0.3 V, and the two rails have no fixed order at power-up. The voltages are equal,
  so ERC and every level check pass. For each strap read the pin's own line in the absolute-maximum table, and put the net's
  name in the netlist check. The same table catches a clock driven into a chip whose supply is still off. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **A mode pin can demand wiring as well as a level: check the two together.** The AD9238's SHARED_REF was tied high, which its data
  sheet allows only with REFT_A joined to REFT_B and REFB_A to REFB_B outside the chip. They had separate capacitors and no
  connection. Each channel's gain then moved with the other channel's level, by up to 88 codes of 4096 (measured). The gate had
  passed it because its own table said "SHARED_REF (high)": written from the schematic, not the data sheet. For each mode pin read
  the paragraph that describes the mode, not only the pin table, and make the check compare the level with the nets the mode
  needs (`check_pairs.py`, "ADC reference mode"). The cause rests on the data sheet and the measured pattern; no repaired board
  has proved it yet. (ECP5-2ADC-2DAC, rev A and the first rev B release, 2026-12-25)

## Resting levels of control lines

- **Every host line needs a level of its own when the host is not there.** Writing the driver's per-board pin profiles
  (what each line does with the FPGA's pin high-impedance) was a second review of the nine boards (ECP5-2ADC-2DAC bring-up plan, 2026-11-15):
  - two chip selects with no pull-ups, so two parts could drive one MISO;
  - clock and logic inputs of CMOS parts with no pull-downs, on boards that run from USB with no host at all;
  - a laser's blanking line whose resting state was "on";
  - a load switch whose own pull-down lets go after its first "on".
  - **The rule:** for each line, write down what the tile does with the line floating, low and high, and give it the
    resistor that makes floating the safe one. A board that must work with no host is in that state all the time.
- **Put a pull-up on the driver's side of a series resistor, or work out the zero the receiver sees.** On the receiver's side the two resistors divide.
  An FT2232H's settings memory (93LC56B) had 2.2 k from its data output to EEDATA and the 10 k pull-up on EEDATA: a zero of 0.2 V arrived as 0.77 V,
  0.88 V with a 40 k pull-up in the chip, where the chip accepts 0.8 V. FTDI's pin table puts the 10 k on the memory's output. (DroneSAR found it,
  2026-12-25, in a circuit copied from ECP5-2ADC-2DAC, whose reviews had all passed it; two more boards had it)
- **A pull-up on a wire that a chip's pad can pull down is divided against the pad's strongest pull-down: in reset, and for as long as its program leaves the pin alone.**
  An RP2350 pad has its pull-down on while the chip is in reset, blank or in its boot ROM: 36 to 113 k at 3.3 V. A 10 k pull-up on the wire
  that resets five I2C expanders left that wire at 0.78 of the supply at the worst, where the expanders read high from 0.7: 0.27 V of margin on
  a wire across the board, in exactly the states where no firmware can help. 3.4 k gives 0.91. Then look at what the faster RC changes: the
  wire's rise went from 1 ms to 0.34 ms, and two planted faults in the firmware's wait for it were no longer noticed, because the simulated
  board stepped in 0.5 ms and the real chips now answer before the firmware can ask one. The model got finer steps and the test a slower wire.
  (BenchPower, second review, 2026-12-24; from the data sheets, not measured)
  - The same day, on a wire the review had passed: two debug probes' SWDIO had 100 k to 3.3 V and the probe's own pad behind 100 ohm. It stood
    at 0.9 to 1.75 V at a buffer that is low under 0.8 V and high above 1.37, and not only in reset: Raspberry Pi's debugprobe leaves the pad as
    the reset left it until a debugger first connects. 10 k now. No test had seen it, because the emulated board gave pads only to the chip whose
    program it ran. **Give every chip on the emulated board its pads' reset state,** also those that are only looked at from outside.
    (BenchPower, 2026-12-24; emulated, not measured)
- **A USB bridge's spare JTAG-side pins are modem outputs until a program changes the mode: wire a reset only to one that is an input in both.** With a blank or no EEPROM both
  channels of an FT2232H start as serial ports. There ADBUS4 is DTR# and ADBUS2 RTS#, both outputs, and a PC that opens the port pulls DTR# low. One board had
  ADBUS4 through 1 k on its FPGA's PROGRAMN, pulled up by 4.7 k: about 0.6 V while anything holds that port open, so the FPGA would sit unconfigured. ADBUS7 (RI#) is an
  input as a serial port and GPIOL3 under JTAG. (ECP5-white-rabbit's drawing, 2026-12-26, before its order; from the data sheet's pin table, not tried)
