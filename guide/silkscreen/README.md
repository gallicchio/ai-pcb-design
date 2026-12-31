# Silkscreen

Read before placing any text on the board, and again before release.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [One relation per row, enforced](silkscreen.md#connector-labels)
- [Header pins: Every pin is labelled next to itself: the top row's labels above it, the bottom row's below](silkscreen.md#header-pin-labels)
- [Jumpers: Say what each does, right beside it, on every copy: a legend's "1-2 = 50R" asks the reader to find pin 1, which a fitted shunt hid](silkscreen.md#jumper-and-test-point-labels)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Look at the output: [build-system/siblings-and-documents.md](../build-system/siblings-and-documents.md#generated-documents)
- Copper follows the drawn wire: [teaching/teaching-boards.md](../teaching/teaching-boards.md#silkscreen-as-the-schematic)
- Put the orientation on the silkscreen: [mechanical/mechanical.md](../mechanical/mechanical.md#dual-row-and-right-angle-headers)
- Text strokes are clamped to a quarter of the character width: [kicad/kicad.md](../kicad/kicad.md#text-fonts-and-barcodes)
- QR codes are a board item in KiCad 10: [kicad/kicad.md](../kicad/kicad.md#text-fonts-and-barcodes)
- Draw what is inside a module: [teaching/teaching-boards.md](../teaching/teaching-boards.md#silkscreen-as-the-schematic)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [silkscreen.md](silkscreen.md) | Silkscreen and board text | 70 | 39 KB (~10k tokens) | 2026-12-31 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Silkscreen and board text](silkscreen.md)

**[Identity and part names](silkscreen.md#identity-and-part-names)** (7 rules, newest 2026-12-29)

- Identity: the board name; "by Jason Gallicchio and Claude"; the URL; the date; and "rev A", the least prominent of these (Lorenz P1, P5, GPSDO P10)
- ICs: Name them by function and part number ("MPY634 multiplier", "op-amp LF412"), along with the component values (Lorenz P1, P3)
- Prose on the silkscreen
- The date, YYYY-MM-DD, or at least YYYY-MM
- The board's name: 3. "Jason Gallicchio"
- "Jason Gallicchio": 4. The github URL
- The github URL: Don't repeat the board name right beside the URL, which already contains it

**[Connector labels](silkscreen.md#connector-labels)** (4 rules)

- Connectors: Names are big, right next to the connector they name, never between two connectors (ECP5 P2, memory)
- Card slots: A microSD on the back, inboard, says which way the contacts face ("contacts toward the board") and where the card goes in ("card s
- Ports named for the student
- A tap's name says what it carries, and sits tight against the jack

**[RF connector labels](silkscreen.md#rf-connector-labels)** (6 rules, newest 2026-12-30)

- "Cosmetic silk screen issues are fine on this tight board
- Derive each limit from the parts (DC blocks, bias tees, the first active part's absolute maximum, attenuator ratings)
- If an enclosure hides the silk, emboss the same labels on the enclosure beside each opening
- How they were placed on CostasLink-FMC (2026-11-26, `gen/jack_labels.py`)
- Writing a limit on the board checks the circuit behind it
- A printed limit must hold in every state the board can enter by itself, not only in the one it is used in

**[Header pin labels](silkscreen.md#header-pin-labels)** (5 rules, newest 2026-12-30)

- Header pins: Every pin is labelled next to itself: the top row's labels above it, the bottom row's below
- Every pin of every connector, even at 1.25 mm pitch
- Name UART lines by whose they are
- Print a test header's names next to the pins they name
- Plan the pin names beside the plugs before routing

**[Jumper and test-point labels](silkscreen.md#jumper-and-test-point-labels)** (2 rules)

- Jumpers: Say what each does, right beside it, on every copy: a legend's "1-2 = 50R" asks the reader to find pin 1, which a fitted shunt hid
- Test points: Labelled at the pad with the rail or the expected reading ("3V3", "In 10 MHz 0.7-8 Vpp")

**[Labels beside what they name](silkscreen.md#labels-beside-what-they-name)** (9 rules, newest 2026-12-30)

- A label that finds no room for its arrow, with another connector as near, stops the build
- Test a label's place against the board's outline, not against its bounding box
- In a row of equal jacks, ask of every label which jack is nearest
- Region labels sit inside the box, under its top edge, never in the line: a name cut into a line that two boxes share reads as either box's, and
- A legend paragraph sits beside what it explains
- No label in another unit's box, checked on the written board
- A designator prints only where its own part is the nearest one
- Label a thing where it is, never somewhere else by its designator
- A 0.25 mm occupancy grid cannot judge a 0.15 mm line

**[Tile and jack labels](silkscreen.md#tile-and-jack-labels)** (4 rules, newest 2026-10-28)

- A label in the gutter between two boxes belongs to neither
- Say what a tile is in words, not by its chip
- Never print a document's section numbers on copper
- A jack's name says whose port it is

**[Polarity and pin-1 marks](silkscreen.md#polarity-and-pin-1-marks)** (10 rules, newest 2026-12-31)

- Never drop a library's silkscreen by a crude test
- A mark that somebody will solder by gets a gate on the finished board, not in the library
- Pin-1 marks: Add one only where the pad pattern is symmetric under a half turn and the library prints nothing
- The dot on a part is not always at pin 1: compare the printed mark with the place of the dot on the maker's drawing, not only the pin numbers
- Where a generator drops a footprint's mark for lack of room, it tries a dot for every part left with none, not only for those it dropped one from
- Ask which parts can go on turned round, from the pads
- Measure the mark as the board house prints it
- Then ask what is printed over it
- Keep text off drawn mask openings as well as off pads
- References give way, marks do not

**[Trimmer direction marks](silkscreen.md#trimmer-direction-marks)** (2 rules, newest 2026-10-25)

- Clockwise is more resistance; say what that does
- The arc needs 5 mm of clear board above the part

**[Text sizes and clearances](silkscreen.md#text-sizes-and-clearances)** (10 rules, newest 2026-12-30)

- Overlap: Nothing overlaps anything: silk on silk, silk on pads, silk over the edge
- Printable sizes: At least 0.8 mm text height and 0.15 mm line width at JLCPCB
- Look at the real thing
- Keep the fab's silk minimum in mind from the first text
- The silk needs 0.15 mm from everything, and a tile's frame line is 0.6 mm wide
- Place free text by search, not by coordinates
- A change of case changes the silk's clearances
- A letter with a descender changes the silk's clearances
- A tiny board's silkscreen is planned with the parts
- No word under a shield's rim, and no via under a coin-cell holder's contact on the other side

**[Back side as a manual](silkscreen.md#back-side-as-a-manual)** (11 rules, newest 2026-12-30)

- The user's instructions go on the back
- The back silkscreen is the students' manual
- After a review of the circuit, read the printed manual again, line by line
- The back of a board of building blocks is its manual
- The warnings that prevent damage go on the front as well
- Mirrored text: let KiCad measure it
- Look at a board in the attitude in which it will hang, not as it was drawn
- Budget a line's length by the free space, not by the tile
- Place a panel in reading order and prefer compact to clear
- A plot on the back runs mirrored
- Pin names on the soldered side, where the probe goes, are mirrored columns
<!-- index:end -->
