# Parts: sourcing from JLCPCB/LCSC and choosing real components

## Shelf stock and consignment

- **JLCPCB does not mix sources for one part number.** Consigned and globally sourced stock go together, and pre-ordered and shelf stock go
  together, but not one with the other: 45 clips on the shelf cannot fill up a consigned line of 48. Different parts may come from
  different sources in one order. In-stock parts bought into the own library are ours as soon as they are paid, and are not taken back.
  Its parts data has the spares it wants for each code (`lossNumber`: 0 for most ICs and filters, 4 to 15 for small passives); the
  consignment terms only say "an additional quantity". (JLCPCB's help pages and parts data, read 2026-12-24; DroneChirp-TXR)
- **Not on JLCPCB's shelf: ask for its Global Sourcing price before you consign.** JLCPCB then buys the part from a distributor that you pick from its list.
  - Global Sourcing: 1-3 business days of review, then 9-20 business days (another of its pages says 9-15 days); no freight; no cancelling or return once paid; leftovers stay there. $20 a kind for inspection of
    connectors, switches and fuses, 3-30 % duty on some kinds (filters, relays, cables). The mark-up shows only in the account.
  - Consigning: 2 % handling, at least $10 a parcel; duty and 13 % tax as a deposit until the parts are used; your freight and your risk on the way; parts are not tested; taking leftovers back costs 30 %, at least $30.
  - **A part of its own library that is out of stock can also be pre-ordered; compare the two prices.** The cart files it under "Pre-order" by itself: the catalogue price is paid first, the real one is confirmed within 48 hours and binds then, and what
    cannot be bought is refunded. Global Sourcing has its own search and shows a firm price; take its "Cut Tape" row, since the reel's row has a minimum of thousands. For four parts it was 13 and 20 % cheaper and 15 and 44 % dearer, and two were not offered at all.
    Distributors' own prices from a web search say little: JLCPCB's quote for the same reel or tape was about 1.3 to 2 times as high. Pre-ordered pieces mix with shelf stock of the same number, not with globally sourced or sent-in ones.
    The smallest pre-order is `preMinPurchaseNum` in the parts API, so a script can say it before the cart does: 80 for the HHM1907B1 balun (10 cents each), 1 for the ADL5380, both as the cart had them. (DroneSAR, 2026-12-30)
    (JLCPCB's help pages of 2026-09-09 and one order of 28 parts, 2026-12-30; ECP5-white-rabbit)
  - So consign what is made to order, what you already own, or a parcel of many dear parts. Digi-Key does ship straight to JLCPCB: a student of Jason's did it, "a pain, but worked" (Jason,
    2026-12-26). A forum post that says it does not (EEVblog, 2026-06-30) is wrong at least for that order.
    (JLCPCB's help pages of September and December 2026, read 2026-12-26; BenchPower)
- **Before buying a chip to send in, look up its export number and ask JLCPCB whether it takes it.** Its terms for sent-in parts, item 4, say that "materials
  from ECCN catalogue ... will not be processed and will be returned to customers or discarded by default". LCSC's page gives a part's ECCN; the
  ECP5-5G 85F has 3A991D and is in JLCPCB's library all the same, so only an answer from them settles it. (Terms and LCSC's page read 2026-12-24;
  ECP5-white-rabbit, found by a fresh reader of the order files.) Asked that evening, the representative said the chip can be sent in, but
  that an application comes first and the component team reviews it. So: apply, naming the ECCN, and buy only after the approval.
- **One-step order.**
  - Every machine-placed part must be in JLCPCB's stock, deep enough to survive a week,
    and active at Digi-Key and Mouser too (GPSDO P2).
    - **Look for a maker's notice for every chip before the schematic is drawn:** search the exact order number with "discontinuance", "PDN" or "last time buy". JLCPCB's
      listing says nothing of it, and a stock of 8 is a hint. RabbitEars chose TI's ONET8501PRGTR a year after its notice (PDN 20251107003.3A) and learned it on the evening
      of the order, from a search about consigning. (RabbitEars, 2026-12-24)
  - Consign only when Jason agrees and it saves real cost or complexity.
  - **Count a consignment's whole cost, spares included, before choosing it over JLCPCB's shelf**
    (CostasLink, Prompt 31, 2026-10-14).  Jason: "factor in the spare 'attrition on consigned parts',
    which I will probably not use. If I order more than 2 prototype boards, I'd be more willing to
    consign than just for the initial 2 quick prototypes."  A consigned line costs the pieces for the
    boards PLUS two spares a line (JLCPCB's attrition and one for the bench) that are never used, tax,
    the distributor's shipping, the parcel to Shenzhen ($35-60) and a week; for a two-board order a
    shelf part up to about $100 dearer than the distributor's price is still the cheaper buy
    (`mfg/cost_estimate.py consignment_cost`), and the number shrinks as the board count grows.
    - So: JLCPCB's shelf first when it covers the order; keep the distributor numbers as a
      **fallback** the release applies only when the live stock is short on the day
      (`gen/parts.py` `consign=` on a part that also has an LCSC code; `mfg/make_release.py`
      parts_report).
    - **A single part that forces a consignment is worth replacing** even by a slightly dearer or
      slightly different part on the shelf, when the datasheets say it is the same thing.  The
      ADL5380's sheet uses a Johanson 5400 balun (0 at JLCPCB); the TDK HHM1907B1 (7,884) is the same
      ratio and band with better numbers, and swapping it took the only consigned line off the order.
      Search JLCPCB's library by category ("balun", then every maker's prefix), not only by the
      datasheet's part number: the earlier searches had tried three numbers and missed it.
  - **A consigned part's distributor number and price come from the distributor's own page,
    read on the day the release is written** (CostasLink, Prompt 30). Keep them once, with the
    date, in the parts table, and let the estimate and the release read them there.
    - The balun's Digi-Key number had been copied from an old listing and was no Digi-Key
      part.
    - Digi-Key had renumbered ADI's parts with a `505-` prefix.
    - The ADL5375 was $17.26, not the $14.12 an aggregator had shown.
  - **Read the datasheet of the number you buy, not of its legacy number.** Johanson's
    5400BL15B0050001E is rated 4900-5875 MHz; the legacy 5400BL15B050E's sheet said 5900.
    The board's band changed with it.
  - Prefer Basic parts: each distinct Extended part costs a setup fee (about $3).
- **Query stock and price** through JLCPCB's parts API (`jlc_api.py`, which caches each
  answer with its timestamp). Never trust memory: "in stock" is a statement about a
  moment, and their search web page does not render for an agent (GPSDO r40).
- **Re-query stock on the day of the order** (`build_release.py N --refresh`): a cache
  from yesterday is not "in stock".
  - **Do not leave that to a flag: the release asks by itself for every answer older than an hour, prints when it asked, and fails when a part is
    short.** An end-launch SMA had 337 free at 16:57 and 1 left at 22:57 the same evening. The next afternoon's release, built without `--refresh`
    from a cache that was good for 24 hours, still said "THIN STOCK: none", with no time beside it. Another board's agent noticed. 62 codes
    take 15 s, four at a time (`fresh()` in BenchRF's `tools/jlc_api.py`). (BenchRF, 2026-12-24)
  - Ask again for every code, not only the thin ones: an INA226 stood at 804 free in the cache and at 39 when asked. (DroneSAR-D, 2026-12-25)
    Two days after a release that found 210 free, 3 were left, and none of the same chip on the other reel. (BenchPower, 2026-12-26)
  - **When a TI chip runs out, look for its other order codes before another chip:** the small reel (`T`) and the large one (`R`) have separate codes and stocks, and the
    automotive grade (`-Q1`) is often the same chip on the same pads. INA226AIDGST and AIDGSR had 3 and 0 free, INA226AQDGSRQ1 2,375 at seven times the price. Compare the two
    data sheets' text line by line, and ask for JLCPCB's drawing of the new code too: it can be turned another way. (BenchPower, 2026-12-26)
* **A line can run out AFTER the order is placed.** GPiBridge's L1 (Abracon AOTA 3.3 µH,
  C42411119): 347 on JLCPCB's shelf when the release was costed (2026-10-08), the order placed
  2026-10-06 with "stock >= the order" passing, and on 2026-10-18 an email: "Due to insufficient
  stock of C42411119, we have enabled the 'Replace Parts' function for your order"; 3 left for 4
  boards.  The fix is in Order History (Replace Parts: pick one, or leave it unpopulated); nothing
  is re-uploaded.  Before answering, `tools/jlc_api.py` with a free-text search ("3.3uH 2016")
  lists the shelf with stock, Isat, DCR and package in a minute, and the datasheet or the
  vendor's design guide says what the part has to be (here: 3.3 µH, 2016 land, Isat > 1 A; the
  AOTA's only special property was a polarity dot).  Keep the design's part and record the
  substitution where the part is named (gen/parts, the design notes' risk list, the bring-up's
  check of what the part affects, the README's status), so the next order expects it.

## JLCPCB stock and search

- **The build re-reads every LCSC code against JLCPCB's own description** (op-amp board,
  `check_outputs.check_codes`): MPN prefix, value ("1kΩ", "100pF") and package ("0805", "SOT-23") must all
  appear in the API's description, from the gitignored cache; offline, it notes the date the codes were
  last checked rather than failing.
- **A small leadless chip that the assembler does not have need not stop the order: leave it off, solder it by hand, and keep its paste.** (Any other place left empty gets none.) Paste
  printed and melted by the assembler gives every 0.3 x 0.2 mm lead the right
  amount, more even than any from a syringe; afterwards it takes only flux, warmth from below and hot air. Four things go with it: a named list of
  such places in the script, so that the check still stops for every other one; a word in the Assembly remark ("no part on U1, but do print paste"); a simulation or a reading of the firmware with
  the place empty, so that the board comes up without the chip; and a sheet that says what to measure on the empty lands first (a depletion-mode amplifier's gate voltage before its drain). Not tried
  on a board yet. (a private radar receiver board, 2026-12-28)
- **Read the moisture level (MSL) of every chip, not of the LEDs alone.** One order's baking note named an RGB LED (level 3, 7 days out of its bag) and missed an RFFC5071A mixer at level 5, 48 hours
  (its data sheet, rev. E). Choosing "Yes" at JLCPCB's Bake Components opens a text box: name each part with its level there, and 60 C for an LED. (a private radar receiver board, 2026-12-28)
- **Search a substitute resistor by its ohms, never by the digits in the old part's number.** UNI-ROYAL's 0402WGF620KTCE is 6.2 ohm: three digits and a letter for the multiplier, K = 0.01. Read as
  "620K" or "62 k" it finds parts that fit the lands and break the circuit. Compare value, tolerance and temperature coefficient of both codes in the assembler's own table. (a private radar receiver board, 2026-12-28)
- **JLCPCB's columns can contradict the maker's sheet: read the sheet before substituting, a crystal's above all.** Of 12 MHz crystals listed with 40 and 50 ohm two had 80 ohm in the sheet (C7294549,
  C258938) and one 65; and one listed without a figure has 50 (C5261127), so open those sheets too. (ABM8-272-T3 oversold, -185 free with 1,143 listed; BenchPower and BenchRF, 2026-12-28)
  - **Compare what the oscillator sees at worst, R1 (1 + C0/CL)^2 with the board's own load as CL, not R1 alone:** 65 ohm with 1.3 pF equals 50 ohm with 3 pF; 80 ohm with 3 pF asks for 60 % more.
  - Ask whether JLCPCB has a drawing of the substitute: a four-pad 3225 turned by 90 degrees still touches all four lands.
  - What both boards take on an RP2350 in the place of Raspberry Pi's: Starwave X322541201210A, C5128505. It is made for 12 pF, so on 15 pF capacitors it runs some 60 ppm fast (estimate): nothing to
    USB, much to a radio. Not measured; a few ABM8-272-T3 in the drawer go on the same pads. `sim/spice/inout.py crystal` in BenchRF compares crystals in the board's own circuit.
- **Basic parts where good enough** (Jason, CostasLink-FMC, 2026-11-26: "If you don't need the Extended parts,
  and you're quite sure that Basic parts are good enough, switch to basic parts").
  - The fee is per code. Moving some of a line's uses saves nothing unless all of them move.
  - A part chooser's own defaults ("C0G as required" for small capacitors, ±1 % or ±0.05 pF because it was the
    tightest stocked) are not the circuit's needs. Read the data sheet for what the pin asks: an eFuse's timer
    capacitor needs only a 4 V rating.
  - Switch with confidence a capacitor whose tolerance or dielectric doesn't matter where it sits: bias decoupling
    behind a choke, a DC block behind 1 kohm, a baseband pole far from the band, a telemetry input.
  - Switch a resistor to the nearest Preferred value only where the change is far inside what the circuit
    notices (a detector's 52.3 ohm match to 51).
  - Leave Extended every divider that sets a voltage or a threshold, every gain or bias resistor, loop filters,
    parts whose measured models are in the RF simulation, and anything whose rating the Basic part misses.
  - Searching each line again on the day matters: JLCPCB reclassifies parts.
  - The same pass found a line that could not be bought at all: a feeder minimum (`leastPatchNumber`, 645) over
    the stock (446). The cost estimate should flag stock below the line's buy, not below the need.
- **JLCPCB's 0402 basics** (10 k C25744, 1 k C11702, 470 C25117, 1.5 k C25867, 100 n C1525,
  1 n C1523) and the 0603 10 ohm (C22859) and 1 uF (C15849) are the values that let a SOIC's
  pins have their resistors at the pin pitch; 51 ohm (C25125) and 3.9 k (C51721) are extended. (AMOD-P and AMOD-A, 2026-10-25)
- **Choose the small package first, and look for it under every name.**  A SOIC-16 (10.5 mm courtyard) and a SOIC-8
  op amp did not fit beside both jacks; the TSSOP-16 and the SOT-23-6 did.  TI's TSSOP 4046 had 21 in stock, but
  Nexperia's automotive grade (74HC4046APW-Q100J) had 234: search the "-Q100" and other vendors' parts before giving
  up on a package.  Read the small package's pinout from the datasheet; the SOT-23-6 OPA847 moves the pins. (AMOD-P and AMOD-A, 2026-10-25)
- **Thin stock the user has accepted is a per-part exception, not a loosened rule.**  `stock_exception` on the part
  records who accepted it and when; the fab check prints it beside the stock instead of failing. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Search JLCPCB by category before giving up on a part family.**  Part numbers found Mini-Circuits mixers with 2-15
  in stock; the category "RF Mixers" found the ADEX-10L+ with 861. (AMOD and RF-MOD, 2026-10-28)
- **A JLCPCB search row whose code has eleven characters and begins C99 is a catalogue placeholder, not an offer.**
  Of 412 rows returned by one afternoon's searches, 51 were of this kind: every one with no stock, and priced at
  $0.0396, $0.0057 or $0.0007 for one piece (an AD8317 log detector "at $0.04" beside the real row at $11.55). A
  survey that takes the first match, or sorts by price, reads these first. Keep only rows with stock above zero before
  reading a price. (JLCPCB's parts search as of 2026-12; planning a bench switch matrix, 2026-12-22)
- **"In stock" is not "free to order".** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - JLCPCB's parts API returns `stockCount` and `canPresaleNumber`. The second is the stock less what other orders hold.
  - On the order day four codes read 644 to 51 401 in stock and were oversold, the free count negative: a 27 ohm and a
    6.8 k 0402, a 220 nF 0402, the OPA847IDBVR. Another went from 40 328 to 74 in four days.
  - The rule: check the free count, for the codes a board orders, on the day you pay. AMOD's stock gate now uses
    `min(stockCount, canPresaleNumber)` and ignores codes no BOM orders (a dropped tile's crystal had none free).
  - A stock that looks deep is no comfort: Raspberry Pi's 12 MHz crystal ABM8-272-T3 went from 1,351 free to 185 oversold in 30 hours, with 1,143 still shown "in stock", between a finished
    release and the evening it was to be paid (BenchRF, 2026-12-27). Six other boards of Jason's name it. So make the release again within the hour of the upload, however fresh the files are.
  - **A finished board that waits needs every line asked again, not only the thin ones.** Within two days a bead with 11,605 free was 1,456 oversold and a clock buffer fell from 660 to 49
    (DroneSAR, 2026-12-28); the list by hand of "few left" parts named neither. If the order waits weeks for sourced parts, buy the scarce shelf parts into the own library first.
  - **Read `isBuyComponent` and `noBuyReason` too: the free count can stay high on a part JLCPCB has stopped selling.** The same crystal went overnight from 7,488 free to `isBuyComponent` "0", "This product is no longer manufactured.", with `canPresaleNumber` still 7,396;
    only its `stockCount` of 0 gave it away. The label is JLCPCB's: Digi-Key still listed the part as active by a web search. Ask the maker or a distributor before calling a part discontinued. (EGGdyCurrents, 2026-12-30)
  - The bead's automotive grade was free (Murata BLM31KN121SH1L for SN1L). Compare the two data sheets, not the listings: JLCPCB says 20 mohm for the one and 9 for the other, Murata 9 for both.
  - Swap for the same value and package; for an IC the same die on another reel (OPA847IDBVT for IDBVR).
  - **For a line with under 100 free, have the second part read and compared before the order day.** An ESD diode, ESD103-B1-02EL, went 74, 33, 3 free in two days, under the feeder's minimum of 5, while the user stood at the
    cart. Infineon's TSLP-2-20, SOD-882 and TI's X1SON (DPY) are one outline by the makers' drawings (1.0 x 0.6 mm, terminals 0.25 x 0.50 at 0.65), so the Littelfuse SP3522-01ETG took its lands and no copper moved. On an RF line
    solve it again with the new capacitance: 0.15 pF for 0.13 cost 0.01 dB at 5.8 GHz, computed. (DroneSAR, 2026-12-30)
    Or on a tray: FT2232HL-REEL had 52 listed and 117 fewer than none free, FT2232HL-TRAY 11 free. That board's release said "stock 55, ok": it read the listed number.
    Its check now fails on the free one, and was seen to fail before the code was swapped (ECP5-white-rabbit, 2026-12-24).
  - **Then fit the swapped code's rotation afresh.** JLCPCB draws each code separately: the IDBVT's drawing is a quarter
    turn from the IDBVR's (+180 against +270). Copying the old code's entry would have put the op amp in a quarter
    turn out; `check_rotations.py` caught it on the rebuilt BOM.
- **Do not cancel a placed order that holds the last of a chip.** (RabbitEars rev A, 2026-12-27)
  - Two days after the order JLCPCB would still change the width and gap of impedance lines, and nothing else: for a strip of copper it offered to
    cancel, and to take a new order. That order held its last 8 ONET8501P, a discontinued chip, and the shelf showed 0.
  - Its assembly terms do not say what becomes of a cancelled order's parts. Its "file replacement" (asked of customer service; the old order is
    cancelled and refunded) reserves them for 48 hours, "whenever possible": have the scarce codes confirmed in writing first, and the new files ready.
  - How it ended: no new Gerber file for the placed order, no reservation of the 8 chips. The order went on with the faulty copper, to be mended by hand.
  - So look for what cannot be changed later before paying, and ask first whether a fault can be mended by hand on the finished boards.
- **Check the stock of every specialised chip before committing a new revision to it, and again on the day of the
  order.** Every SOIC-20 listing of the SN75161B at JLCPCB showed 0 on the day rev B's release was made. (GPiBridge rev B, 2026-11-21)
  An RF switch went from 26 to 1 between one evening and the next morning (BGS12WN6). Its older sibling with the same pins, pads and truth table had 31 000 (BGS12SN6), so for each thin
  part look for a pin-for-pin twin while designing, and write it beside the part. (RabbitEars, 2026-12-24)
- **Two filters of one series can have different land patterns.** TDK's DEA165538BT-2263 and -2236 share a body and a name but for four digits, and not their pads. Open each variant's own
  drawing. (RabbitEars, 2026-12-24, found by an outside review.)
  Mini-Circuits' LFCN and LFCG low-passes share a name pattern and not a case (FV1206 and GE0805C-2). (a private radio project, 2026-12-30)
- **A parts list copied from the last board is a list of candidates: query every code again
  before the new plan names it.** Eleven weeks after a board's order, three of its parts
  had no stock at JLCPCB and were oversold (DRV8874PWPR, TMAG5273A2, with the MAX30102 the
  next plan wanted), its controller had gone from 16,231 to 3,260 with 1,452 free
  (RP2354A), and one inductor had gone the other way, from 667 to 6,039. The siblings in
  stock were not drop-ins: the TMAG5273A1 has other ranges and costs four times as much;
  the DRV8876 shares a package name and nothing checked. (three holiday boards planned
  from OWLternatingCurrent's BOM, 2026-12-23; JLCPCB's parts API, `stockCount` and
  `canPresaleNumber`)
- **Run the parts survey before the plan names parts.** The plan carried a PA chosen three weeks earlier and an
  ADC named from memory. JLCPCB's shelf on the day had none of that PA, one of that ADC (and 393 of its sibling),
  and ten of the demodulator the whole receiver is built round. A survey is a script over a table of candidates
  (`tools/parts_survey.py`), re-run on the day of the order; matching by part-number prefix also returns other
  makers' parts under the same name and unrelated parts, so every row is read before it is believed. (CostasLink-FMC, 2026-11-25)
- **JLCPCB stocks hinged-lid microSD sockets** (Hirose DM3CS-SF). Search the listing text "Hinged Lid", not "hinge". How to hold the card in flight: "A memory card that flies" in `guide/mechanical/mechanical.md`. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **A JLCPCB listing's minimum order** (minPurchaseNum) can make a part look short. Keep an alternate listing of the
  same part (LCSC_ALT). (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25) The end of a reel can carry it as well: a
  27 ohm 0402 with 2,654 left asked for all 2,654. Compare the minimum with the need in the release script.
  (Hertz to Heart, 2026-12-23)

## Codes, ratings, packages and footprints

- **Every code is checked against its description.** Eight ECP5 codes typed from memory
  named the wrong part: a 2.2 pF capacitor was a 180 kΩ 1206 resistor, a 24.9 Ω load
  470 kΩ. Every check that existed passed (ECP5 4c). The release must fail if:
  - any LCSC code's JLCPCB description lacks the schematic's value and package;
  - any SMD part has no code. Eleven codeless parts silently became "hand-solder" on
    ECP5.
- **The part must fit the copper, and that is asked of every part.** Compare every ordered code's EasyEDA land pattern
  with the board (`footprint_check.py`: HOLE, PADS, LAND, datum). A substituted switch
  with two locating posts and no holes stopped JLCPCB's line (Icepi P38). Then list what had no land pattern to compare, and
  compare it with its maker's outline drawing: `tools/lands/check_lands.py` fails until that list is empty. (2026-12-26)
- **In a land drawing, ask of every number whether it goes to a pad's centre or to its edge.** RF360 gives 0.4625 mm from the
  part's middle to the CENTRE of a row of 0.275 mm pads. It was read as the distance to the outer edge, so six filters stood
  half off their pads through three release candidates. (DroneChirp-TXR, found by a reader of the order's files, 2026-12-24)
  - The sign was there: a gap of 0.0625 mm, under the fab's limit. It was mended (trimmed pads, two DRC exceptions, a remark to the
    fab) in place of being doubted. **A maker's land that a normal fab cannot make is probably misread.**
  - Test the reading: add up the drawing's other numbers, and lay the part's own terminals on the pads.
  - Look at the drawing as a picture. Text pulled from the PDF gives the number without its arrows.
- **A land drawing's X and Y belong to its drawing, not to your footprint: turn the pad sizes with the centres.** The Si549's sheet draws the
  package upright and its land lying on its side. A footprint drawn upright took the centres turned and the sizes not, so the two pads at the ends
  covered 59 % of their terminals; a second board copied it. Found by a reader before either was ordered. (ECP5-white-rabbit and CostasLink-FMC, 2026-12-26)
  - **So never turn by hand.** Write each pad as the drawing has it, in the drawing's own frame (x, y, width, height); then turn the finished set with one function that exchanges
    width and height when it exchanges x and y. In the drawing's frame every number can be read back against the figure.
  - Say in the generator which way up each figure stands: outline, land and pin-out can each stand another way in one data sheet.
  - Numbers, centres and pitch were all right, so a check of pin numbers or pad centres passes. Compare each pad's width and height with the terminal's.
    A check for a whole board: lay the assembler's drawing of the part over yours, and ask for each pad how much of the one area the other covers, both ways. Take all pads of one number together (a cooling pad may be drawn as nine), and plant a turned,
    a shrunk and a shifted pad: a check of centres missed the first two. (a private radar receiver board, 2026-12-26) Take your own pads from the plotted file: in the board file a custom pad, such as the corner lands of KiCad's TQFN,
    is only its small anchor, and eight good pads looked like faults. (BenchRF, 2026-12-26)
  - **Take the terminals for that from the outline drawing, a second figure.** A check made from the land drawing repeats the misreading and agrees with it.
- **A footprint copied from another board is an unchecked footprint, however often it was copied.** A copy carries the fault, and looks like a second witness for it. Three so far: a Pmod
  socket mirrored end to end, a barrel jack's outline 2.35 mm out, an oscillator's pads turned by 90 degrees.
  - Compare it with the part's own drawing in the new board (`tools/lands/check_lands.py`), and ask first whether the board it came from was ever built.
  - Fault found: tell the board it came from, and look for other copies the same day ([build-system](../build-system/siblings-and-documents.md#sibling-boards-and-revisions)).
    (ECP5-2ADC-2DAC, 2026-11-16; BenchPower, 2026-12-23; CostasLink-FMC, 2026-12-26)
- **A check that prints a miss and passes is no check.** The same board's `footprint_check.py` had printed "worst pad-centre miss
  0.222 mm" against JLCPCB's drawing in every release. Now over 0.15 mm fails, unless one line says why, with the largest miss it answers for.
  Eleven pairs have a line (longer toes on SOT-23, a tab spaced differently); the true fault was the twelfth.
  - **Or measure what matters, and no line is needed:** a lead slides on its pad, a pin does not slide in its hole. ECP5-white-rabbit had 17 such notes. By the share of each surface pad that lies on
    our copper all 16 harmless ones passed (81 % or more), and by the room a pin lacks, miss - (our hole - theirs) / 2, the one true fault stood alone: 0.35 mm at the Ethernet jack.
    Lay holes on holes for this, not where the solder pads fit best. (`mfg/footprint_check.py`, `pins()` and `cover()`, 2026-12-25)
  - An MPN search can return a zero-stock code first; read the stock column.
  - Family variants differ mechanically.
- **Ratings.** Read voltage, current and power off the code's own description:
  - a 50 mA chip inductor was drawn where a 600 mA power inductor was required (ECP5 4b);
  - check resistor power at the worst-case input (ECP5 R2).
  - choose a choke by its current first: one chosen for its impedance bore 240 mA, and the amplifier behind it takes 350. (a private radio project, 2026-12-30)
- **The part is its attributes, not its value field** (GPSDO, 2026-10-10). Rev A and
  rev B carried F2002 as "1.1A PPTC", and its code C70076 is the nSMD050-24V: 0.5 A
  hold, 1 A trip, under the 643 mA heater it fuses. Read every protection and power
  part's ratings (hold and trip current, voltage, power) off the code's own attributes
  (`jlc_api.by_code(code)` in GPSDO's `mfg/`) and compare them with the value printed
  on the sheet. (A case of "Ratings".) The attributes can be wrong themselves: "JLCPCB's columns can contradict", above.
- **Packages.** 0805 or 0603 for hand rework and probing, unless the datasheet or the
  density says otherwise (GPSDO P6, Icepi P16). Prefer solderable packages that are
  common everywhere.
- **A fetched footprint can carry the board edge.** An edge-mount jack's EasyEDA
  footprint (easyeda2kicad) draws Edge.Cuts lines, and KiCad cuts the board along them.
  Read a fetched footprint's layers before vendoring it. Choose vertical or edge-mount
  on purpose. CostasLink's first MMCX candidate, BWMMCX-KEF (C5250057), was edge-mount;
  the taps wanted the vertical BWMMCX-KE (C5137198).
  KiCad's own plugs may have marks beyond the edge: derive a copy without them, do not ignore the warning. (a private radio project, 2026-12-30)
- **Look at a gate package's pinout against the routing before choosing it.** The
  74LVC2G14's VCC pin sits between its two outputs, so on a 2-layer board whose bottom was
  all bus columns its supply had no way out. Two R + LED lamps from 3.3 V into the lines
  (lit while low, about 1 mA, only then) did the job with no IC (GPS hub).
- **A DIP switch is for milliamps.**  Its contacts are rated tens of milliamps: switch a reference resistor or a
  coupling capacitor, never a current shunt.  Laid out at rot 90 its two rows become two columns: one side for the
  common node, the other for the switched parts. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **A termination is a load a signal generator can burn.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - A 49.9 ohm 0402 is rated 62.5 mW. A generator set to 10 V p-p into 50 ohm (20 V p-p open) puts 0.25 W in it.
  - A back-termination behind an OPA810 into a shorted jack takes I_sc^2 R, about 0.28 W.
  - The rule: rate every termination and back-termination at 0.2 W or more. That needs no layout change:
    Vishay's CRCW0402...HP is 200 mW in 0402, and Yageo's SR0603 is 250 mW in 0603.
  - This is the op-amp reviewers' "size the resistors a misplaced scope clip loads", applied to every jack.
- **Check a fresh part search for absolute-max traps.** (DroneChirp-TXR rev B, 2026-11-23)
  - The BGA524N6's PON may not exceed VCC + 0.3 V, even with VCC off. So a 3.3 V S-line cannot drive a 2.8 V LNA's
    enable. Switch the LDO's EN and tie PON to the supply.
  - Two facing PE42540s pair RF1-RF2 and RF3-RF4. Invert V1 only, not both control bits as with the ADRF5040.
  - An RF switch "for 1.8 V logic" often forbids 3.3 V, whatever its supply may be: a SKY13416's control pins stand 3.0 V, a SKY13330's
    2.7 V beside a supply of up to 4.8. Every line from 3.3 V logic then needs a divider. (a private radio project, 2026-12-30)
  - **A "pin-compatible" second source can have the opposite control sense.** The PE42421 replaces the PE4259 pad for pad, and with CTRL high
    it joins RFC to RF2 where the PE4259 joins RF1. Compare the truth tables, not the pin tables. (the same project; both sheets, table 5)
  - **A larger chip of the family is a BOM change only if it is made in your package.** Read the package table, then compare the pinout tables by
    script. The ECP5 45F has all 256 balls of the 25F; the 85F has no 256-ball package. (ECP5-2ADC-2DAC rev B, 2026-12-31)
    More logic is not more power: the core's copper and heat stay checked for the old current; make that a gateware rule. (DroneSAR-D, 2026-12-31)
- **A current figure times the supply can already be the absolute maximum.** 175 mA at 8 V is 1.4 W, which was that
  amplifier's absolute-maximum dissipation. Multiply before the layout: such a part needs copper, vias and a
  temperature sensor planned around it. (CostasLink-FMC, 2026-11-25)
- **An LED with one large and one small pad: prove which pad is the cathode, on a loose part with a meter, before the footprint is trusted.**
  A data sheet's outline shows the top and then the pads from below, often without saying so, and the two mirror each other. XL-2835SURC-05
  (C2843878): the marked corner is pin 1, the cathode; the large pad seems to sit under it, and is the anode. JLCPCB's library had the cathode
  on the large pad in October 2026, our footprint was that drawing, and the placement check compared the two and passed. Board A's LED never lit.
  Its unequal lands also rule out the easy repair: turned round in place, the 1.98 mm pad bridges both lands by 0.56 mm. By December JLCPCB had
  redrawn the part with pin 1 on the small pad, so a part's drawing is read again at every order. (ECP5-2ADC-2DAC rev A: the anode found by
  meter 2026-11-18, the pad read from a photo of the lead frame through the lens 2026-12-24)
- **Check that an LED is not taped face down.** The data sheet of a 1206 red in deep stock (P2-1206R, C2827254) is titled
  反编, reverse-taped, for shining through a hole in the board. The body is ordinary and the listing says nothing, but a
  machine would place it upside down. Look for 反编, "reverse mount" or "R" in the title and the taping drawing. (Hertz to
  Heart, 2026-12-24, read in the data sheet)
- **"C0G" and "NP0" are one dielectric.** A release check that wants "C0G" in JLCPCB's description stops on a part listed as
  NP0: accept either word. (Hertz to Heart, 2026-12-23)

## Data sheets

- **Datasheets** go in `datasheets/`, gitignored for copyright. Fetch all of them: every
  IC, connector and mechanical part. Read pinouts from the datasheet's **pin figure**,
  not only its table.
  - **Analog Devices PDFs download directly** (Jason, 2026-10-08):
    `https://www.analog.com/media/en/technical-documentation/data-sheets/<name>.pdf`
    with plain `wget` (ECP5 `tools/adi_datasheet.py ad9238`). The product pages that link
    to them return 403 to scripts. The name is the datasheet's, not always the part's: the
    AD9767 is in `ad9763_9765_9767.pdf` and `ad9767.pdf` is a 404. Case does not matter.
    LCSC's copies come through JLCPCB's file endpoint (`tools/jlc_datasheet.py <code>`). By 2026-12-23 the parts
    search gives the link in a new field, `dataManualFileAccessIdUrl`, good for 30 minutes: ask afresh for each file
    (BenchPower `tools/fetch_datasheets.py`; the old field is empty, which looks like "no data sheet").
  - **After a scripted download, check that each file is what its name says.** Nine requests to Mini-Circuits with `%2B`
    for the plus sign in a part's name returned 118-byte "403 Forbidden" pages saved as `.pdf`; the same address with a
    literal `+` worked. `file -b *.pdf` finds them in a second. (a private radio project, 2026-12-30)
    Other makers' sites send a web page with status 200. **Then look for the part number in the text of each file:** three of about 75 held another part (a seller's link gave the BAV19WS for the BAT15-04W,
    holders for a 20 mm cell for the 12 mm one, the B340A in SMC for the SMA form). Drawings without text need an eye. (the same project)
  - **Read the small parts' sheets as well, before the layout.** On BenchPower the last 21, put off as "common parts",
    moved the inrush (the MOSFET's operating area), the 5 V rail (LEDs' 5.3 V limit), and the holes of the 20 A
    connector. (2026-12-23)
  - **When you have to ask Jason for a datasheet, ask for the link** he would click, not
    just the file: the link shows the vendor's URL pattern, so next time you can fetch that
    vendor's PDFs yourself.
- **Documents the user drops in are sorted the same day**: identified by title and version (pdfinfo, the first
  page), exact duplicates found by hash, an older version removed only after a program has shown the newer one
  contains what matters, renamed by what they are, moved to the git-ignored `datasheets/`, and listed in a tracked
  `docs/DATASHEETS.md` with what each settled and what was removed. (CostasLink-FMC, 2026-11-25)
- **A regulator that starts only on an I2C command cannot power the thing that sends it.** The TPS55288 buck-boost looked like one converter
  for USB and a 24 V jack until its register map showed the output off at reset. Read the reset values, not only the features.
  (ECP5-white-rabbit, 2026-12-24.)
- **Read which package and grade a noise table is for.** The Si549's sheet has one phase-noise table, for the 3.2 x 5 mm part in the
  50 ppm grade; the design had picked the 5 x 7 mm part and quoted the table as its own. (ECP5-white-rabbit, 2026-12-24.)
  And which version: the TLV3011's reference is good to 1 %, the TLV3011B's, on a later page of the same sheet, to 1.5 %. (a private radio project, 2026-12-30)

## Connectors and parts worth knowing

- **Connectors JLCPCB stocks only in part** (GPS adapters, 2026-10-08). The genuine JST GH
  side-entry headers: 10-pin plenty (C2683602), 8-pin none (C265111), 6-pin 118. JUSHUO's
  GH-compatible GH125-SxxDCA-00 had all three. Its signal pads match KiCad's JST land
  pattern exactly, but its mounting pads sit 0.30 mm further toward the mating face, so the
  footprint's pads were stretched to take either part. Beware "1.25 mm" headers that are
  Molex PicoBlade (MX 1.25) clones, not GH: the description says which.
- **Parts to know for a teaching board** (op-amp board, 2026-10-24):
  - **RH-5019 SMT test loop, C5199800** ($0.10, 101 k in stock): one 4.0 x 2.2 mm pad, a 3.8 mm wire loop a
    scope hook or mini-grabber takes. The right "test point" when students will clip on; a 2.54 mm pin
    is through-hole and flops over with the hook. JLCPCB rotation 0 (predicted; the loop lies along x).
  - **KingTek DSIC02LSGET 2-way DIP, C54949** (SMD, 2.54 mm, raised sliders): one per selectable variant,
    so nothing ships loose. Same family as the Lorenz 6-way, whose +270 was read; the 2-way is +270
    predicted. Pins 1-4 are position 1, 2-3 position 2; "ON" is toward +x in the footprint frame.
  - **MMBT3906 has no Basic-library code**: C53444 (onsemi), C2143 and C727128 are all Extended. The
    MMBT3904 C20526 is Basic. One Extended fee is the price of a real PNP.
  - **Bourns 3362P-1-xxx, C52754333 (50 Ω)**: three holes in a triangle, so it fits one way; 520 in stock, with
    the 100 Ω C52754331 as the drop-in alternate.  Its body is not centred on the pins: pins 1 and 3 sit
    3.53 mm from the body's edge and pin 2 2.54 mm further in, so the body's centre is on the line of pins
    1 and 3 (Bourns' 3362P drawing; EasyEDA's agrees).
- **An LCSC category or title is not a drawing: read the drawing and the frequency rating before choosing an RF
  connector** (CostasLink-FMC, 2026-11-26). Searching for an end-launch SMA, the BWSMA-KE-Z001 and the
  HL-SMA-KE-02 are listed as "board edge" and are vertical through-hole parts; most real edge clamps stocked are
  rated to 3 GHz (XUNPU SMA-KE-347) or 6 GHz at VSWR 1.5 (MyAntenna A-SMA-KE-13.5A). The two that suit 5-6 GHz and
  are stocked in quantity: **Amphenol RF 132322** (C42394535: DC-18 GHz, VSWR 1.3, the maker's land pattern, a
  0.76 mm pin; JLCPCB lists it for SMT) and **Samtec SMA-J-P-H-ST-EM1** (C5199907: 20 GHz, a 1.27 mm pin, wave
  soldered). Flat-tab versions (Amphenol 132357-11, 901-10309) are better launches but were out of stock. `guide/rf/` has the
  launch. The same trap with MMCX: BWMMCX-KEF, listed as "SMD", lies on the board's edge with its body 4.5 mm over it; the
  vertical one is BWMMCX-KE, four legs on a 2.54 mm square. It was in the circuit until its drawing was opened to write the
  footprint (DroneSAR-C, 2026-12-23).
- **LCSC's PDF for an Analog Devices part may be a stub: take the maker's own.** The file under the part's code was a short
  stand-in, not the data sheet (DroneSAR-C, 2026-12-23). `tools/adi_datasheet.py` in that repository fetches the maker's.
- **A slide switch's travel can be read from the data sheet's section.**  The MSK12C02
  drawing shows the handle carrying the moving contact onto the terminal on its own side,
  with the common in the middle: the slider toward pin 1 closes pin 1.  Still an ohmmeter
  check on the first board. (PID motor board, 2026-10-24/26)
- **To drive a 3.3 or 5 V output from a 3.3 V FPGA, use a two-supply translator, not a plain gate on 5 V.** A 74LVC gate on 5 V wants
  0.7 x 5 = 3.5 V for a high. An SN74LVC2T45 keeps its input side on 3.3 V while its output side sits on either; four channels in parallel are
  5.5 ohm at worst, enough for 4.5 V into 50 ohm. With either supply at ground its outputs are high impedance, which gives software an off
  switch. (ECP5-white-rabbit, 2026-12-24; from the data sheet, not measured.)

## Capacitor types and their limits

- **An integrator's capacitor is a filter part: film or C0G, never X5R.**  A 10 µF X5R
  loses much of its value at the few volts the integrator holds, so I's time constant moves
  with its own output (`guide/parts/`).  Polypropylene at 10 µF is a brick (27.5 mm leads), so
  go to 1 µF and let the 1 M trimmer carry RC to 1 s; that also spreads the useful I range
  over the whole turn instead of its first tenth.  The price is a bipolar op-amp's bias
  current through the bigger resistance (LM321: 45 nA x 1 MΩ = 45 mV of residual), which a
  behavioural op-amp model does not show: put it in a check.  Panasonic's ECW-F (450 V,
  "active filter circuit" in its own data sheet) is stocked at JLCPCB (C242107, 18.1 x 9.3 mm,
  leads on 15 mm); JLCPCB's land pattern (`easyeda.py`) confirmed the footprint's origin. (PID motor board, 2026-10-24/26)

A schematic assumes ideal parts, and every real part does the circuit some damage.
Choose the part that does the least, at a sensible price.

- **Class 1 ceramics (C0G/NP0):** low loss, stable with voltage and temperature, 5 % (1 %
  for more money), up to about 220 nF/25 V in 1210. Use them for filters, RF matching,
  oscillators and crystal loads, PLL loop filters, timing, and low-distortion coupling.
- **Class 2/3 ceramics (X7R, X5R, Y5V...)** are cheap and large, but their value moves:
  - **with DC bias:** an X5R can lose about 84 % of its capacitance at its rated voltage.
    Read the maker's bias curve for the actual part (Murata SimSurfing, TDK, Samsung)
    and design with the capacitance at the working voltage. Use a larger value or a
    higher rating: Rosenberg uses 100 nF/100 V X7R up to 35 V. The same value in a
    smaller case loses more.
  - **with temperature:** −70 % from 25 to 75 °C in the worst part Rosenberg has seen.
  - So **never in an RC timer, a filter that sets a frequency, or an audio coupling
    capacitor**: the time constant comes out short and the signal distorted.
  - **They are piezoelectric.** They pick up vibration beside a sensitive sensor, and a
    current at audio frequency makes them sing: LED PWM, coil drives and burst-mode
    regulators between 1 and 20 kHz make MLCCs audible. Use C0G or film there, or
    switch above 20 kHz.
- **Self-resonance:** every capacitor is a series RLC and an inductor above its
  self-resonant frequency. Pick values and packages whose SRF lies above the band they
  serve. Mounted, the pads and vias usually add more inductance than the part (`guide/fast-digital/`).
- **Aluminium electrolytics:** the most capacitance per dollar; polarized (reversed, they
  vent "dirty brown muck and smoke"); leaky; ±20 %; and they wear out. Life is rated in
  hours at 105 °C at rated ripple current, and roughly doubles for every 10 °C cooler.
  Check the ripple current at the frequency it flows at.
- **Polymer** (aluminium or tantalum polymer): "dry" electrolytics with low ESR, little
  loss of value under bias, and long life (check the datasheet). An economical
  replacement for a bank of large MLCCs.
- **Tantalum (MnO2)** is mostly replaced by polymer. If one is used, derate its voltage
  by half: they fail short, and can burn.
- **Film:** stable, accurate, low loss, high voltage; polypropylene has the lowest loss.
  Mostly through-hole; SMD parts are PPS. **Silver mica** is the best and dearest, for
  crazy specifications only.

## Resistors, inductors and semiconductors

- **Resistors:** check dissipation at the worst case and the voltage rating (typically
  50-75 V for 0603, 150 V for 0805). Thick film is fine for most things; use thin or
  metal film for low 1/f excess noise and low distortion in precision analog, with a low
  tempco and power to spare where self-heating would distort. Pulse-rated (anti-surge)
  parts take inrush and surges. A hot resistor needs copper to spread its heat, and big
  copper adds capacitance.
  Let a script over the netlist ask it of every resistor, the small ones too: a 1 k pull-up from gate to source, 0402, stood across 11.3 V while on, 0.13 W on a part for
  0.063 W. Two in series also halved the gate's voltage. (a private radio project, 2026-12-30)
  Signal heats a resistor too: two in the gate network of a power amplifier took 0.28 and 0.45 W, where an 0603 stands 0.1. (a private radio project,
  2026-12-30; simulated)
- **Inductors:** for a DC-DC converter, the type its datasheet asks for, with a
  saturation current above the peak current (not the average), shielded where
  neighbours are sensitive. For RF matching and filters, simulate with the maker's model
  including Q, and keep the SRF well above the frequency of use, or the inductor is a
  capacitor.
- **A coil has to hold the converter's own current limit, not only the load's peak.** In an overload or a short the chip
  runs the coil up to its limit's *maximum*, and a coil that has saturated below that no longer slows the current. TI
  asks for it in words ("ideally, the saturation current is at least the high-side limit"). BenchPower's 3.3 V coil held
  2.35 A at the least, enough for a load of 2.2, behind a chip that limits at up to 5.8 A: 4 mm became 7 mm after
  routing. Take the column that every piece holds, not the typical one. (Found by Kimi, 2026-12-23)
- **Compare every limit a program may set with the worst of the part that backs it up.** Three electronic fuses were
  checked against the outlets' *ratings* and passed; at the low end of their spread they opened 1 to 5 % under the
  highest limit that a *command* could set, so the wrong part would have tripped. Keep those limits in one place, which
  the arithmetic and the firmware both read. (BenchPower, found by Kimi, 2026-12-23)
- **Linear regulators:** dissipation is (Vin max - Vout) x I max, at the highest ambient
  inside the enclosure. ECP5's ADC LDO was 0.36-0.45 W in a SOT-23-5 (187 °C/W): 110-129 °C
  in a 45 °C box. A resistor ahead of it shares the drop and filters the input (2.2 Ω
  1206: 0.1 W), as long as the headroom at the lowest input stays above the dropout.
- **Semiconductors:** compute dissipation and junction temperature at the highest
  ambient. A MOSFET's R_DS(on) at 100 °C is about 1.5 times its 25 °C value; add
  switching loss. θJA comes from the copper the part sits on, not from the datasheet's
  test board.
