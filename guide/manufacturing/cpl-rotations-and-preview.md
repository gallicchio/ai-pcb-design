# CPL rotations and the placement preview

Getting every part the right way round on JLCPCB's line, and proving it before paying.

## CPL rotations

* **JLCPCB's engineers ask about polarity before production.**  CostasLink rev A (2026-10-18, the day
  after the order): "we are not so sure about the polarities of the T101, L102 components", with a
  placement snapshot attached (their red mark is their model's pin 1).  The parts were the four-terminal
  balun and an 0402 chip inductor whose library entry is flagged polarised.  Answer from the board file,
  not from how the picture looks: compute where pad 1 lands from the footprint's rotation, name the net
  on it and the neighbour it runs to, check the datasheet's marking end, and say which end of the part
  their mark should be on.  Keep their picture in the board's mfg/jlcpcb_order/ and record the answer
  where the rotation is recorded, so the next order knows the question was asked and settled.
- **The parts page before the preview: compare every row with the BOM by a script, and do not mind "N parts detected, N + k confirmed".** Rows with a yellow mark ("processing of this component is
  difficult") can come unticked; tick them by hand. Three orders (110 rows / 111 confirmed, 110 / 111, 197 / 199) then counted more than there are, probably each such row twice, and the box beside "Select" kept a dash
  with every row ticked. What counts: every row ticked, the codes and places those of the BOM and the position file, the quantity at least boards x places. (BenchRF, BenchPower and a private radar receiver board, 2026-12-28)
- **Check a CPL rotation by overlaying their drawing on your pads, posts included.**
  Transform every pad of JLCPCB's land pattern (`easyeda.py <code>`) by the upload CPL's
  (x, y, rotation, counter-clockwise) and measure each against the board's pads.  A pin row
  alone is symmetric under 180 degrees: one reviewer "confirmed" the RK09K knob's rotation
  from its pin row while the posts and the body sat on the wrong side, 6-8 mm off; the
  overlay showed it at once.  Calibrate the overlay on parts whose rotation a real preview
  showed, and expect pad numbering to differ for LEDs and connectors. (PID motor board, 2026-10-24/26)
  - The op-amp's `scripts/check_overlay.py` (2026-10-29) does it from the upload files
    themselves (Mid X, Mid Y, Rotation, the BOM's codes), in the build: each of their pads
    within 0.25 mm of one of ours, pad for pad by number where both sides number alike,
    and for a connector whose pins are symmetric (BNC, screw terminals) the face a cable
    enters, turned by the CPL, against the nearest board edge's outward normal.  A terminal
    block turned for its wire openings puts their pin 1 in our hole 2: say so, it is right.
- **A pad fit cannot see the body: draw a through-hole part's body from the maker's
  drawing, and compare the centre of JLCPCB's whole drawing with your courtyard's**
  (the op-amp, rev A preview, 2026-10-29).  Every pad check passed RV1, a Bourns 3362P, at
  0.04 mm, but its footprint centred the body, silk box, courtyard and 3D model on the
  triangle of pins, where Bourns puts the body's centre on the line of pins 1 and 3,
  1.3 mm away.  The preview drew JLCPCB's body poking out of the printed box and Jason
  nudged it to the box, which moves the pins off the holes; harmless for legs that only
  fit their holes, wrong for anything placed by machine.  The centre of EasyEDA's drawing
  is in the `docType 4` entry's `bbox` (canvas units of 10 mil, from the land pattern's
  `c_origin`); turned and placed by the upload CPL it lands within 0.11 mm of the
  courtyard's centre for every other part on that board (0.4 mm for a KF301's side tab),
  so 0.5 mm is the line (op-amp `scripts/check_overlay.py`, `BODY_TOL`).
- **CPL rotations.** KiCad's zero and JLCPCB's zero differ by a property of **their**
  drawing of each LCSC part. Apply two things, in this order:
  1. **Bottom-side mirror:** `rot -> 180 - rot` (fixed points 90 and 270; confirmed on 10
     placements, Icepi jlcbuild).
  2. **Per-footprint correction**, taken only from a real "Confirm parts placement"
     preview. Absent from the table means nobody has looked; zero means somebody looked.
     **A correction belongs to the footprint, not to the LCSC code.** CostasLink's SMAs were
     given the +90 that was right for the ECP5 board, whose footprint for the same part
     has its barrel along -y; CostasLink's has it along +x, and every one needed turning in
     the preview. The 0 read there was then copied back to the ECP5's table, where it is
     wrong (found 2026-12-22 by comparing the two footprints). Key the table by both.
     The ECP5's `mfg/jlc_rotation.py` now does: `correction()` refuses a part on another footprint (rev B, 2026-12-25).
     A prediction from the drawings is a placeholder, not a reading.  When a part is predicted, read the footprint's
     own body outline (F.Fab) for its direction at 0, not a description of it.  The
     predictions by pin number (`footprint_check.py`'s fit of JLCPCB's drawing on ours)
     were right 32 for 32 on CostasLink rev A; the one from a description was the wrong one.
     Known so far:

| footprint / part | correction | evidence |
|---|---|---|
| `SOT-23-5` | +180 | GPSDO, 59 placements |
| `VSSOP-8_2.3x2mm_P0.5mm` | +180 | Icepi jlcbuild |
| `Texas_DRT-3` | +270 | Icepi jlcbuild (top side) |
| `TSOP-II-54_22.2x10.16mm_P0.8mm` | +270 | Icepi jlcbuild |
| `SOIC-8_5.3x5.3mm_P1.27mm` | +270 | Icepi jlcbuild, read twice |
| `QFN-20-1EP_4x4mm_P0.5mm` | +270 | Icepi jlcbuild, read twice |
| `Oscillator_SMD_SiT_PQFN-4Pin_2.5x2.0mm` | 0 | Icepi jlcbuild, read twice |
| `D_SOD-523` | 0 | Icepi jlcbuild |
| LF412 SOIC-8 (C15322), MPY634 SOIC-16W (C1523457) | +270 | Lorenz P8 |
| 6-way DIP switch C54952 | +270 | Lorenz P8 |
| 78L12 / 79L12 SOT-89 (C8615, C8626) | +180 | Lorenz P8 |
| BNC C41416668 | +90 | Lorenz P8 |
| Edge SMA BWSMA-KWE-Z001 C496551, on the EasyEDA footprint (`SMA_BWSMA-KWE-Z001`, barrel along +x at 0) | **0** | READ in JLCPCB's viewer (CostasLink rev A, 2026-10-17): at +90 all nine SMAs needed a quarter turn clockwise. Its body runs along +x at 0, as JLCPCB's drawing does |
| The same part on KiCad's own footprint (`SMA_BAT_Wireless_BWSMA-KWE-Z001`, barrel along -y at 0) | **+90** | BUILT: ECP5-2ADC-2DAC rev A was ordered at +90 and all six barrels point off the edge (its photos, 2026-11-16); at +0 its preview showed them along the edge (build 33) |
| 2.54 mm headers PZ254V-11-02P C492401, -03P C2937625, -06P C492405, PZ254V-12-18P C492426 | +270 | JLCPCB draws them lying along x, KiCad standing along y (ECP5 build 34; the 1x3, 1x6 and 2x9 by pin number, the 1x2 from the drawing). READ for the 1x2 and 1x3, with their 1.27 / 2.54 mm datum moves, in CostasLink rev A's preview (2026-10-17) |
| 2835 red LED XL-2835SURC-05 C2843878 | +180, and the CPL point 2 x 0.30 mm along its axis | READ in JLCPCB's viewer (ECP5 build 34, 2026-10-08): our footprint is JLCPCB's own drawing, yet +0 showed the cathode on the anode's side |
| 2x6 right-angle Pmod socket C22373932 | +270 | ECP5 build 33 preview showed +0 wrong (a quarter turn round); +270 from the drawings' body directions. Confirm in the next preview |
| USB-C HRO TYPE-C-31-M-12 C165948 | 0 | Lorenz (built), GPiBridge preview. Its *position* needs moving 1.572 mm: see "Part positions" below |
| GPiBridge's eleven: RP2354A 0, SN75160B +270, SN75161B 0, AO3401A, 2N7002, XC6206 +180, BM03B +180, AOTA inductor +180, KT-0805Y/G and NCD0805R1 LEDs 0 | as predicted | GPiBridge rev A preview, 2026-10-06: "all of the rotations were correct" |
| CostasLink rev A's 32, on KiCad's own footprints: QFN-24-1EP (ADL5380, ADL5375, PE43711), VQFN-16 (THS4541), MSOP-8/-10 (HMC536, AD8310, MCP4728), VSSOP-8 (OPA2187), TSSOP-10/-16 (ADS1115, AD5696R) all +270; SC-70-5/-6 (74LVC1G04/1G17/2G34/1G3157, TLV3601/3603) +180 and the TS5A3159's SC-70-6 +270, by pin number; SOT-89 ADL5611 C208262 +180 with a 0.7 mm datum move; U.FL C88374 on `U.FL_Hirose_U.FL-R-SMT-1_Vertical` +270 with a 0.763 mm datum move; MMCX BWMMCX-KE C5137198 0; QFN-32 MAX2871, QFN-6 SKY65404, the 3225 TCXO/VCXO, the HHM1907B1 balun, the SMAJ5.0A, the 1N4148W, the 0603 LEDs and the 5x5.9 polymer 0 | as predicted | CostasLink rev A preview, 2026-10-17: "Everything look correct except the SMAs" (the SMAs' row above); each by LCSC code in CostasLink's `mfg/jlc_rotation.py` |
| AMOD-and-RFMOD's SOT-23 family on KiCad's `SOT-23` / `SOT-23-5` / `SOT-23-6` where JLCPCB's package name ends "-BR" (pin 1 bottom-right): AO3401A C15127 (every powered tile's switch FET), 2N7002 C20917, MMBT3904 C20526, TMP235 C2868809, LM2664 C108573, TLV3501 C193413, TPS22917 C2681320, TPS7A2033 C2862740, SN74LVC1G17 C7836, LMH6629 C2059678, SMS7630 C6489012 | **+180** | Fit by pin number (AMOD-and-RFMOD `scripts/check_rotations.py`, 2026-10-28), agreeing with the GPSDO's SOT-23-5 and GPiBridge's AO3401A / 2N7002 readings above.  Rev A's table had them all at 0 as "the standard drawing", a prediction from a description: every powered tile's P-FET would have gone on backwards.  Not yet read on these boards; **read** for MMBT3904 C20526 and MMBT3906 C53444 on the op-amp's rev A preview (2026-10-29) |
| SOT-23-6 drawn in rows, "-BL" (pin 1 bottom-left): OPA847 C160422, LT6230 C580235, MT3608 C84817 | +270 | the same fit |
| SOT-23-5 drawn "-TL" (KiCad's own): OPA810 C2833513 | 0 | the same fit: the suffix, not the package, decides |
| `SOIC-8_3.9x4.9mm` PAM8302A C113367, `SOIC-14_3.9x8.7mm` MC1496 C7295, `TSSOP-16_4.4x5mm` 74HC4046 C546981 | +270 | the same fit, as the SOIC and TSSOP readings above |
| 1x3 header C2937625, 1x5 / 1x2 sockets C2894928 / C2894925 | +270, the datum at the middle pin (2.54 / 5.08 / 1.27 mm) | the same fit, as the header rows above |
| `Crystal_SMD_3225-4Pin` (TC32H4 TCXO C5119013, TXC 7U crystal C2889142) | 0 | the same fit, and CostasLink's 3225 reading; AMOD-and-RFMOD's table had said +180 from reading JLCPCB's drawing with y upward (easyeda's SVG y runs down) |
| GALI-84+ C3193261 on KiCad's `SOT-89-3` | +180, datum 0.593 mm | the same fit, on pins 1 and 3 only (pad 2 is the tab in their drawing, the lead in KiCad's) |
| MSK12C02 slide switch C431540 | 0, datum 0.251 mm | the same fit |
| The op-amp's rev A preview (2026-10-29), all **read**: DSIC02LSGET C54949 on its own 2-way footprint; KF301-5.0-2P / 3P C474881 / C474882 with the wire openings to the edge; B5819W C8598 and 1N4148W C81598 on KiCad's `D_SOD-123`; RH-5019 loop C5199800; R2512 C2934068 | +270; +180; 0; 0; 0 | Jason: "Everything else looked fine" |
| Bourns 3362P C52754333 on a footprint with pins 1/3 at y +1.27 and 2 at -1.27 | 0, read, **but its body is not centred on its pins** | pads fit within 0.04 mm, yet the preview showed JLCPCB's body 1.3 mm off the op-amp's printed box and Jason nudged it: see "A pad fit cannot see the body" |
| BenchRF rev A's 19, on KiCad's own footprints: SOT-23-6 (USBLC6 C7519, SN74LVC2G17 C10429), QFN-24 PE43711 C470929, DFN-8 AD8317 C578693, DHVQFN-16 74HC595BQ C730243, TSSOP-14/-16 (TLV9004 C2058050, ADS7828 C701650) +270; 4x0402 array C25725 +90; QFN-24 PE42482 C5121458, TQFN-32 MAX2871 C7458627, WSON-6 TMP117 C699536, WS2812B-2020 C52917434, B5819W C64885, M7 C95872, crystal C5128505, SiT oscillator C70743 and three without polarity 0 | as predicted by pin number, all **read** | BenchRF's preview, 2026-12-28: each dot's pixels put on the board, nearest pad looked up (scale from the pads' pitch) |

  Third-party rotation tables disagree with each other: GPSDO took one and got two wrong,
  one of them on 59 placements. List every unverified footprint in a
  `PLACEMENT_CHECKS.txt` for the day of ordering.
- **Part positions: JLCPCB places THEIR origin.** The CPL's Mid X/Y is where JLCPCB
  puts the origin of *their* library drawing of the part. Where that is not KiCad's
  origin, the part lands off its pads by the difference, whatever the rotation.
  - Every USB-C so far has done it. JLCPCB's drawing of the HRO TYPE-C-31-M-12
    (C165948) has its origin 1.572 mm from KiCad's, towards the pad row. So the preview
    showed it hanging off the board edge with its pads beside ours, and Jason moved it
    by hand on every board (Lorenz P9-P10; GPiBridge, 2026-10-06).
  - The Lorenz board's answer, that nothing in a CPL can address their model's origin,
    was wrong. The JLCPCB CPL is read by JLCPCB alone (the native CPL stays as KiCad
    wrote it), so put each part where their origin goes.
  - `footprint_check.py` fits their land pattern onto ours and reports where their
    origin sits in our footprint (its "datum"); GPiBridge's `make_release.py` adds it,
    turned with the part, to the JLCPCB CPL, and `PLACEMENT_CHECKS.txt` lists what
    moved. Check in the preview that each moved part sits on its pads.
  - AMOD-and-RFMOD's `scripts/check_rotations.py` (2026-10-28) does the same fit over every
    code on every board, turn and datum together, against `parts.JLC_ROTATION` and
    `parts.JLC_DATUM`; `gen_outputs.py` applies both and `check_outputs.py` accepts exactly
    those moves.  Run it whenever a part is added: it found the SOT-23 family above wrong
    on all five boards of a design that had passed every other check.
  - Through-hole parts with keyed hole patterns go in one way only; note them (Lorenz
    MANUFACTURING).
- **Parts rotations and datums need the same table**: JLCPCB's origin for a DPAK is 1.9 mm
  toward the tab from KiCad's, the RK09K's is the body centre, and their D2PAK is drawn
  turned 180° from KiCad's TO-263-2 (pins at +x) with its leads 2.45 mm further out.  `JLC_ROTATION` entries are
  `(deg, (dx, dy), how, note)`; the upload CPL moves each part by its shift rotated into
  board coordinates, and `check_outputs.py` proves the two CPLs differ by exactly the table. (PID motor board)
- **Fit JLCPCB's drawing to every footprint before trusting a rotation table.**  The AMOD boards' table set every
  SOT-23 at 0 ("the standard drawing").  JLCPCB's SOT-23 drawings are KiCad's turned 180 ("-BR" in the package name: pin
  1 bottom-right), its row-style SOT-23-6s KiCad's turned +90 ("-BL"), and one SOT-23-5 is KiCad's own ("-TL"): every
  powered tile's P-FET would have gone on backwards.  "Standard" is a prediction from a description, the kind the rotation table
  ("Rotation predictions and preview checks") warns about.  AMOD-and-RFMOD's `scripts/check_rotations.py` fits JLCPCB's land pattern onto the board's
  footprint by pad number at each quarter turn, and also reports the datum: it found the USB-C's 1.572 mm and the
  ADL5611's 0.7 mm that earlier previews had shown and that had been moved by hand. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
- **Fit a datum on single pads, and drop a pad that is drawn differently.**  A SOT-89's pad 2 is the lead in KiCad's
  footprint and the tab in JLCPCB's drawing; a fit over every pad put the origin 1.5 mm off.  Fit on the pad numbers that
  are single on both sides and drop any whose residual exceeds 0.5 mm. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
  - **A loose fit still has a datum, and it is not the mean of the pads' errors.** `datum_shift()` gave no shift when the worst pad missed by more than 0.15 mm, and
    `simulate()` forgave what was not moved: an RJ45 (C54408) stood 2.0 mm off its holes with "problems: none". But the mean is wrong for a SOT-23 whose pads
    JLCPCB draws 0.3 mm farther out: two pads on one side and one on the other make 0.1 mm of shift that is none, and the median 0.3 mm. The
    distance between the middles of the two pad patterns is right for both (1.995 mm for the RJ45, 0.000 for the SOT-23s) and wrong where one large pad is
    drawn differently: on a DFN 3.3 x 3.3 MOSFET (AON7544, C315567) the drain pulls the middles to 0.53 mm where the leads need 0.68. (ECP5-white-rabbit and BenchPower,
    2026-12-24)
  - **One measure settles all three: how much of each of their pads lies on ours of the same number, the least over the pads.** Try no shift, the mean, and each pad's own way to
    ours; take the smallest shift within 0.02 of the best, and only if it gains 0.1. RJ45 1.995 mm, AON7544 0.677, SOT-23 none; over the 219 kinds of part of
    two boards it moved one more, a QFN drawn 0.08 mm aside, and no
    SOT. Placed right, the worst pad covers 0.67 or more (0.47 where a source is drawn with a bridge); the
    eight MOSFETs covered 0.00 and would have stood 0.68 mm off their leads' pads. BenchPower's `mfg/footprint_check.py` (`cover()`, `best_shift()`).
  - Neither a limit on the misfit nor one on the distance decides; the cover does. A TO-252 (AOD409, C36220) needs 2.03 mm and `datum_shift()` would have left it, its worst pad 34 % covered; a
    TPS62913 (C5189914) only 0.08 mm aside went from 62 % to 100 %. (DroneSAR-D, 2026-12-25, computed)
  - **The check after placing must not be given the fit.** It takes the upload file, the drawing and the board, forgives nothing, and plants its faults in
    every release: each moved part put back, every part 0.5 mm off, every part turned round (`simulate()`, `blind()` in BenchPower's `mfg/release_checks.py`).
- **A pin-number fit cannot see which way a symmetric part faces.** (motor-pid rev A, 2026-10-29)
  - A screw terminal's pin row fits the same at 0 and 180; a BNC's four posts are numbered differently by JLCPCB.
  - Compare JLCPCB's outline (the box of their top silk) with our courtyard, each measured from the pads' centre, and fail when they lean opposite ways (motor-pid `scripts/check_rotations.py`, FACING).
- **Check the upload itself, not only the table.** (motor-pid rev A, 2026-10-29)
  - Lay JLCPCB's drawing where the upload CPL puts it: their origin at Mid X/Y, y up from the drill origin, turned by Rotation. Measure each of our pads from theirs.
  - This tests the generator's sign conventions along with the table. motor-pid's table stores the datum y-up (as `gen_outputs.py` applies it to the CPL), while a fit in the footprint's frame reports it y-down. A comparison without the conversion called two right entries wrong.
  - Report mechanical pads (tabs, shells, posts) apart from signal pads, each with the reason it differs. The D2PAK's tab is pad 2 in KiCad's footprint and 4 in JLCPCB's, 1.3 mm further out.
  - Paste-only apertures have no number: leave them out.
  - **A pad's angle in a .kicad_pcb file includes its part's angle.** Subtract the part's before fitting in the footprint's frame, or the oblong pads of every turned part fit nowhere: six good
    codes failed. (DroneSAR-D, 2026-12-25)
- **A seller's photograph can be a mirror image: settle a connector's polarity from two sources, one of them the maker's drawing.** One of JLCPCB's three photographs of the XT60PW-M (C98732)
  shows + and - exchanged; the maker's face view, JLCPCB's drawing and the other two agree. (DroneSAR-D, 2026-12-25)
- **"Capacitor_SMD:" does not mean "not polarised."** A skip list by library skipped the CP_Elec electrolytics. Skip by footprint name (`C_`, `R_`), not by library. (motor-pid rev A, 2026-10-29)
- **Read the maker's land pattern, not only JLCPCB's.** (motor-pid rev A, 2026-10-29)
  - MSK12C02: Shouhan's datasheet (page 1) puts the terminals 1.95 mm from the posts' line, as KiCad's footprint does; JLCPCB's drawing puts them at 2.25 mm.
  - Lay the part by its terminals and slot the posts (0.9 x 1.45 mm) to take either.
- **The preview's bodies, read back** (rev A's preview, 2026-10-29: Jason nudged RV2-RV4 and SW1-SW5).
  - The trimmers are the op-amp's "A pad fit cannot see the body": BOCHEN's 3362P also centres the body on the line of pins 1 and 3, 1.30 mm from the middle of its pins.
  - **An SMD part with locating posts is placed by its body.** JLCPCB's MSK12C02 drawing puts its terminals 0.3 mm further from the posts than Shouhan's land pattern. A datum fitted to the terminals (0.25 mm) left the body 0.3 mm short of the posts. Set the datum so their body's posts land on ours (0.55 mm). AMOD-and-RFMOD's table keeps its 0.251, which is right for its slotted footprint (see "The MSK12C02 datum depends on the footprint").
  - **Draw the actuator where it is.** The MSK12C02's knob sticks out 1.45 mm sideways from the long edge opposite the terminals. motor-pid's footprint and model had it standing up, outside the courtyard.
  - motor-pid's `check_rotations.py` takes the body from the component record (`/api/products/<code>/components`, the 3D model's outline in an SVGNODE) and lays it on our courtyard. The record is cached and fetched slowly, because easyeda answers a burst of requests with 403s.
- **Fail the release for a two-pad part with a direction until the "+" in JLCPCB's drawing, placed by the upload file, lies on our "+" pad.**
  A note is not a check. JLCPCB draws the 220 uF polymer C79111 (package name `..._L3.5-W2.8-R-RD`) with "+", bar and pad 1 on the right; KiCad's
  `CP_EIA-3528-21` has "+" on the left. The release wrote "turned 0: polarity is a mark, not a pin number" into its list for the preview and ended with "problems:
  none", with six of them backwards across 5 V and two SFP supplies. (ECP5-white-rabbit, 2026-12-24, found before the order by another session's overlay)
  - `mfg/release_checks.py` there reads the marks by itself: on the drawing's layer 12 a "+" is a level and an upright bar with one middle, a "-" a level bar alone.
    `polarity()` places them by the row and compares with pad 1 of `CP_*` and pad 2 of `D_*` and `LED_*`. No mark found, and nobody's reading in the table: it fails.
  - `positions()` compares the middle of all their pads with the middle of ours, whatever the pads are called. `planted()` turns every marked part round and moves every
    part by 0.5 mm, and the release fails if one goes unseen.
- **When JLCPCB's symbol leaves a polarised part's pins unnamed, read its drawing's silkscreen.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - The 220 uF electrolytic (C2992606) and the SMBJ12A (C19077565) have blank pin names.
  - Their land patterns carry the answer: a "+" and the chamfered corners at pad 1; a cathode band on pad 1's side.
  - Both agree with KiCad's pad 1 at a turn of 0. The rotation check had skipped the electrolytic, because it skipped
    every footprint in Capacitor_SMD (motor-pid's point, 2026-10-29). It now skips by footprint name.
- **A wrong package with the right pin order passes a pin-number fit; JLCPCB's preview showed it** (Jason, 2026-10-29:
  "AMOD-A's U1201 seems to have the wrong package in the preview").
  - The PAM8302AASCR (C113367) is an MSOP-8, the only PAM8302 JLCPCB stocks. It sat on a SOIC-8 footprint; its leads
    fell half-way between our pads.
  - `check_rotations.py` had fitted it at +270 with 0.77 mm rms and printed "ok": it reports the residual and never fails
    on it.
  - The gate (AMOD `scripts/check_overlay.py`, in the build): lay JLCPCB's drawing where the table's turn and datum put it.
    Every one of their pads' centres must lie inside our pad of the same number, or inside one of ours for a part
    numbered differently. Read custom pads' primitives: a SOT-89's tab is a primitive of pad 2.
  - Prove it fails: turned a quarter off, two SOT-23s stood 2.0 and 2.25 mm outside.
  - Two-pad parts escape it, so compare each R, C, L, LED and diode footprint's size code (0402 ...) with JLCPCB's stated
    package. 310 lines here, all agreed.
  - Compare the package name too. The MPN said only PAM8302A; the code's package field said MSOP-8.
- **The MSK12C02 datum depends on the footprint** (motor-pid's 0.55 mm, 2026-10-29, is for round post holes at Shouhan's 1.95 mm). (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - AMOD's footprint slots the posts (0.9 x 1.45 mm) where JLCPCB's drawing puts them.
  - With the datum fitted to the terminals (0.251 mm), JLCPCB's posts land at the slots' centre, and Shouhan's position
    lies inside the slots too. Keep 0.251 there.
- **A renamed copy of a footprint loses every rotation reading keyed on its name.** Rev B's "_Tight" footprints (only
  the courtyard redrawn) would have come out "never checked"; the lookup now strips the suffix. And a footprint
  whose 3D model was dropped makes the housing's collision check blind to that part. (GPiBridge rev B, 2026-11-21)
- **JLCPCB's LED drawings: the polarity mark decides, never the pad numbers.** Rev B's yellow 0402 LED (C130721)
  repeats rev A's trap (C2296): JLCPCB numbers its cathode pad 2, so a fit by pad number says 180 and would reverse it. (GPiBridge rev B, 2026-11-21)
- **Rotation corrections read on top do not cover the back.** Rev A placed nothing on the back; rev B's back parts
  are listed for the preview even where their part's top-side correction was read. (GPiBridge rev B, 2026-11-21)

## Rotation predictions and preview checks

- **Predict the corrections from JLCPCB's own drawings** (GPiBridge, 2026-10-06).
  - **A part that numbers its pins unlike KiCad gets no prediction, and it must not ship at
    KiCad's angle** (ECP5 build 33's preview: every edge SMA lay along the board edge and
    both Pmod sockets stood a quarter turn round). Pads that fit by position only -- a
    square of five SMA holes, a 2x6 grid -- say nothing about which way the body faces.
    Read the body's direction off JLCPCB's land drawing (the EasyEDA record's `png`: the
    silkscreen outline shows where the barrel or the socket goes) against KiCad's
    courtyard, put the correction in the per-part table, and make the release fail on any
    part of three or more pads that has neither a prediction nor a table entry (ECP5
    `mfg/make_fab.py` does since build 34). The edge SMA
    reads differently on CostasLink because its footprint differs: see the table under
    "Per-footprint correction".
  - **"Two pads and a tab" is not an unpolarized part.** The release refused parts of three or more pads without a prediction, but counted a TO-252 and a
    SOT-89 as two-pad parts and sent both at KiCad's angle in silence. Ask for a prediction or a table entry for every part except a named list of
    footprints that look the same after half a turn. (a private radar receiver board, 2026-12-23, found in the author's review; `mfg/make_fab.py`)
  - **Compute the preview for both sides.** The check covered the top alone; 217 of 795 placements were on the back, where the mirror makes a wrong angle
    likeliest. (the same board)
  - **Every correction lives in the file, made by the script, from a source of truth** (Jason,
    2026-10-08): never nudge or turn a part in JLCPCB's viewer. "I don't want to do that every
    time I upload the BOM and CPL", and every hand fix is lost on the next upload. A preview
    reading goes into the rotation or position table, with the screenshot's evidence, and the
    release recomputes the CPL from it.
  - **Their viewer can turn a part about its body, not its origin** (ECP5 D201, the 2835 LED):
    +180 put the cathode right, and the part then sat 0.56 mm short -- twice the 0.30 mm
    from the drawing's origin (the pads' midpoint) to the body outline's centre. Move the CPL
    point by twice that, turned with the part (`jlc_rotation.VIEWER_HALF_TURN`,
    `footprint_check.body_centre`), and draw it the same way in the computed preview.
  - **Reading the viewer:** the purple dot is JLCPCB's pin 1 of each part, and a neighbour's
    dot can sit beside a small part (U502's beside Y501). A four-pad crystal is right when the
    dot is on a pad wired to the oscillator, pin 1 or 3 of the diagonal pair; an oscillator or
    any other part, when it is on pin 1. Compute it: their pad 1 at the CPL's position and angle
    must land on our pad 1 (ECP5 `preview_check.py`, 42 parts).
  - **A footprint copied from JLCPCB's drawing is not a reading of their viewer.** ECP5's 2835
    LED used JLCPCB's own land pattern, so +0 was taken as "derived" and right; their viewer
    drew the part a half turn from that drawing and showed the cathode where our anode is
    (Jason's screenshot, 2026-10-08). Only a preview reading settles a polarized part; until
    then list it, however its footprint was made.
  - **Polarity from JLCPCB's own pin names.** Their symbol for each diode or LED names its
    pins (K, A, COM+), and their land pattern numbers its pads to match; put their
    cathode pad where the CPL puts the part, and it must land on our cathode. A pad number
    proves nothing: their 0603 LEDs call the cathode 2 (ECP5 `mfg/preview_check.py`, which
    found a 180-turned copy of D501, D309 and D602 REVERSED and the real CPL right).
  - **Jason: check the BACK in JLCPCB's preview too** (2026-10-08: "I almost forgot to check
    the back parts"). The preview opens on the top side, and the back is easy to skip. The
    back is also where the rotation rules are least proven (the bottom mirror, a board that
    stores its back pads the other way round), and the computed preview below covers only
    the top. Every `PLACEMENT_CHECKS.txt` and every response that hands Jason an upload ends
    by naming the back-side parts to look at.
  - **Compute the preview before Jason sees it** (ECP5 `mfg/preview_check.py`, build 34): put
    JLCPCB's own land drawing of every part where the upload CPL says, turned as it says,
    and compare it with the board -- each of their pads must land on one of ours, and their
    silkscreen outline (the body) must lie on the same side of the part as our courtyard.
    Pad fits alone cannot see a half turn of a symmetric pattern; the outline can. Run it
    on a release known to be wrong first, to see it fail (build 33's CPL: it flags the six
    SMAs and both Pmod sockets the preview showed). Make the build stop on it. Footprint
    checks compare footprints; only this compares placements.
  - The EasyEDA land pattern of each LCSC part (`footprint_check.py` fetches it), turned
    until its pads lie on ours *by pin number*, predicts the correction: minus that
    turn. It reproduces every top-side correction in the table above (7 footprints),
    for all 14 part numbers that use them on the Icepi, GPSDO and ECP5 boards.
  - It must be **per part, not per footprint**: JLCPCB draws the SN75160B lying down and
    the SN75161B upright, on the same SOIC-20W.
    A reading kept per footprint must not outrank the fit of the part's own code. DroneSAR-C's
    table held SOT-23-5 at 180, "sure", from 59 placements on an earlier board, so its script
    never asked the drawing. JLCPCB draws the LP5907-3.0 (C475492) lying down and the LP5907-3.3
    (C80670) upright: the 3.0 V regulator went into the upload a quarter turn off, every pad
    nearest a wrong one, and was listed as "read right in a preview already". Two outside
    reviewers of the order's files each found it by laying the drawings down. The release now
    compares the correction it will use with the fit of every code of three pads or more, and
    stops (`laid_down()` in DroneSAR's `mfg/make_release.py`, 2026-12-24; not ordered yet).
  - For two-pad polarized parts, use the **polarity mark** in their drawing, not the pad
    numbers. JLCPCB's KT-0805 LEDs call the cathode pad 2, and their AOTA inductor has
    its dot at pad 2 where Raspberry Pi's has it at pad 1.
  - On the bottom side it was untested until ECP5 build 34 (below). ECP5-2ADC-2DAC stores
    its bottom SOT-23-5s mirrored left-right, while the Icepi parts behind `BOTTOM_FLIP`
    are mirrored top-bottom. Look hardest at those in the preview.
  - **A part that sits only on the back, a quarter turn from KiCad's drawing: predict 180 less the fitted turn, not the turn plus 180.** The two agree at 0 and 180, so ECP5-2ADC-2DAC's rule passed on every part until the
    first "-BL" SOT-23-6 on a back: half a turn round, ground and supply of a protection array swapped. A second script that lays JLCPCB's drawing on the finished placement file pad by pad found it, sharing none of the
    rule. When a rule is a formula, test it at all four turns. (a private radar receiver board, 2026-12-29; its cure agrees with this file's table, not yet with a preview)
  - **A generated board may store its bottom side the other way round** (ECP5,
    2026-10-06). KiCad's own flip mirrors a footprint's pads top-to-bottom; ECP5's writer
    mirrors them left-to-right, which is a top-bottom mirror turned half way round, so the
    same physical placement carries a stored angle 180 from KiCad's, and `BOTTOM_FLIP` must
    see angle + 180 first (`jlc_rotation.BOTTOM_STORED_X_MIRRORED`, with
    `verify_bottom_convention` reading the file so the flag cannot go stale). Every bottom
    rotation in ECP5's earlier CPLs was 180 out. Two checks agree with the fix: a part placed
    on both sides (the BAV99) predicts the same correction from its bottom-side fit (turn +
    180) as from its top-side fit, and EasyEDA-sourced footprints on the bottom (the magnetics,
    the microSD) predict 0, as they must. **Confirmed in a preview:** Jason checked the back
    of ECP5 build 34 in JLCPCB's viewer on 2026-10-08 and every part was right (the three
    SOT-23-5 regulators, the two BAV99s, the magnetics, the microSD and the 0402/0603
    passives under the BGA).
  - ECP5's `make_fab.py` does the prediction in the build: `FOOTPRINT_CHECK.txt`'s fit becomes
    the CPL's rotation where nobody has read the part, `PLACEMENT_CHECKS.txt` lists every
    predicted part, and a cross-check prints the prediction beside each correction somebody has
    read (7 of 7 agree on ECP5: SOT-23-5, TSOP-II-54, SOIC-8 5.3 mm, VSSOP-8).
  - **Polarity marks without rasterising:** the EasyEDA API's footprint record carries a `png`
    URL (`image.easyeda.com/component_pngs/...`, protocol-relative) of the drawing with its
    +/− marks; fetch it and look. ECP5's five KiCad-library LED and SOD-123 codes all draw
    the cathode on the left at 0, where KiCad's pad 1 is: correction 0 by mark, listed as
    predicted.
  - Put predictions in the CPL, marked "predicted", and still list them in
    `PLACEMENT_CHECKS.txt`.
  - **Confirmed:** all eleven of GPiBridge's predictions (12 placements, including the
    SN75160B's 270 beside the SN75161B's 0 on one footprint, and the LEDs and inductor
    read by polarity mark) were right in its preview (2026-10-06).
- **Preview checkerboards.** JLCPCB's preview shows an "unknown part" checkerboard where
  their library has no drawing, so those rotations cannot be read there. The Lorenz RGB
  LED went in right from the plain CPL; say so in the notes (Lorenz P8, P9, MANUFACTURING).
  - **Where the assembler has no drawing and a turned part still powers up, say its pin 1 in the assembly remark, written from the BOM.**
    Eight 12-ball, 0.4 mm DSBGA switches (TS5USBC402, C2872261) have no drawing at JLCPCB as of 2026-12: nothing before the order can
    compare their rotation, and turned they leave every port's power working and its data dead. The release script writes "ball A1 at
    the silkscreen dot; please X-ray these" with their references into the remark, fails if the part has left the BOM, and names them
    as the first thing to look at in the preview. The same line carries the polarity dot of three coils whose 180 degrees rest on one
    reading of JLCPCB's drawing. (BenchPower `mfg/make_release.py`, second review, 2026-12-24; not yet seen in a preview)
  - **"Footprints and models of Cxxxx will be completed after the order paid" means that the dot of that part proves nothing.** The preview shows
    a placeholder, and the build takes a day more. A land pattern in the parts library, which our footprint check reads, does not mean that assembly has
    one: the TDK balun C531385 passed our check and still got this notice. Say its pin 1 in the assembly remark, in the frame of the whole panel, and look again at the
    placement file that comes after the payment (Confirm Parts Placement: Yes). (RabbitEars, 2026-12-24, Jason's screenshot)
- **A footprint's rotation reading is not a part's: simulate every part with JLCPCB's own drawing** (same day). Rev
  B's release used the SOT-23-5 footprint's 180-degree correction, read on another board's parts. One regulator
  there (TPS7A2018, C963430) is drawn by JLCPCB as a TSOT-23-5 a quarter turn from KiCad's, so its pin 3 would have
  landed 2.1 mm off. This is DroneChirp's C186700 case again. Rev A's release had the check that catches it, and
  rev B's first release builder left it out (CostasLink-FMC rev B, 2026-12-08):
  - fetch each code's EasyEDA land pattern and fit it to the footprint by pin number;
  - place it as the CPL says on both sides, and fail on any pad that misses;
  - read each code's JLCPCB description back against the value, maker's number and package.

  A release builder written fresh for a new board must carry the old one's checks, not only its output files.
  - The same C963430 again: a second board's package table said 180, the part's drawing says 270. Key a turn on the code, never on the package. (DroneSAR-D, 2026-12-25)
- **Lay JLCPCB's drawing of every chip down by the numbers of the upload file and compare pin for pin; a correction kept per package is not enough.** The table's 180 degrees for
  SOT-23-5, read twice in previews, was right for a regulator and a quarter turn wrong for an EEPROM in the same package, whose drawing is turned. Every board would have
  come with a dead EEPROM. The simulation (HertzToHeart's `simulate`, ported) stopped the release. (RabbitEars, 2026-12-24.)
