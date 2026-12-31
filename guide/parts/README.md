# Parts

Read when choosing any part or checking stock, and again on the day of the order.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Every code is checked against its description](sourcing-and-choosing.md#codes-ratings-packages-and-footprints)
- [The part must fit the copper, and that is asked of every part](sourcing-and-choosing.md#codes-ratings-packages-and-footprints)
- ["In stock" is not "free to order"](sourcing-and-choosing.md#jlcpcb-stock-and-search)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Every footprint against the part that will stand on it, and none passed over: [verification/gates.md](../verification/gates.md#checks-no-board-ships-without)
- A definition is for one orderable part number: [build-system/generators-and-build.md](../build-system/generators-and-build.md#part-definitions-from-data-sheets)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [distributors-and-evaluation-kits.md](distributors-and-evaluation-kits.md) | Parts: distributors, evaluation hardware and sellers' terms | 14 | 8 KB (~2k tokens) | 2026-12-30 |
| [sourcing-and-choosing.md](sourcing-and-choosing.md) | Parts: sourcing from JLCPCB/LCSC and choosing real components | 68 | 48 KB (~12k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Parts: distributors, evaluation hardware and sellers' terms](distributors-and-evaluation-kits.md)

**[Sellers' terms on use](distributors-and-evaluation-kits.md#sellers-terms-on-use)** (1 rule, newest 2026-12-30)

- Read the parts store's and the board assembler's terms on end use at the start of a project, not on the day of the order

**[Finding price and stock](distributors-and-evaluation-kits.md#finding-price-and-stock)** (9 rules, newest 2026-12-30)

- Look for prices and stock where automated requests are answered
- Search by the full order code before writing "not sold" or "no price found"
- For a dear or unobtainable RF part, search the specification, not the part number
- A data sheet on a distributor's server can be older than the maker's
- Settle where parts may be bought before choosing them
- Check stock before choosing values, plain resistors too, and let the build stop on a part that is not in the stock list
- When a logic part is sold out in every package, ask whether its special feature is needed
- Take a capacitor's can size from the maker's table for that value and voltage
- For a scarce part, look for what stands on the same land before the layout is closed, and write down what the board still does without it

**[Evaluation boards, modules and bench accessories](distributors-and-evaluation-kits.md#evaluation-boards-modules-and-bench-accessories)** (4 rules, newest 2026-12-30)

- A maker's test board has its own name: find it on the part's page
- Before planning chip filters on test boards, look for the same filter in a connector case
- Do not take a module's title for its frequency range: find the row "frequency" in its own table
- Read connector genders in the drawing, not in the title line, and check the connector family at all

### [Parts: sourcing from JLCPCB/LCSC and choosing real components](sourcing-and-choosing.md)

**[Shelf stock and consignment](sourcing-and-choosing.md#shelf-stock-and-consignment)** (7 rules, newest 2026-12-30)

- JLCPCB does not mix sources for one part number
- Not on JLCPCB's shelf: ask for its Global Sourcing price before you consign
- Before buying a chip to send in, look up its export number and ask JLCPCB whether it takes it
- One-step order: Every machine-placed part must be in JLCPCB's stock, deep enough to survive a week, and active at Digi-Key and Mouser too (GPSDO P2)
- Query stock and price
- Re-query stock on the day of the order
- A line can run out AFTER the order is placed

**[JLCPCB stock and search](sourcing-and-choosing.md#jlcpcb-stock-and-search)** (19 rules, newest 2026-12-30)

- The build re-reads every LCSC code against JLCPCB's own description
- A small leadless chip that the assembler does not have need not stop the order: leave it off, solder it by hand, and keep its paste
- Read the moisture level (MSL) of every chip, not of the LEDs alone
- Search a substitute resistor by its ohms, never by the digits in the old part's number
- JLCPCB's columns can contradict the maker's sheet: read the sheet before substituting, a crystal's above all
- Basic parts where good enough
- JLCPCB's 0402 basics (10 k C25744, 1 k C11702, 470 C25117, 1.5 k C25867, 100 n C1525, 1 n C1523) and the 0603 10 ohm (C22859) and 1 uF (C15849) are the
- Choose the small package first, and look for it under every name
- Thin stock the user has accepted is a per-part exception, not a loosened rule
- Search JLCPCB by category before giving up on a part family
- A JLCPCB search row whose code has eleven characters and begins C99 is a catalogue placeholder, not an offer
- "In stock" is not "free to order"
- Do not cancel a placed order that holds the last of a chip
- Check the stock of every specialised chip before committing a new revision to it, and again on the day of the order
- Two filters of one series can have different land patterns
- A parts list copied from the last board is a list of candidates: query every code again before the new plan names it
- Run the parts survey before the plan names parts
- JLCPCB stocks hinged-lid microSD sockets
- A JLCPCB listing's minimum order

**[Codes, ratings, packages and footprints](sourcing-and-choosing.md#codes-ratings-packages-and-footprints)** (18 rules, newest 2026-12-30)

- Every code is checked against its description
- The part must fit the copper, and that is asked of every part
- In a land drawing, ask of every number whether it goes to a pad's centre or to its edge
- A land drawing's X and Y belong to its drawing, not to your footprint: turn the pad sizes with the centres
- A footprint copied from another board is an unchecked footprint, however often it was copied
- A check that prints a miss and passes is no check
- Ratings: Read voltage, current and power off the code's own description: - a 50 mA chip inductor was drawn where a 600 mA power inductor wa
- The part is its attributes, not its value field
- Packages: 0805 or 0603 for hand rework and probing, unless the datasheet or the density says otherwise (GPSDO P6, Icepi P16)
- A fetched footprint can carry the board edge
- Look at a gate package's pinout against the routing before choosing it
- A DIP switch is for milliamps
- A termination is a load a signal generator can burn
- Check a fresh part search for absolute-max traps
- A current figure times the supply can already be the absolute maximum
- An LED with one large and one small pad: prove which pad is the cathode, on a loose part with a meter, before the footprint is trusted
- Check that an LED is not taped face down
- "C0G" and "NP0" are one dielectric

**[Data sheets](sourcing-and-choosing.md#data-sheets)** (4 rules, newest 2026-12-30)

- Datasheets go in `datasheets/`, gitignored for copyright
- Documents the user drops in are sorted the same day
- A regulator that starts only on an I2C command cannot power the thing that sends it
- Read which package and grade a noise table is for

**[Connectors and parts worth knowing](sourcing-and-choosing.md#connectors-and-parts-worth-knowing)** (6 rules, newest 2026-12-24)

- Connectors JLCPCB stocks only in part
- Parts to know for a teaching board
- An LCSC category or title is not a drawing: read the drawing and the frequency rating before choosing an RF connector
- LCSC's PDF for an Analog Devices part may be a stub: take the maker's own
- A slide switch's travel can be read from the data sheet's section
- To drive a 3.3 or 5 V output from a 3.3 V FPGA, use a two-supply translator, not a plain gate on 5 V

**[Capacitor types and their limits](sourcing-and-choosing.md#capacitor-types-and-their-limits)** (8 rules, newest 2026-10-24)

- An integrator's capacitor is a filter part: film or C0G, never X5R
- Class 1 ceramics (C0G/NP0)
- Class 2/3 ceramics (X7R, X5R, Y5V...)
- Self-resonance: every capacitor is a series RLC and an inductor above its self-resonant frequency
- Aluminium electrolytics: the most capacitance per dollar; polarized (reversed, they vent "dirty brown muck and smoke"); leaky; ±20 %; and they wear out
- Polymer (aluminium or tantalum polymer): "dry" electrolytics with low ESR, little loss of value under bias, and long life (check the datasheet)
- Tantalum (MnO2) is mostly replaced by polymer
- Film: stable, accurate, low loss, high voltage; polypropylene has the lowest loss

**[Resistors, inductors and semiconductors](sourcing-and-choosing.md#resistors-inductors-and-semiconductors)** (6 rules, newest 2026-12-30)

- Resistors: check dissipation at the worst case and the voltage rating (typically 50-75 V for 0603, 150 V for 0805)
- Inductors: for a DC-DC converter, the type its datasheet asks for, with a saturation current above the peak current (not the average), shield
- A coil has to hold the converter's own current limit, not only the load's peak
- Compare every limit a program may set with the worst of the part that backs it up
- Linear regulators: dissipation is (Vin max - Vout) x I max, at the highest ambient inside the enclosure
- Semiconductors: compute dissipation and junction temperature at the highest ambient
<!-- index:end -->
