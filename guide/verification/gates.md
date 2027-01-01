# The gates every build runs

The checks no board ships without, then the numbered list of gates. Other topics cite these gates by number.

**Go through this list gate by gate for each board, in a page of the board's own repository: which script asks it here, or why it does not apply.** Reading it once is not that.
DroneSAR-D had been held against 53 rules from its parts' data sheets, passed every check its author had thought of, and hung its FPGA's core supply on 0.13 mm of inner copper. Gate 35 asks
exactly this, and `guide/power/power.md` had named it the evening before the layout began; a reviewer found it a day later. The page took half an hour and turned up four gates that nobody had asked
(11, 16, 20, 35). (DroneSAR-D, `digitizer/docs/GATES.md`, 2026-12-25)

## Checks no board ships without

ECP5-2ADC-2DAC rev A went to JLCPCB with **its USB programming port dead**, after the author's pin audit and five
LLM reviews in two rounds had all passed it. The FT2232H's VPHY and VPLL got 1.8 V where its data sheet says
3.0-3.6 V, and its D+ and D- were swapped. With no JTAG and no UART, nothing on the board could be tested until it
was reworked by hand. Both faults were plain in the netlist against the data sheet's pin table. Both checks below
are **scripts that fail the build**, run on every build (gate 2, below), and every review brief asks the
reviewers to redo them from the data sheets (ECP5-2ADC-2DAC, 2026-11-16):

1. **Every power pin of every IC, by voltage.** For each IC, transcribe the data sheet's pin table into a table:
   pin number, the data sheet's pin name, the voltage range it needs, and the data sheet's line quoted. That means
   every VCC, VDD, VIO, VCORE, VPHY, VPLL, AVDD, DVDD, VREF and bias pin; every regulator input and output; every
   pin an internal regulator feeds. The script reads the netlist, finds the rail on each pin, and fails unless the
   rail's nominal voltage, with its tolerance, is inside the range. A pin missing from the table fails as well. (ECP5-2ADC-2DAC, 2026-11-16)
2. **Every pair's polarity, connector to chip.** This covers USB D+/D-, LVDS and TMDS P/N, Ethernet MDI+/-, CAN
   H/L, RS-485 A/B and every clock pair. Walk each line from the connector's pin to the chip's pin, by pin
   function, through every part in its path. For ESD arrays with pass-through pin pairs (USBLC6-2: I/O1 is pins 1
   and 6, I/O2 is pins 3 and 4), series resistors, common-mode chokes, level shifters and analog switches, follow
   the data sheet's internal pairing. Assert that the connector's + arrives at the chip's +. Where an FPGA pin can
   take either line, print which way round it landed. (ECP5-2ADC-2DAC, 2026-11-16)
3. **Every connector that follows a standard, against the standard's drawing, from the placed pads.** This covers
   Pmod, SYZYGY, HDMI, USB-C, JTAG and any vendor header. For each one, check where pin 1 is, which end power and
   ground take, and the row order, as seen in the standard's own figure (its viewpoint stated), computed from the pad
   coordinates and the footprint's rotation. The first whole-tree audit (2026-11-16, `tools/pin_audit/`) found
   ECP5-2ADC-2DAC's Pmod sockets, and the IcepiZero Pmod adapter they were copied from, mirrored end to end against
   the Pmod spec's figure 5. A bought Pmod plugged in normally meets +3V3 on its IO1. The netlist was right, the
   drawing was wrong, and neither of the first two checks can see that. **Dual-row and right-angle headers:**
   `guide/mechanical/mechanical.md`, "Dual-row and right-angle headers", sets out how to work through their geometry, in ten steps.
4. **Every footprint against the part that will stand on it, and none passed over.** The ordered code's land pattern from JLCPCB is laid on the pads
   (`footprint_check.py`). A part without one (sent in, hand-fitted, a code they have no drawing of) gets its own terminals from the maker's outline drawing instead.
   The build fails on a footprint that has had neither, and names it: `tools/lands/check_lands.py`. Two boards carried an oscillator whose pads were turned by 90 degrees, its two
   control pads under 59 % of their contacts. Fifteen releases of the first had printed "? cannot fetch footprint" for that part and passed; DRC and the pin audit
   cannot see it, for the numbers, centres and nets were all right, and its earlier reviews had not. Name, pitch and pin count can agree as well: a library LQFN-12 of 2 x 2 mm has
   4, 2, 4 and 2 pins on its sides and the part had 3 on each. Lay the feet of the maker's package drawing over the lands and ask for overlap, pin by pin (a private radio project, 2026-12-30). Run it on the footprint when it is drawn or copied, and on the board in every release.
   (ECP5-white-rabbit and CostasLink-FMC, 2026-12-26; found by a reader, before an order)
  Look in KiCad's library under the package code first; then measure the file against the maker's drawing by script, the direction of the numbering
  included. Of 51 errors planted in 13 land patterns such a script found all. (a private radio project, 2026-12-30)

**Parts that are not fitted are checked both ways.** Jason (2026-11-16): "The checker script should not completely
ignore do-not-fit parts, but instead should check the situation in cases where they are and are not fitted."
- **How:** check the board as built, with every DNP part off. Then check it again with each DNP part fitted on its
  own, and with any combination meant to go on together.
- **Why:** an option that is harmless today gets fitted later by someone who trusts the schematic.
  - GPSDO-PYNQ-Z2's 13 BAV99 input clamps are DNP. The symbol draws a common-anode pair where the part is a series
    pair, so a fitted clamp is two forward diodes across +3V3_A.
  - SyzygyRadioBoard's L1 (DNI) would short the PLL's VP to ground through L2.

- **Tool:** `tools/pin_audit/pin_audit.py` does this. It also fails a diode path that conducts from one rail to
  another, a diode symbol whose A/K pins disagree with the part's data sheet, and two rails of different voltage
  tied through a bead, an inductor or a resistor of 10 ohm or less.

**A schematic note, a generator comment or "verified" in a review brief is not evidence.** The ECP5's schematic
printed the mistake as a fact ("VREGOUT: internal 1.8 V, feeds VCORE x3, VPLL, VPHY"). Its brief told the reviewers
that "every IC's pin numbering" had been checked, which covered pin numbers, not voltages or polarity. One reviewer
restated the note as checked. A claim of "checked" names the script and its output file. (ECP5-2ADC-2DAC, 2026-11-16)

- **DRC.**
  - At least as strict as JLCPCB's rules for the chosen stackup, at every severity, 0
    errors, with schematic parity.
  - Fill the zones and save them first.
  - **Also before the router, on the copper your script lays itself.** An autorouter obeys its keep-outs; a planned fan-out does not. Vias of
    two op amps' fan-outs stood on an RF line, and only the check after an 18-minute route showed the shorts. The same check on the
    planned board takes a minute. (BenchRF, 2026-12-23)
  - Count unconnected items yourself: GPSDO printed a false "UNROUTED" caption while
    DRC said 0.

## The numbered gates, 1 to 33

Before calling a schematic, PCB or release done. Gates 1 to 21 and 23 are for every board; 22 and 24 to 32
apply when the board has RF lines, and 33 when it has accurate analog nets. Gates added since then have no
numbers: they follow under "Gates added on DroneChirp".

1. ERC clean (the warnings understood), with the netlist exported. A build step may accept a known warning only by name
   and number: "one for each of the 23 parts whose footprint is not drawn yet", so that a 24th stops the build. (a private
   radio project, 2026-12-30)
2. Every symbol pin checked against the datasheet figure, and **these two checks run as scripts that fail the build**
   ("Checks no board ships without", at the top of this page; ECP5-2ADC-2DAC rev A failed both and lost its USB port):
   - **2a. Power pins, by voltage.** Each IC gets a table transcribed from its data sheet's pin table: pin, name,
     the voltage range it needs, and the line quoted. Every power, reference, core, PHY, PLL and analog-supply pin
     is in it, along with what each internal regulator's output may feed. The script checks each pin's rail from
     the netlist against its range. A missing pin fails, and so does a rail outside the range. Print the table in
     the release log.
   - **2b. Pair polarity, by pin function, connector to chip,** through every in-line part by its data sheet's
     internal pairing (ESD arrays' pass-through pins, resistors, chokes, shifters). Every + reaches a +. Print
     each pair's path.
   - **2c. Pin numbers by function, not by memory or variable name**, for every pin the generator names by
     number: `u.pin("8")` must be read against the data sheet's table ("8 DP"). The ECP5's generator wrote
     `dmp, dpp = u.pin("8"), u.pin("7")`, and pin 7 is DM.
   - **2d. Standard connectors against the standard's drawing** (the top block's third check): pin 1's place, the
     power and ground end, and the row order, computed from the placed pads and compared with the standard's figure.
3. A path trace of every signal, power rail, clock and strap.
4. No overlaps on schematic sheets, checked in code, by `pdftotext -bbox` on the
   exported PDF, and by eye on the PDF.
5. DRC at least as strict as the fab's: 0 errors and 0 unconnected, on the shipped file,
   with its zones filled.
6. Pads where KiCad puts them; connectors pointing out in the 3D render; every part with
   a 3D model.
7. Silkscreen:
   - no overlaps;
   - every label inside its box;
   - text at least 0.8 mm high and lines at least 0.15 mm wide;
   - nothing printed off the board;
   - every jumper's label beside it, every part and its label in the same box.
8. Parts:
   - every SMD part with an LCSC code;
   - every code's description matching its value and package;
   - every ordered land pattern fitting the board (no HOLE), and no footprint that nothing has compared
     (check 4 at the top of this page);
   - stock and price fetched with a timestamp.
9. CPL native plus JLC-corrected, with `PLACEMENT_CHECKS.txt`.
10. The revision and date on the silkscreen match the source of truth. Read them off the board file, every text
    with "rev X" or a date in it: a board grown out of the last revision's file keeps its letter. CostasLink-FMC's rev C said "rev B" on its back for days while a step
    renewed the date beside it (2026-12-29); its `tools/marks_check.py` asks now, with two planted faults. A release is
    stamped DRAFT until the date is a real date. **The printed date is not older than git's last change of the board file**
    (`git log -1 --format=%cs -- BOARD`): two boards said the 24th and had been changed on the 26th. (DroneSAR, 2026-12-26)
11. Every rail's width measured by net from the shipped file against the rule.
12. `hand_solder_bom.csv` empty.
13. From the netlist (Rosenberg, §4): no one-pin nets but test pads; the list of power
    nets read for aliases; every inductive load with its freewheel path; every
    high-current input fused; every polarized part's orientation listed for the
    preview.
14. The design equations asserted against the netlist's values (`guide/schematic/`, "Values").
15. Fiducials and layer markers present; paste openings on exactly the pads that need
    them (Rosenberg, §5).
    - **Two questions in one row get one answer.** BenchPower's table of gates answered this row with its 3809 paste openings, all right, and never said that the board
      had no fiducial. Answer each half by its own number: "7 fiducials; 3809 openings". (2026-12-26)
    - **Count the copper dots, not the mask openings.** CostasLink-FMC had six openings of 3 mm with a silkscreen dot in each and no copper, in two releases, while its generator and its
      order notes said copper: one step on a routed board had moved the circles to another layer. A camera finds nothing there. The gate asks for a 1 mm netless circle on the copper, the
      opening round it and no ink in it (`tools/marks_check.py`, with planted faults). Of the other boards here with drawn fiducials, none had it. (2026-12-26, found by a hint from another board's review)
16. Copper balance (each layer's copper fraction, by quadrant) and current capacity:
    each high-current net's narrowest track against its current (IPC-2221, `guide/power/`) and
    its drop at full current, ground return included.
17. **The upload-readiness pass** (ECP5 P31: "is there anything that might block a
    successful run if I uploaded the board now?"), read from the release, not from
    memory: DRC and ERC counts with every warning named and placed (a zone's
    `connection_width` warning reports the zone's anchor, not the neck: shrink each
    filled polygon until it splits to find it); BOM lines against CPL rows (no
    designator in one and not the other, no duplicate code); stock against the need
    for the order with the fetch time; the hand-solder list empty; the gerber job's
    stack-up and the drill header; `git grep` for absolute paths; every capacitor's
    dielectric read off its part number (C0G where it sets a frequency or sits in the
    signal path); the dissipation of every regulator at the worst load (the ECP5's
    ADC LDO: 1.7 V x 0.2 A in a SOT-23-5 at 187 °C/W is +64 °C); a fuse on every input;
    fiducials, layer markers and the order-number marker present.
18. **Every silkscreen text against the unit and region boxes**, from the written board
    with KiCad's own text boxes, and every designator nearer its own part than any other
    (`guide/silkscreen/`; GPSDO `pcb/check_unit_labels.py`).
19. **Every clock net's routed length and via count against the previous revision** (`guide/routing/`).
20. **Every net class binds the nets it was written for**, counted from the netlist (KiCad
    writes each net's class into it).  CostasLink's `/^RF_/` and `/^LO_/` matched none of
    `Net-(U101-RF_IN)` or `/Receiver and Costas loop/LO_RX_P`, and its CPWG gap fell to the
    pour's 0.2 mm without a warning.  Bind generated designs' classes by exact name from the
    generator's own list of the nets.  Again on a private radar receiver board (2026-12-23): `USB_DP` where
    KiCad had `Net-(U502-DP)`; the skew rule passed for having nothing to judge.
    And on GPiBridge, whose `/USB_D[PM+-]$/` and bus pattern left two classes empty on two built boards and two drawn ones
    (2026-12-26). Its `tools/net_check.py` now asks each supply, bus line and USB net for its class by what is on the net, with an emptied class planted.
21. **Every exposed pad's and tab's via count against its datasheet's land pattern**, the
    small ones too (CostasLink build 17: 2 × 2 where the ADL5380 draws 3 × 3, none in the
    LNA's paddle or the SOT-89 tabs).  Again on a private radar receiver board (2026-12-23), six
    chips: a SOT-89's tab is in KiCad a primitive of a custom pad, and a paddle can be 0.7 mm wide.
    Name the chips and the least count in the check; a rule "every pad over 0.9 mm" missed them.
22. **Every RF launch measured in the plotted gerbers** (`guide/rf/`, "The stock SMA footprint"): at
    each through-hole RF pin, no pad flash on the inner layers, the planes the solved antipad
    off the barrel on every inner and back layer, the top pour the solved clearance off the
    pad, no track of another net inside the connector's legs on any layer, and the distances
    printed by name in the release log (CostasLink `tools/launch_check.py`).  Not the board's
    settings, not DRC: the copper.
23. **Every PDF and image fills its page** (`guide/build-system/`, "Every page fits what is on it"). Check
    schematic sheets, assembly drawings and plots: the drawing is centred, about half an inch
    from the paper's tighter edges, and nothing is off the page. Use `fit_pdf.py check` and a
    render of every page.
24. **Every RF net's routed length against the shortest tree through its pads** (`guide/routing/cleanup-and-checks.md`, "And every
    RF net's length"): no RF net, monitor taps included, over 1.5x its tree and 10 mm extra.
    CostasLink `tools/detour_check.py`; rev A's LO TX MON tap was 9.4x, 25.7 dB low on the bench.
25. **Every RF path simulated as laid out** (`guide/simulation/circuit-and-system.md`, "Simulate the circuit the copper makes").
    - **Which paths:** jack to pin, pin to pin and pin to jack, extracted from the written board. Each is compared with the vendor's circuit placed at the pins.
    - **Pass:** within 1 dB of it across the band ±20 %, and no 3 dB dip or peak that it lacks. Print the range over the parasitics' sweep.
    - **The power side in the same run:**
      - each RF supply pin's impedance against the reference circuit's;
      - each choke's cold end;
      - each bead-capacitor resonance and its damping;
      - each plane island's modes in the band;
      - the coupling between chains through the rails, in dB.
    - **Rev A:** none of this was done, and its receive chain lost 30 dB at 5.8 GHz (REVB 8, 10).
26. **Every RF matching, shunt, bypass and bias part's track to the pad it serves**, measured on the written board.
    - **Limits:** matching parts under λ/50 at the top frequency (0.5 mm at 5.8 GHz); bypass and bias parts under 1 mm.
    - **No RF part on a branch of the line.**
    - **Print every T-junction on every RF net,** with its branch length and what hangs on it. Rev A's 0.5 pF match was 4.0 mm away, on a 1.8 mm branch.
27. **Every RF shunt part's and RF bypass capacitor's ground:** a via in, or touching, its ground pad (centre within 0.3 mm of the pad's edge), to the plane directly under it.
    - **Every RF IC's ground pins** joined solidly to its exposed pad and the pour.
    - **The exposed pad's vias:** at least the count gate 21 asks for.
28. **Every bias choke and every ferrite into an RF rail:**
    - an RF bypass on its cold pad, within 1 mm, via in pad;
    - no plane via ahead of that capacitor;
    - its SRF against the band, written in the design notes.

    Rev A: all three ADL5611 chokes went to a plane via with no capacitor within 5.4-13.6 mm (`bringup/layout/layout_survey.py`).
29. **Every supply plane island: which RF chains it serves.**
    - **Fail:** two chains on one island, or a transmitter's output stage and a receiver's input, without a filter between them.
    - **Under every relief window:** ground.
    - **Its cavity modes in the band:** listed.
30. **Stitching measured on the filled pours.**
    - **Within 10 mm of any RF net, and along every pour's edge:** ground vias no more than λ/10 apart, so no pour point more than λ/14 from one (1.8 mm at 5.8 GHz in FR4). This fails the board.
    - **Reported, not failed:** pour there more than λ/20 from a via (1.25 mm), the goal.
    - **Elsewhere:** no point more than λ/6 (4 mm).
    - The limit was λ/20 until 2026-12-22, and no board is known to have met it ("Stitch the pours", `guide/rf/lines-launches-and-layout.md`).
    - Rev A: 8.6 mm near the receive chain, 20.7 mm elsewhere.
31. **The isolation budget:** each transmitter-to-receiver path estimated in dB, written beside the receiver's dynamic range and its attenuator's range, and measured at bring-up (`guide/bringup/`).
32. **Every RF line segment measured on the filled board**, segment by segment:
    - its width against the class's;
    - its gap to the pour against the CPWG's, within 0.02 mm;
    - ground on the next layer under at least 95 % of it, outside the designed voids;
    - fence vias at least 1.5 per mm on any run over 2 mm;
    - which plane lies under the voids.

    Rev A (`bringup/layout/layout_survey.py`):
    - **Width, gap and ground:** right everywhere (0.29 mm, the gap 0.25 mm, ground under 100 %).
    - **Fence:** short. 0.9-1.0 vias per mm on its longer runs, where the generator skipped spots, and none within 1.6 mm along RX MON's 5.8 mm tap.
    - **What cost the dB:** gates 25-31.
33. **Every accurate analog net** (named in the design notes, `guide/analog/`), measured on the filled board as gate 32 measures the RF lines:
    - ground on the next layer under at least 95 % of each segment, and under each of its parts' pads;
    - print every stretch over a supply, with the supply's name and the length.

    First run 2026-12-26 on DroneSAR's head (`tools/rf_gates.py`): 72 runs, none under 95 %, once the plane's opening round a line's own plated pins was left out; with
    it, four good lines read 90 to 92 %.
34. **The plotted copper laid over the copper that was simulated**, all layers, whole board. Read the gerbers with a small parser of your own
    (flashes, strokes, regions), read the board file with the field solver's reader, subtract both ways, forgive 20 um: target 0 places. Only
    fiducials, copper lettering and unplated holes are excused, each by its place. The first run found the solver drawing no pad on inner layers for vias that
    keep theirs: right for the board the solver came from, wrong for this one. It replaces measuring each launch by hand (gate 22) and takes 50 s. (a private radar receiver board, 2026-12-23)
    **A board without field solves asks it as the fab's needles do:** join each layer's plotted copper through the plated holes and hold every pad's net against the circuit's own netlist, with neither KiCad
    nor the board file in between; then once more with every layer 0.05 mm smaller, which is gate 35. The same reading gives the mask's dams, rings, paste and copper balance.
    BenchPower's `tools/plotted.py` does it for 3579 pads in 45 s and carries 17 planted faults; its first run found a mask dam that DRC passes and one review had named only in passing. (BenchPower, 2026-12-26)
35. **Open every copper neck under 0.1 mm and join the nets again.** KiCad's connection_width warning does not say whether it matters: most such
    necks close a ring whose other side holds. Erode the fills by half the width, rebuild the connections with tracks, vias and pads, and
    list any net that falls apart (target 0). Run it once at 0.5 mm as well, to see it fail. (a private radar receiver board, 2026-12-23)
36. **Every pad on an RF net as a capacitor:** its area as a plate over the next ground below, less the same length of line; at most 0.05 pF over
    at 6 GHz, or an entry with its reason. And whole ground on the layer beneath under every opening made in the first ground on purpose. A plate's figure is 1.3 to
    1.5 times too low (edges), so this gate finds a wrong pad and does not say how it behaves. First run 2026-12-28 on DroneSAR's head (`tools/rf_gates.py`): the
    rule "open the ground under a part in the line" had been kept for all 26 parts in 0402 that had taught it, and asked of nothing else. A harmonic
    filter's lands (0.48 pF, 8 dB of return loss at the amplifier) and a dummy load (3 dB) had passed the board's 21 gates and every review. **Ask a rule of every pad the physics
    applies to, not of the package it was learned on.**

## After a change that should change nothing

- **Prove that a redrawn schematic is the same circuit, and that the fab files draw the same board.** Twelve sheets were drawn anew on a finished design, two on a design whose
  order was already uploaded. (Hertz to Heart and GPiBridge, 2026-12-29)
  - The circuit: compare parts (value, footprint, order code) and nets **as groups of pins**, from both netlists. KiCad's automatic names change when a symbol is split into units or
    a pin's name is drawn otherwise, so a comparison by name reports faults that are none. `HertzToHeart/tools/netlist_diff.py HEAD`.
  - The copper: every gerber's text changes (net names, dates, aperture numbers), so a file comparison says only "different". `HertzToHeart/tools/gerber_diff.py OLD NEW` counts lines,
    flashes, regions and holes with their apertures' shapes: 15 files, 0 features. BOM and placement file must be the same byte for byte.
  - **While an order waits for payment, work in a clone** and copy back only the sheets, generators and documents. Check the uploaded files' and the boards' sha256 before and after.
  - Two revisions that share a generator: compare the old revision's sheets **as the generator writes them**, from a checkout of the last commit and from the tree. The committed files
    went through `kicad-cli sch upgrade` and differ in their first line.
- **With a new option switched off every earlier result is the same, byte for byte: run them all and compare.** A radio's program got three options,
  delivered off. The result files of all 91 earlier scenarios and of 2,153 runs of the sweeps were the same bytes afterwards, which says more than
  "all tests pass". Fix the order inside each file first. One repeated sweep had another digest with every number the same, because the program wrote
  its groups in the order of a Python set of words, which changes from one start to the next ([the same trap in a
  generator](../build-system/generators-and-build.md#determinism)). (a private radio project, 2026-12-31; simulated; Python 3.14)
  **Run the old program twice first.** With the same chance numbers two runs of it gave the same 63,325 bursts, byte for byte. Only then did "no
  difference" to the new one mean something. A digest of everything that is handed to the radio costs ten lines. (a private radio project, 2026-12-31;
  simulated)

## Gates added on DroneChirp

- **Never loosen a firmware test's bound to make it pass.** Find what moved, and plant each test's fault to show it
  still fails. On the ECP5, a new I2C chip pushed a USB-current test 7 mA over its bound. The cause was the host
  simulator's bus model: it charged every I2C transaction 3 main-loop passes (about 0.5 ms on the real bus), which
  aged the limiter's readings. Fixing the simulator's timing restored the original bound, and a replay showed the
  limiter's decisions byte-identical. (DroneChirp, 2026-11-26)
  Find out who lost what before moving a limit: three lost packets of twelve were blamed on an option, and a trace of the air showed three collisions
  with another sender, the same with the option off. (a private radio project, 2026-12-30; simulated)
- **The placement gate on the planned copper, before any routing campaign:** `pcb_check --placement` at 0 items, with
  the walled nets trial-routed alone. It found a pad join at full width beside a regulator pin, and parts lying across
  attenuator pins. (DroneChirp, 2026-11-26)
- **The reference under every inner-layer RF line** (`launch_check --in2`): ground under the line and beside it along
  its whole length. Only the line's own vias, its own antipads and its pair partner's are exempt. (DroneChirp, 2026-11-26)
- **Ground vias at fast vias** (`--return-vias`), plus a check after the final fill: every fast via has a ground via
  within 1.0 mm that joins each ground fill it passes ("GND VIA UNJOINED", target 0). Sample the filled copper; don't
  infer from geometry (`guide/kicad/`). (DroneChirp, 2026-11-26)
- **Antipad counts per build:** the holes shrunk below the target (for information), and the holes that would need to go
  below the floor (target 0). (DroneChirp, 2026-11-26)
- **DC drop on the extracted copper,** after checking that the model's copper islands match KiCad's for every rail
  net. Then each rail's drop against its limit, and IPC-2152 twice (DroneChirp, 2026-11-26):
  - at operating current (a 10 C rise);
  - at the current limiter's maximum (a 40 C rise, `guide/power/`).
- **Pair skew by delay,** on every pair, including the sums through series parts. (DroneChirp, 2026-11-26)
- **The two boards' shared files and harness** (`tools/parity_check.py`; `guide/build-system/`, "Sibling boards and revisions"). (DroneChirp, 2026-11-26)

## Gates that had never run

Found while auditing the pod against this guide (then `CLAUDE_PCB.md`). Each was a check the documents cited and nobody could have run. (DroneChirp-TXR, 2026-12-01)

- **A gate carried over from another project must be run once here before anyone cites it.**
  `tools/label_check.py` came with CostasLink's tools and imported a `gen/label_rows.py` that neither DroneChirp
  repository ever had. It failed on its first line for a week while the RF jacks' labels were the owner's first
  silkscreen priority. Run every gate in `tools/` at each release, and delete or rewrite one that cannot run. (DroneChirp-TXR, 2026-12-01)
- **A gate's default input is the released board.** `sim/pair_skew.py --gate` with no `--board` measured a scratch
  copy from six days and two release candidates earlier, and failed 17 of 27 rows. The release script passed
  `--board`, so the gate was sound and the bare command lied. (DroneChirp-TXR, 2026-12-01)
- **A report kept in git is evidence only for the board it was made from.** `mech/check_cover.txt` said 820 parts
  on a board of 824: it was the previous candidate's. Regenerate every such report at release, and print in it the
  board's md5 or part count so a stale one shows. (DroneChirp-TXR, 2026-12-01)
- **A gate that reads a simulation's load table must read the right revision's.** RC3's `sim/pi/cases_pod.py`
  gives each heater group its own current (a dict) when `DRONECHIRP_REV=rc3` is set. The via rule took the dict as
  one number and crashed. Without the variable it ran on RC2.1's loads instead, and nobody noticed. (DroneChirp-TXR)
- **A test that wires parts into the model must use references no real part will take, and every gate must be in
  the one release run.** The rules' fault tests wired in a "U900"; the comparators then became U900 to U908, and all
  twelve cases failed on the clash for a day, unseen, because the release script did not run the build. A gate nobody
  runs is not a gate. (CostasLink-FMC, 2026-11-26)
- **A test that passes when its subject is missing is no test.** "Dummy process stopped: ok" was printed because the process id was empty. Print what the test found before it acts.
  (ECP5-white-rabbit, 2026-12-24.)
