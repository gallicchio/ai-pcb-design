# RF lines, launches, ground and layout

## Reference layouts and RF lines

Written for boards to come, from the vendors' reference designs, Rosenberg, and the
SyzygyRadioDrivers field-solver study. Rules that name a board and a date have since
been filed beside them (CostasLink rev A, 2026-10-29; CostasLink-FMC and DroneChirp,
2026-11-26).

- **Copy the radio vendor's reference layout exactly**, as GPiBridge copied the RP2350's
  regulator: the same kind of stack-up, the same 50 Ω line, the matching network beside
  the chip, the ground vias under and round it.
- **Lines:** grounded coplanar waveguide (CPWG) on L1 over a solid L2, a fence of ground
  vias on both sides at no more than λ/10 in the dielectric (1-1.5 mm in practice below
  6 GHz), the gap constant, no right-angle corners at multi-GHz (mitre or curve them).
  Match pad widths to the line, or void the plane under wide pads (U.FL, SMA, 0603). At
  one SMA launch, SyzygyRadioDrivers measured 70 % of the power reflected and got back
  to 20 % with four changes that cost nothing to fabricate.

**Numbers worth carrying** (0.2104 mm of 7628 to In1; JLCPCB's mask)

- **The 0.29 mm / 0.25 mm CPWG is 52.9 ohm as built,** not the closed form's 50. Effective permittivity is 3.15 on the
  outer layers (3.00-3.30 by width) and 4.40 for In2 stripline. (DroneChirp, 2026-11-26)
- **Pad capacitance to the plane:** 0.102 pF per 0402 pad (0.54 × 0.64 mm), 0.222 pF per 0603 pad: openEMS, In1
  0.21 mm below, the ground pour 0.25 mm off, mask on. That was 1.36-1.47 times the
  assumed values, and it pulled a 5 Gb/s stub section's stop-band resonances from 10.7 to about 10 GHz.
  Use these. The 0.075-0.08 pF quoted elsewhere is a parallel plate times 1.2, which leaves out the pour beside
  the pad. (DroneChirp, 2026-11-26)
- **Open stubs lose about 0.2 dB more at the band top than a lossless circuit model says** (an effective tan d of
  0.018). Put that loss into every post-layout model. (DroneChirp, 2026-11-26)
- **A tile's RF rules belong in the generator, not in each tile.**  A wire of one width (0.29 mm on JLC04161H-7628)
  is a 50 ohm CPWG line: the generator gives it an "RF" net class (0.25 mm clearance), pours L1 ground round it at
  0.25 mm, fences it with ground vias (0.845 mm off its centre, every 1.0 mm, wherever a via fits clear of pads,
  tracks and other vias), and voids L2-L4 within 2.2 mm of every RF jack's centre pin (rule areas with fills
  forbidden).  The tile only says `t.rf(net, pts)`. (RF-MOD and the Icepi Pmod adapter, 2026-10-25)
- **A 50 ohm line may leave its tile, but its ground must go with it.**  R10's second output runs 1.25 mm below the
  tile, in the margin, because the slide switch fills the tile's bottom edge.  Outside the tile's top pour it was a
  microstrip (about 58 ohm on JLC04161H-7628); a tongue of pour that follows it (`Tile.pour_below`) makes it coplanar
  again.  Keep it 1.25 mm below the frame: KiCad's box for 0.9 mm text is 1.68 mm tall, and the jack's name sits there. (AMOD and RF-MOD, 2026-10-28)
- **Narrow a fine-pitch RF part's pads rather than the RF class.**  JLCPCB's land pattern for the 1608 coupler leaves
  0.2 mm between 0.35 mm pads, under the RF class's 0.25 mm.  The part's terminals are 0.25 wide; 0.29 mm pads clear
  the class and still cover them.  Say so in the footprint's description and the DOA list. (AMOD and RF-MOD, 2026-10-28)
- **Field-solve the line formulas before trusting them,** with the fab's real mask thickness. The closed-form CPWG
  was 8-9 % low in Z and 4-7 % high in eeff on JLCPCB's 6-layer stack, so the 50 ohm lines are about 53 ohm as
  built. That's harmless in itself, but a model calibrated with 50 um of mask in the gaps (JLCPCB's is 30 um) made
  electrical lengths 3.5 % long. Correct the formulas to the solves in one shared module. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **When a shared line formula is corrected, check every script that imports it.** A correction meant for the as-built
  line moved the filter design module's line to one that existed nowhere: neither the designed nor the built line.
  Keep design-time and as-built line models separate and named, and let each analysis say which it uses. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Draw the quarter wave that leaves a microstrip T longer than a quarter wave: electrically it begins outside the crossing line's middle.** On 0.51 mm RO4350B at 5.8 GHz a 1.87 mm (35 ohm) arm off a
  1.12 mm line begins 1.3 mm out: 7.45 mm by the formula returned 21 dB, 8.3 to 8.75 mm 31 to 33. Solve the T alone: three ports, 20 seconds a length. (DroneSAR, `antenna/sim/split.py`, 2026-12-25; solved)
- **Sanity-check line-loss figures.** FR4 50 ohm microstrip near 1.5 GHz is about 0.08-0.1 dB/cm; an inner-layer
  stripline is about 0.12 dB/cm; a via is about 0.02 dB. A helper's 0.2 dB/cm doubled the estimate. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Run a wide 50 ohm line that carries power over the third layer of a four-layer board, the second cut away.** It loses a third to half as much (2.7
  against 7.9 and 4.6 against 10.2 dB/m at 1300 MHz) and is nearly the same width on two makers' stacks, 2.46 and 2.23 mm. (a private radio project,
  2026-12-30; finite differences)

## Ground, supplies and isolation

- **Give low-level RF lines a clearance class of their own** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - The GNSS lines (about -130 dBm) were in no clearance list. Under the default 0.15 mm, a trigger line ran 0.18 mm
    from one for 18 mm, and a sense line 0.25 mm from it for 14 mm.
  - The lane's isolation fell 24 dB short, and removing either line restored it.
  - Shape the rule by what couples: runs within 1 mm for more than 1 mm are out, and single vias and crossings need
    0.5 mm. The EM box judges.
- **Ground, not a supply plane, under every RF chain** (Jason, 2026-11-04: first here and first in `guide/analog/`).
  Every copper layer that an RF line, pad or part can see is ground:
  - the layer under the line, on whichever side of the board it runs. A line on B.Cu of a 4-layer board
    sees In2, which the stack-up in `guide/routing/` makes the supply layer: fill it with ground there.
  - whatever lies under a void in that ground: the relief window under a wide pad, a launch's antipad, a slot;
  - the layer under each match, bypass, choke and load.

  The supply islands go beside the chains, never under them. Each RF part's supply comes in as a short
  filtered feed: the choke with its bypass on its cold pad, then a ferrite (the bullets below).
  - **Why:** a line's return current runs in the plane nearest it (`guide/fast-digital/`). Over a supply, the return
    reaches ground only through that supply's decoupling capacitors. The island is also a cavity that
    every pad, window and choke opening onto it shares: what one chain puts in, every other reads out.
    Over ground, the return runs straight back under the line, and the fields end on the reference that
    every part of the chain measures against.
  - **Rev A broke it** (CostasLink; `sim/aslaid/REPORT.md` findings 5, 6 and 8):
    - one +5V_RF island, 86 x 44 mm on In2, under both chains, opened onto by the In1 relief windows
      under the ADL5611s' pads;
    - RFOUTB's pull-ups on B.Cu over the PLL supply islands;
    - the coupler taps and J204's route referenced to a supply.

    Its transmitter leaks into its own receiver at -53 dBm at RX MON (REVB 10), and the path is still
    not found. The as-laid model puts the plane's own share 20-40 dB under the leak, only because that
    island happens to sit 0.21 mm over the bottom ground (the "one supply island" bullet below). Do not
    count on the stack to rescue the next board: rev B puts ground on In2 under the RF chains (REVB 10, 54).
  - **Check it:** gates 29 and 32 (`guide/verification/gates.md`) check the plane under every RF segment and every void in it.
- **Ground:** many vias in an RF chip's exposed pad and along every RF line; no floating
  copper (Rosenberg: islands resonate); no slots; shield-can footprints round RF
  sections where the budget allows (the assembler places a frame; the lid goes on
  later).
- **Isolation:** the PA away from the LNA and the crystal; RF supplies through LC or
  ferrite-plus-capacitor filters (read the bead's impedance at its DC current, and damp
  the bead-capacitor resonance); regulators with PSRR at the frequencies that matter.
- **RF grounds join the pour solidly: no thermal reliefs on the top or the inner layers** (CostasLink,
  Prompt 32, from the SyzygyRadioBoard checklist).  A relief's four 0.25 mm spokes are inductors at
  5.8 GHz; a balun's ground pad, an ESD shunt, a 49.9 ohm load or an SMA's leg through them is not grounded
  at RF.  Set the zone's pad connection to solid (gen/routing.zone connect="solid"); give the one
  hand-soldered part its own thermal setting on its pads (zone_connect 1) and leave the back fill thermal.
  Reflow needs no reliefs. On one filter the spokes gave 50 warnings. (a private radio project, 2026-12-30)
- **A 6 mm stitching grid lets plane pairs ring at 11 GHz** (DroneChirp-TXR RC3, 2026-12-11). Six millimetres is
  about half a wavelength at 11.25 GHz in FR-4, so a patch of ground fill on two layers with vias only every 6 mm
  resonated at a clock harmonic. The patch lay under a transistor's B-side drain pour, where through-vias can't land.
  A 2.5 mm grid of ground vias over the patch, kept 0.5 mm off the pour, cleared it with 11 vias and changed no other
  gate. Run a cavity-mode check on every finished board, and stitch any flagged patch at lambda/10 or finer.
- **Printed stubs at 1.19 mm pitch couple through the pour fingers between them.** (DroneChirp-TXR, 2026-11-22)
  - openEMS showed the 5.1 GHz notch gone and 12 dB lost near 5 GHz.
  - Lay them at the pitch the filter was fitted with, 2.0 mm here, with a via at the line end of each finger and every
    1.2 mm along it (sim/em_stubs/README.md).
- **Printed stubs behind a switch need compensation.** (DroneChirp-TXR, 2026-11-22)
  - Below 2 GHz each open stub is about 0.9 pF to ground. Behind a filter ladder the last shunt capacitor absorbs it;
    behind a switch nothing does, and four stubs cost 1.2-2.7 dB and left 4-6 dB of return loss.
  - Series inductors between the stubs (half-sections at the ends: 1.3/2.2/2.2/2.2/1.3 nH) make a 50 ohm low-pass
    whose zeros are the stubs. The loss falls to 0.2-0.5 dB, and the stubs' own rejection rises from 12 to 43 dB.
- **A section of series parts at tight pitch gets no via fence from a per-segment fencer:** fence the section as a
  whole. (DroneChirp-TXR, 2026-11-22)
  - DroneChirp-TXR's stub section (five 0402 inductors at 2 mm, each segment pad to pad, shorter than the fence pitch)
    had one ground via along 10 mm, and the pour beside it ran unstitched 13 mm to the board's edge.
  - openEMS: 14 dB lost at 6.5-8 GHz. A row of ground vias 1 mm out from the line, every 1.2 mm, restores it.
  - Check every RF line's fence from the built copper, not from the planner's segment list.
- **Two-piece shields keep "no hand soldering".** No stocked frame fitted 15-22 x 8-12 mm. Clips that JLCPCB places
  (Harwin S0911-46R) with a can clipped on by hand (Harwin S03) do the job. The can's footprint is a land ring with no
  courtyard; the placer gives it a speck on its ring, and keep-outs hold the ring clear. Stagger the clips of two cans
  that share a 1 mm gap. (DroneChirp-TXR rev B, 2026-11-23)
- **Cross a shield's wall on an inner layer, not through a gap.** A continuous ring land is easy to solder and needs no
  mouse holes. The chain dives to In2 under the wall. (DroneChirp-TXR rev B, 2026-11-23)
  - **Or buy a frame whose foot has notches, and let the lines through on the top.** Laird's BMI-S frames are soldered by hand and stand on lands of 3 to 4 mm with
    notches 3 mm wide and 0.5 mm high between them; the cover snaps on. A 0.32 mm line passes a notch with no via and no land over it. Place the frame so
    that the lines meet notches, and keep every slow track off the top there. By the usual rule for a slot, 20 log10(wavelength / twice its length), a 3 mm notch
    is worth about 19 dB at 5.8 GHz. (DroneSAR-C, 2026-12-24; not built yet)
  - **Check a frame's feet against the lands, from the drawing of the very frame that is ordered.** DroneSAR-C's had been compared with a sister part's drawing only. Laird's catalogue gives a
    footprint and the frame's own dimensions, and the two disagree: its land pattern is lopsided and leaves up to 0.15 mm of some feet bare, while KiCad's differs from it
    by 0.33 mm and holds every foot. Add up corner foot, notches and feet, and ask that each foot lies inside its land. (DroneSAR-C, 2026-12-24, computed from the board file)
  - **Keep signal vias 0.5 mm from lands that a person solders.** The rule check passes a tented via at 0.17 mm, and with hot air only the mask keeps the frame's solder off it: five
    of DroneSAR-C's vias stood at 0.17 to 0.28 mm, clock and amplifier enable among them. Where the board is already made, measure those lines to ground before and after
    the frame goes on. (DroneSAR-C, 2026-12-24, found by a review by eye)
- **Choose a can by its first resonance, before the placement.** A can is a cavity: with the board in it, 38 x 25 x 6 mm first rings at 7.0 GHz, 26 x 26 x 5 mm at 7.9. The
  next size in the catalogue rang at the edge of a 5.65 to 5.925 GHz band. Two smaller cans, or one long narrow one, beat one large square one. Compute
  c / 2 x sqrt((1/a)^2 + (1/b)^2), lowered by the board under it: 2 % in two cans solved whole. A guess about the parts had said 6 %. (DroneSAR-C, `sim/can_modes.py`,
  2026-12-24 and 29; computed)
- **A can that rings outside your band can still make an oscillator: ask what gain the amplifier under it has at the ring.** DroneSAR's 38 x 25 x 6 mm can rings at 6.97 GHz, clear of its sweep, where its 5.8 GHz power
  amplifier still has 16 to 19 dB. Solved whole between 50 ohm ends, the loop is 13 to 0 dB short of oscillating; with the filter behind it, which reflects 40 % at 7 GHz, up to 4 dB over. Cure: magnetic sheet under the cover,
  1/Q = mu'' t / h (0.1 mm with mu'' 11: 21 dB short). Join the real loads at the ring, not 50 ohm. At bring-up look past the band, cover off, then on. At 10 GHz nearly every can rings inside the amplifier's band.
  (DroneSAR, `sim/field/can.py`, 2026-12-29; solved, not measured)
- **Count a fence side by side: the ground on each side of a line needs vias of its own, and a via across the line is none.** Between two parallel
  lines the strip of top ground had 19 mm without a via. It rang at 4.1 GHz, half a wave (about 78 GHz divided by the mm between the vias, on FR-4 with a 0.21 mm prepreg, from two solves): 12 % of the power gone, 0.6 dB of loss, and the two lines
  coupled at -22 dB where they had -40. Three vias took all of it away (field solves). The fence pass had skipped the strip because a via stood near,
  across the line, and the check "two ground vias within 3.5 mm" passed for the same reason. A search on the filled copper, from every millimetre beside
  a line to the nearest via that this same copper leads to, found 18 such places on a finished board. Lay these vias before the router takes the room,
  and keep parallel lines far enough apart for one: 1.3 mm for a 0.45 mm via at 0.25 mm. (BenchRF, 2026-12-23)
- **Fence only the microwave lines.** Every "50 ohm" net was fenced, the trigger and reference jacks' among them: a
  via every 1.2 mm across the middle of the board, on every layer, for pulses under 1 GHz. (CostasLink-FMC, 2026-11-26)
- **In a bus of switched RF lines, order the tracks by which two can be on at once, and count their vias too.** Lines of one
  instrument, or of one port, are never both on; two of different instruments and ports can be, and what leaks between them passes
  no switch, so the switches' isolation does not help. BenchRF's first order had two such lines side by side for 35 mm at 1.3 mm pitch:
  -26 dB at 6 GHz (solved), where 45 dB was wanted. Reordering the same tracks, with no line longer, brought it to 7.8 mm at
  most and the worst pair of routes to 47 dB. A first reordering that counted only the length side by side moved the worst pair from the lines to the vias:
  two signal vias 1.3 mm apart couple about -36 dB at 6 GHz, as much as 10 mm of line. (BenchRF, 2026-12-23; solved, not measured)
- **Ground vias between two parallel lines are worth 7 dB, not a total cure:** 3 of them over the length against 24 took the far-end coupling
  of 35 mm from -19 to -26 dB at 6 GHz (0.32 mm lines, 1.3 mm pitch, 0.21 mm over their plane). (BenchRF, 2026-12-23; solved, not measured)

- **No supply plane runs from one RF launch to the next: make that layer ground along the edge.** Where the inner layers are open under each launch, a supply plane between
  them runs from opening to opening and carries the signal across, and ground vias pass it in their clearance holes, so a fence does not stop it. BenchRF's 3.3 V plane on In3 gave
  -47 dB at 6 GHz between two SMA jacks 14 mm apart; with that layer as ground for 6.5 mm in from the edge it is -56 dB, 1 to 2 dB better at 1 and 3 GHz, and the launch's own match and loss
  stayed. No track, via or part moved: two pours. What is left is the air: a strip of sheet metal on a jack's leg, 3.5 mm high and 8 mm long, takes another 4 to 6 dB (simulated, neither is
  measured). To check by eye: show each supply layer alone and look for one fill that touches two launches' openings. (BenchRF, 2026-12-25; the edge jacks of CostasLink-FMC, DroneChirp-TXR and
  DroneChirp-ECP5 were looked at the same day and share no such plane)

## RF connector launches

- **Every jack gets launch voids in every plane under its pads, receive inputs included.** The GNSS SMA was -9.0 dB at
  1.16-1.61 GHz as built (a 0.59 dB mismatch loss). With the voids it was -24.6 dB. (DroneChirp, 2026-11-26)
  The planes had stood 0.2 mm from the hole, about 2 pF. Every RF net, receive included, goes in the RF class, so that its
  CPWG gap rule applies. (DroneChirp-TXR, 2026-11-25)
  An edge jack's land, 1.5 mm wide, 0.2 mm above ground, is a 20 ohm line: -14 dB at 1.3 GHz. With layer 2 open and ground
  on layer 3: 49 to 52 ohm, -41 dB. (a private radio project, 2026-12-30; computed)
- **Judge a jack in the band its signal uses.** (DroneChirp, 2026-11-26)
  - A through-hole right-angle SMA resonated near 12 GHz (-0.5 dB) and was -9 dB at 6 GHz. That is harmless for a
    10 MHz-1.875 GHz band.
  - Out of band, the emission limit is what binds, and a mismatch only helps it.
  - A higher line rate (5 against 3.75 Gb/s) moves the images, not the band the jack must pass.
- **Match the jack with copper before adding a part.** The output section's shunt parts load the jack end with
  capacitance. A 7.7 mm feed from the last shunt pad to the jack pin, narrowed to 0.15 mm (about 70 ohm, the coplanar
  gap kept at 0.25 mm), acts as a series inductor that cancels it. S22 went from -15.2 to -23.4 dB. (DroneChirp, 2026-11-26)
- **The stock SMA footprint is wrong for a launch above a GHz, and it has bitten twice**
  (SyzygyRadioDrivers' first test board: 70 % of the power reflected, found on the bench with a VNA;
  CostasLink build 36: 85 % in the gerbers, 8 dB at each of five jacks, found by a gerber parser one
  commit before an order of about $1,000 of boards).  What the vendor's and KiCad's default pad does:
  the through-hole pad carries its full ring on every layer (`remove_unused_layers no`), a 2 mm disc
  0.2 mm above the ground plane and a flange at every inner layer; the planes come up to the barrel at
  the zone's clearance (0.25-0.9 mm); the top pour hugs the pad at the line's CPWG gap; and DRC never
  says a word, because each of those is "correct".  Together they are 2 pF across a 50 Ω line at
  5.8 GHz.  **Standard practice for every through-hole RF launch, on every board from now on:**
  1. the signal pad on the end layers only (`remove_unused_layers yes` + `keep_end_layers yes`),
     confirmed in the plotted inner layers, not in the footprint file (KiCad 9 and 10 rewrite an
     explicit layer list);
  2. an antipad on every inner and back layer drawn as a rule area without copper fill, in the
     generator (CostasLink: radius 2.2 mm on a 1.6 mm 4-layer board; the study: 4.0-4.6 mm across on
     its 6-layer): never a DRC `hole_clearance` rule (a wrong property name in its condition matches
     nothing, silently) and never the pad's own clearance property (it binds every layer, every
     connector with that footprint and every track, and the generator's router does not know it);
  3. the top pour the solved distance off the pad (0.9 mm on both boards), as a rule area on the top
     layer too;
  4. a plain round pad of the vendor's diameter, symmetric under rotation: no taper (the study's
     "1.0 mm taper" was hidden inside its pad disc; CostasLink's real 1 mm taper from the pad's edge
     moved S11 by 0.03 dB) and no smaller pad for an annulus under 0.3 mm;
  5. nothing else inside the legs on any layer: a router keep-out over the connector's body (the
     LNA's supply track once circled J101's pin inside the legs to get across the line);
  6. the field solve re-run on the actual stack and connector with the study's model, anchor first,
     the result and the gerber distances written up (`docs/LAUNCH.md`);
  7. the gerber parser as a release gate (`guide/verification/gates.md`, item 22).
  The two notes below are the details of how this was learned.
- **Check the RF launches in the plotted gerbers, not in the board's settings** (CostasLink, Prompt 33).
  A DRC rule meant to hold the planes 1.35 mm off an SMA's pin never matched (a wrong property name),
  DRC said nothing, and the gerbers had a 1.8 mm antipad where the design said 4 mm; the top pad sat
  over the ground plane at 0.21 mm.  Draw the antipads and the ground relief under RF pads as rule
  areas in the generator (explicit copper, whatever the DRC engine thinks), and gate the release on a
  parser of the copper gerbers (`tools/launch_check.py`: no pad flash at the pin on the inner layers,
  the planes the designed radius off it, the plane under each relieved pad clear).  Jason, from the
  SyzygyRadioBoard study: the KiCad defaults for a connector's through-board transition are not right.
  - **A pour gives way without a word.** Copper meant to stand 0.45 mm from a coplanar line lay 0.08 mm from its corners in the generator's shapes; KiCad cut the pour back to the board's 0.2 mm and
    reported 0 errors, so the board was no longer what had been solved. Compare the plotted copper with the generator's shapes, both ways: 0.009 mm2 at each corner showed it. (DroneSAR,
    `antenna/gen/boards.py`, 2026-12-25)
- **A new stack or a new connector means the launch study is run again, not copied** (CostasLink,
  Prompt 33).  The SyzygyRadioDrivers field solve (`SMABridgeTestAnalysis/fieldsolver/launch_model.py`,
  validated on the V1 and V3 test boards) is parametric; `CostasLink-PYNQ-Z2/sim/launch/launch_cl.py` is
  the same model with the 4-layer stack and the BWSMA-KWE-Z001 substituted.  Order of work: reproduce one
  of the study's cached points with its own code on the machine at hand (the anchor: S11 and IL to three
  figures), run the study's rasterised-metal check on every new geometry, then sweep the knobs that the
  study showed matter (inner antipad, pad diameter, taper, pad clearance to the top pour, B.Cu clearance)
  and read the optimum off the sweep.  Twelve to twenty solves of 1-2 M cells, six at a time, in one to two
  hours on 32 cores (`em-env`).  Jason: "I'd rather spend design time and simulation time here to get it
  right."
- **A vertical SMA on the same face as its line has its grounded base on the line: solder the pin on the far face and come back through a via.** Choose a jack with a flat base; others stand on feet. That
  transition alone returned only 13 to 15 dB at 5.8 GHz whatever its line's width and length (0.51 mm RO4350B, Samtec SMA-J-P-H-ST-TH1). Making the first splitter's quarter waves 0.72 mm wide and not 0.60 let
  the splitter cancel it: 16 dB to 30 at the jack. Take the solved jack off the solved feed to see which way to go; another jack or laminate needs it done again. Cut the pin and legs (3.95 mm) where another board
  stands 3 mm off. (DroneSAR, 2026-12-25; solved, not measured)
- **Above about 3 GHz, an RF jack at the board's edge is an end launch, not a through-hole SMA** (CostasLink-FMC,
  2026-11-26, openEMS on the six-layer JLC06161H-7628 stack).
  - **Why:** when the line leaves a through-hole pin on the top layer, everything of the pin below that layer is an
    open stub: the barrel through the board inside its antipad (about 32 Ω), then the pin under the board (1.9 mm
    of a right-angle BWSMA-KWE-Z001). That is about 37° at 5.8 GHz, roughly 0.7 pF, and with the pad's fringing the
    launch fits a 0.8-1.0 pF shunt: S11 −3.1, −4.0, −4.2 dB at 5.8 GHz with 2.6, 3.4 and 4.0 mm antipads
    (`CostasLink-FMC/sim/launch/antipad_*.log`). The antipad barely moves it, and the four posts at ±2.55 mm cap it
    near 5 mm. The same model with the stub taken away gives −11.2 dB (`sim/launch/launch_ab.py`): the stub is most of it.
  - **The earlier numbers say the same**, read at 5.8 GHz: the SyzygyRadioDrivers study's best launch, "20 % of the
    power reflected", is −7 dB; rev A's fitted launch (0.49 pF, 0.19 nH) is −7.7 dB. The through-hole practice above
    makes such a launch as good as it gets; it does not make it good at 5.8 GHz.
  - **Where a through-hole jack is fine:** pulses and anything below about 2 GHz. The same 0.9 pF into 50 Ω both
    sides is a 25 ps time constant and 17 dB of return loss at 1 GHz (CostasLink-FMC keeps vertical SMAs for its
    detector inputs, trigger outputs, reference and 1 pps).
  - **Or launch from the bottom layer**, where the pin's whole barrel is the through path and only the trimmed pin
    is a stub, if the line can stay there or change layer through a solved via.
  - The parts to buy are in `guide/parts/`; the slot and assembly in `guide/mechanical/` and `guide/manufacturing/`.
- **An end launch's land is the maker's; the launch under it is yours to solve** (CostasLink-FMC, Amphenol 132322:
  `sim/launch/endlaunch.py`, one geometry shared by footprint, copper generator and solve in `gen/launch_geom.py`).
  - The recommended centre pad is 1.5 mm wide for a 0.76 mm pin: over 0.21 mm of 7628 it is about 1.2 pF. Void the
    inner planes under it, as a rule area, so its reference lies deep: In1 and In2 voided gave S11 −12.6 dB at
    5.8 GHz, In1 to In3 −15.3, all four −15.6 (worst across 4.9-6.0 GHz −15.1). Widening the void from 3 to 4 mm
    gained 0.1-0.2 dB: depth matters, width hardly.
  - Then a 1 mm taper from the pad to the 0.30 mm line, the top pour's gap narrowing from the layout's 1.27 mm to the
    line's 0.25 mm (a rule area drawn to that shape), three ground vias down each ground pad joining top and bottom
    pads to every plane, and no other net's track or via in the void on any layer.
  - Draw the taper as a zone of the signal net with a short stub of the line beyond it for the router to meet, and
    keep the generator's other passes (straight runs, necks) off the jack's pads.
- **Calibration standards on a board: the SHORT gets no launch void.**  A launch void (no top pour within 1.9 mm of the
  pin) leaves a pin on the ground net connected to nothing; the short wants the pour all round it.  The OPEN keeps its
  void.  The LOAD can sit at the end of a few millimetres of 50 ohm line, outside the jack's courtyard: a matched line
  is still a match. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
- **A floating jack needs its legs on their own net and a void on every layer.**  A 1:1 transformer's OUT whose shell
  is the secondary: the four legs on their own net joined by a U of track, no plane within 5.6 mm, the schematic
  labelling the shield instead of grounding it. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
- **An end launch's taper lies beyond the voids, over the first plane, and is a capacitance: make it short.** On the
  eight-layer stack a 1.5 mm pad to a 0.30 mm line: taper 1.5 mm -11.8 dB, 1.0 mm -14.9, 0.5 mm -19.2, 0.25 mm
  -23.1 dB worst in 4.9 to 6.0 GHz. The void's width (2.6, 3.0, 4.0 mm) moved it half a decibel. (CostasLink-FMC, 2026-11-27)
- **Leave a strip of the first inner ground across an end launch's void, right at the board's edge.** The planes stop
  0.3 mm short of the edge and reach the jack's flange only through its legs: about 0.35 nH in series with the pin. With
  every inner plane open under the pad nothing answers it, and the launch gives 17 dB of return loss at 6 GHz. In1 kept
  from 0.30 to 0.55 mm from the edge (a strip 0.25 mm wide, joined at both ends) is the 0.1 pF that does: 28 dB or better
  from 1 to 6 GHz on two meshes. To 0.75 mm it is too much, 20 dB, so read the strip's width back from the filled plane. No track moves.
  (BenchRF, Amphenol 132322 on JLC06161H-7628, openEMS, computed and not measured, 2026-12-23)
  - **Not above the band it was solved for.** The same jack and stack at 9.4 GHz: a strip of the same 0.25 mm took the return
    loss from 16.4 dB to 6.3, and at 12 GHz it was nearly a short (4.7 mm between the ground vias at its ends: it
    resonates). A circuit fitted to the solve without the strip had asked for it; only the solve with it said no. Solve
    each change by itself before it goes into a board. (a private radar receiver board, 2026-12-23)
  - **The strip starts where your planes start.** Copied as "to 0.55 mm from the edge" onto a board whose planes begin at
    0.50, not 0.30, it was 0.05 mm wide, under the zone's least width, and the fill left it out without a word: read
    its width back from the filled polygon. (a private radar receiver board, 2026-12-23)
- **Orient a receive chain so its input sits nearest the jack.** Line loss ahead of the first stage adds directly to
  the noise figure. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Count the vendor's stabilization network in the noise budget.** The PGA-103+'s (620 nH, 150 ohm, 330 pF to
  ground at the input, from TB-761-103+) costs 0.5 dB at 54 MHz and 0.2 dB at 108 MHz: the LNA's 0.5 dB noise
  figure was measured without it. (meteor-passive-radar, 2026-12-15)

## Pads and taps on a line

- **A test-point MMCX hangs on a resistive pick-off whose pad sits on the line** (DroneChirp, 2026-11-25: "A resistive pick-off costs more than it looks"). The spec is judged in
  band: at most 0.35 dB of main-line loss with the MMCX terminated, and at least 20 dB return loss. (DroneChirp, 2026-11-26)
- **On a thin top dielectric, relieve the plane under every passive pad on a 50 Ω line.** An 0402's 0.56 × 0.62 mm pad
  over In1 at 0.21 mm is 0.08 pF; the pads cost each CostasLink-FMC chain about 1.2 dB at 5.8 GHz. Relief windows in
  In1 under all 82 of them, with no In2 track under a window, took back about half a dB in each.
  (The 0.08 pF is a parallel plate times 1.2; a field solve gives 0.102 pF, so the real cost is higher: "Pad
  capacitance to the plane".) (CostasLink-FMC, 2026-11-26)
- **The parts behind a jack need the relief too, the ESD diode's pad included, and In2 can be the floor.** BenchRF's group of 0402 blocking
  capacitor, 1 M DC tap and 0.13 pF ESD diode on a 0.32 mm line over 0.21 mm was estimated at 0.05 pF of pads; a field solve gave 0.23 pF, and
  10.4 dB return loss at 6 GHz for the group alone. In1 opened under the capacitor and tap (1.95 x 1.9 mm) and on under the diode's signal pad
  (1.2 x 1.3 mm), with a patch of ground and no tracks on In2 below: 25.3 dB. Capacitor and tap alone: 14.0 to 32.1 dB with 1.5 x 1.6 mm.
  Capacitor alone: 20.1 to 38.5 dB with 0.7 x 1.6 mm. Two models by two agents agreed to 0.1 dB. Each solve took 3 to 8 minutes, so do it before the
  first routed board. (BenchRF, 2026-12-23; solved, not measured)
  - The same on DroneSAR-C's receive jacks, ESD diode and a 1 k tap on one line: 11.9 dB of return loss at 5.8 GHz with In1 whole, 17.6 with a window under each
    part, 27.9 with one window of 1.95 x 1.42 mm under both, and 0.3 dB less lost before the first amplifier. A circuit of plain lines, each hanging part drawn as 0.5 mm of line
    on both sides of its value, had said 10.7 dB before any field was solved: run that first, it takes a second. (2026-12-24; solved, not measured)
- **Lay the joint between a tap and its RF line as fixed copper, and fail the build on thin track on an RF net.** A 1 M tap's pad stood 0.4 mm from
  the capacitor's. A new rule that kept tracks away from RF lines sent the router round by the launch's pad: 1.5 mm of 0.15 mm track with the resistor's pad
  on its end, resonant a little above 8 GHz. Jack to switch gave 11.9 dB of return loss up to 6 GHz, and 22.5 with the straight 0.4 mm (field solve, only that track
  changed). DRC, the ground check and a cascade of ideal lines all passed it. More than 0.5 mm of narrow track on an RF net is now a fault. (BenchRF, 2026-12-23)
- **Judge each element in the band its signal uses.** For example, a resistive tap's 0402 on the line
  adds about 0.08 pF (0.102 pF by field solve: "Pad capacitance to the plane"). It passes
  20 dB in a 1.875 GHz band, but 25 dB at 6 GHz would need under 0.03 pF. (DroneChirp, 2026-11-26)
- **A tap's pad on its line beats any branch.** Two taps sharing a 2.66 mm branch cost 1.06 dB in band and gave 8 dB
  return loss at 6 GHz. With each pad on the line: 0.30-0.35 dB and 22 dB. (DroneChirp, 2026-11-26)
- **A resistive pick-off costs more than it looks.** A series R into a 50 ohm port shunts the line with R + 50 ohm. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - The loss is 20 log10(1 + 25/(R + 50)): 470 ohm costs 0.41 dB, 1 k costs 0.21 dB.
  - Use the largest R the instrument can still read, and carry the loss as a calibration constant.
- **A tap's pad goes directly on its line,** with the line running into the pad: no branch, and no two taps sharing
  an arm. Two tap resistors on a shared 2.7 mm, 0.4 mm branch loaded the line with 0.55 pF (1.06 dB, 16 dB return
  loss in band). The branch copper, not the resistors, set the loss. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **A tap line ending at a reflective switch is an open stub when not selected.** At its quarter wave (24 mm near
  1.7 GHz) the main line sees the bare tap resistor to ground, about 0.9 dB. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - Use an absorptive switch. Each line then sees the same load whether selected or not, so monitoring never changes
    the transmitted signal.

## Laying out the RF chain

- **Put the long run on the baseband side, not the RF side** (CostasLink-FMC, 2026-11-26). On 0.21 mm of 7628 a
  0.30 mm CPWG loses 0.034 dB/mm at 5.8 GHz (`sim/aslaid/circuit.tl_y` with the field-solved Z0); baseband loses
  nothing per millimetre. The demodulator had been put 25 mm from the end of its receive chain, to be near the
  comparators, and the modulator 45 mm from the power amplifier, to be near the connector: 5.4 dB and 2.3 dB in the
  as-laid check. The mixer stands at the RF chain's end, its synthesizer beside it, and the I/Q lines run.
- **A 50 Ω line needs a neck into a 0.5 mm pitch pin.** A 0.30 mm line cannot reach it and keep the RF class's
  0.2 mm from the next pin; a pad exactly as wide as the line (the ADL5380's 0.30 mm) fails too, by a grid
  router's rounding. Every such net fell back to thin lines on other layers. Lay a 0.2 mm neck, 0.4 mm past the
  pad's tip, before the 50 Ω lines (60 Ω for 0.7 mm: a fortieth of a wavelength at 5.8 GHz). On a part with corner
  pads (a balun), aim it the free way that faces the rest of its net.
- **Two chips with pins numbered the same way round, side by side on one face, meet pin for opposite pin**, so a
  differential pair between them crosses: a via in a 5.8 GHz line. Leaving a MAX2871's output A, P is on the right
  of the direction of travel; arriving at an ADL5380's or ADL5375's LO pins, LO+ is on the left. Where the sign is
  free (an LO: it turns I and Q both over, or the carrier by 180°, and a Costas loop's I×Q is blind to it), swap the
  pair in the circuit and say why beside it. Work the chirality out on paper before placing.
- **The ADL5380 and ADL5375 have their RF and LO pins on opposite sides.** With the RF arriving along a chain and
  an FMC standoff hole beside the chain's end, CostasLink-FMC stood each mixer off the chain's line (RF pins toward
  it) with its synthesizer straight beyond, output A facing the LO pins: each pair is 5 mm long. Check the standard's
  fixed holes before drawing the chain's end.

The faults this simulation, and the gates that measure their causes, should have caught on CostasLink rev A:

- **A part in a matching network sits on the pin's own pad, or on the line at the pin, never on a branch.**
  - **Phase length:** at 5.8 GHz on JLC04161H-7628, 1 mm of 50 Ω CPWG is 12°.
  - **What rev A did:** the LNA's 0.5 pF input shunt (Skyworks: "a shunt capacitor match at the RF input port") sat 4.0 mm of track from RF_IN, about 50°. It was at the end of a 1.8 mm branch of 0.2 mm track.
  - **Why it failed:** the branch's ~0.6 nH, the capacitor's 0.3 nH and its ground's ~0.5 nH series-resonate with 0.5 pF near 5.9 GHz. That is a short across the input.
  - **Result:** the model loses 25 dB at 5.8 GHz; the bench lost 20-30 (`CostasLink-PYNQ-Z2/bringup/REVB.md` row 8).
  - **The rule:** the track from the part to the pin under λ/50 at the top frequency (0.5 mm here), on no branch.
  - **Background:** this is "Copy the radio vendor's reference layout exactly", above, made measurable. Skyworks says of its LNAs that "the most sensitive regions are the input match and the RF decoupling regions", and adds multiple vias on its evaluation boards to cut their parasitic inductance (Microwave Journal, "Two-Stage Ultra Low Noise Amplifiers", SKY65048/49/66).
- **A shunt part's ground return is part of its value.**
  - **The rule:** every RF shunt part (match, ESD choke, load, bypass) gets a via in, or touching, its ground pad, to the plane right under it.
  - **Model it:** count the return's inductance in the simulation.
  - **Rev A:** its parts reached ground through the pour to vias 0.7-0.8 mm away. The LNA's exposed pad had one via.
- **An RF IC's supply pin sees an inductance the vendor chose.**
  - **The reference:** the SKY65404 has 0.6 nH from VCC to its 100 nF.
  - **Rev A:** 1.6 mm of 0.2 mm track before the inductor and 2.3 mm of 0.4 mm track after it, about 2 nH in all.
  - **The rule:** put the inductor on the pin and the capacitor on the inductor's far pad, with a via in its ground pad. Count the tracks' inductance.
- **A bias choke's cold end gets its RF bypass on its own pad, before any via to a plane.**
  - **The parts:** rev A's three ADL5611 chokes are LQW18AN43NG00D, self-resonant at 2.7 GHz or above (Murata). At 5.8 GHz each is a capacitor of about 340 Ω.
  - **What happened:** each went to a +5V_RF via 0.8 mm from its cold pad, with no capacitor within 5.4-13.6 mm. The 68 pF the schematic drew "beside" the receive chokes was placed 36 mm away.
  - **The risk:** RF on the plane can reach the other chain. On rev A it did not, measurably (the next bullet), but only because of the stack.
  - **The rule:** on the cold pad, via in pad, put the bypass. Then a ferrite or a resistor to the rail. A few pF there and the next capacitor millimetres away resonate below the band, where the amplifier still
    has gain: fit 1 nF, or both side by side, and check two stages on one rail together (`parts-filters-and-links.md`, "Two gain stages on one supply rail"; 2026-12-29, before that this rule asked for a few pF and 68-100 pF).
- **One supply island per RF chain, and ground under the RF lines.**
  - **Rev A's plane:** +5V_RF was one 86 x 44 mm island under both chains. Every choke and every relief window under an ADL5611 pad opened onto it.
  - **What the bench found:** a transmitter leak entering the receiver after its step attenuator, at -53 dBm at RX MON. It capped the attenuator's range at 23 dB and swamped the chain above 5.86 GHz (REVB row 10).
  - **Model the plane before blaming it.** The shared island was the first suspect, but the as-laid simulation cleared it.
    - **Why:** the island sits 0.21 mm over the bottom layer's ground pour. That thin cavity is a low-impedance plane pair, about 1 Ω between the chokes' vias.
    - **The numbers:** the choke-to-plane-to-choke path models 20-40 dB under the measured leak, with the wrong shape against frequency (`CostasLink-PYNQ-Z2/sim/aslaid/REPORT.md`).
    - **The lesson:** the cavity that matters is the one each island forms with its nearest ground, which may not be the plane named in the stack-up. Simulate it (step 7 of "Simulate the circuit the copper makes", `guide/simulation/circuit-and-system.md`) before calling it the path.
  - **The rule still stands:** separate islands for transmit and receive, each through its own ferrite and capacitors. A stack with the supply far from any ground would have made rev A's plane a real path. The layer under a relief window is ground, not a supply.
- **Stitch the pours: ground vias no more than λ/10 apart near RF and along every pour's edge; λ/20 is the goal.**
  (Jason, 2026-12-22, settling three rules that disagreed.)
  - **The limit, which fails a board:** a via grid at λ/10 within 10 mm of any RF net and along the edges of pours:
    2.5 mm at 5.8 GHz in FR4, 6 mm at 2.4 GHz. Measured on a filled pour, no point is then more than λ/14 from a
    ground via (1.8 mm at 5.8 GHz), the half diagonal of the grid's square.
  - **The goal, which is reported:** no point more than λ/20 from a via (1.25 mm at 5.8 GHz). That takes a grid at
    about λ/14 and twice the vias. Use it where there is room.
  - **Everywhere else:** within λ/6, so that no via-free patch reaches the half wave that resonates.
  - **Rev A:** its fences ran along the lines only. 43 % of the top pour round the receive chain was more than 2.5 mm from a ground via, up to 8.6 mm. Elsewhere on the board it reached 20.7 mm.
  - **Ask the plotted pours, everywhere, print included.** BenchRF's generator fenced its lines well and kept every via out of the silkscreen, so the pour under the
    title block hung 8.9 mm from its nearest via: a disc of that size rings near 6 GHz, in the band. No check asked, because all of them looked beside lines.
    - **The cure, a step after the router:** find the pour's farthest point from a ground via, set one there or as near as there is room, repeat to a limit. Between two lines of print
      there is room once the lines stand 0.5 mm further apart.
    - **Ask the edges by themselves, and the inner planes too.** On a third board the fences beside the lines were dense and the pours' edges had none: up to 14 mm from the last via on the outer layers, 26 on the inner grounds. 659 more vias on
      198 x 119 mm (1,800 before) brought that to 2.4 and 3.3 mm. Set after the last route is in, where there is room, they move nothing. (a private radar receiver board, 2026-12-26, measured on the plotted copper)
    - **Then give single-via pieces their second via once more.** The new vias kept islands of an inner pour alive that the fill had dropped for want of one, up to 29 mm2 on a single via: a stub
      resonator made by the cure. The ground check of the finished board caught it.
    - **Keep that step out of the solved launches and the round corners.** It set vias between an edge jack's taper and its ground pads, inside the solved structure; DRC saw it only because a rule area
      lay there. On 100 x 58 mm: 230 vias on 960, the farthest 7.3 to 5.4 mm, over 1.8 mm 18 to 6 %. A review had passed the loose pour as "no RF part within 9 mm"; 7.3 mm of it stood beside a transmit jack. (DroneSAR, 2026-12-26)
    - **What a limit costs** on 200 x 74 mm with 3,100 vias: 51 more for 3.5 mm, 132 for 3.0, 419 for 2.5, 900 for 2.0. (BenchRF, 2026-12-26; computed, `tools/plotted.py`, its question "loose")
- **The isolation budget is a design number.**
  - **Before the order:** estimate each path from a transmitter to a receiver: rails, plane cavities, layout coupling. Write the leak beside the weakest signal the receiver must resolve and beside its attenuator's range.
  - **On the bench:** measure it first (`guide/bringup/`).
- **RF matching, decoupling and bias parts are anchored by hand to the pad they serve, and the build measures the distance.**
  - **What the rule placer does (`guide/placement/`):** it hangs a rail's capacitor on "the chip the schematic drew it beside", at the pin's fan band (3-8 mm). If the sheet's nearest chip on that rail is another one, the capacitor goes tens of mm away.
  - **Rev A:** its design reviews flagged this ("no decoupling within 2.5 mm of any RF chip's supply pin", REVA_CHANGES 35), and it was sent to the bench as "to confirm".
  - **The rule:** a review finding about where an RF part sits is a layout change before the order, not a bench item.
- **Leave rework room on rev A.**
  - **Why:** rev A's faults can be tested on the bench only because the parts are reachable: lift C102; bodge a capacitor onto a choke's cold pad.
  - **The rule:** give each RF IC pin a DNP 0402 shunt pad on its own pad, and each choke's cold end a capacitor pad. Then the bench can try what the simulation suggests.
- **Controlled impedance is necessary, not sufficient.** (CostasLink rev A, 2026-10-29)
  - **What it means:** a 50 Ω line delivers what its ends present to it.
  - **Rev A:** every line measured right in the board file, and the chain still lost 30 dB at 5.8 GHz. The circuit made of the parts, their branches and their grounds was wrong; the lines were not.
  - **The question to ask:** check "is the circuit the copper makes the circuit we meant?", not only "is the line 50 Ω?".
- **At microwave frequencies, "next to the pin" is a distance with a phase.** (CostasLink rev A, 2026-10-29)
  - **The arithmetic:** at f, 1 mm is 360°·√εeff·f/c. That is 12° at 5.8 GHz on FR4 CPWG, and 2° at 1 GHz.
  - **The trap:** the vendor's schematic shows lumped values at the pins. Its layout puts them there, and its numbers are only true there.
  - **The rule:** write down how far each part is, in degrees.
- **Supply networks are RF circuits too.** (CostasLink rev A, 2026-10-29)
  - **Above a few hundred MHz:**
    - a choke is a capacitor above its SRF;
    - a capacitor is an inductor above its own;
    - a via through a core is a nanohenry;
    - a plane island is a resonant cavity.
  - **The rule:** simulate the bias and decoupling paths with the signal paths, and keep each chain's supply its own.
- **CostasLink's RF gates on boards of internally matched blocks** (RF-MOD, IQ-MOD; `gates.py` in the session's scratchpad). (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - The lines were exact: 0.29 mm, a 0.25 mm gap, ground under 100 % outside the jacks' designed launch voids.
  - No matching part sat on a branch. The RF chips are internally matched, so the only shunt parts on RF lines are bias
    chokes, 0.5-2 mm off the line: under 10 degrees at 2.4 GHz.
  - The stitching fell short of gates 30 and 32 at the 5.8 GHz stretch, though:
    - fences of 0.2-1.7 vias per mm;
    - the top pour 2.0 mm (median) and up to 9.8 mm from a ground via near the lines.
    That is fine at 2.4 GHz (lambda/20 is 3 mm), and short of the gates at 5.8 GHz.
  - Write each gate's result per band, not only at the board's top frequency.
  - The synthesizers' output-pin nets were in no class, as on CostasLink, but here they are 3 mm long.
