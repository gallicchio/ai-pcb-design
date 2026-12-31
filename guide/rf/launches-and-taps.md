# RF connector launches, and pads and taps on a line

What stands on a 50 ohm line: the jack at its end, the pads of the parts in it, and the taps that look at it. "Pad capacitance to the
plane" is under "Numbers worth carrying" in [lines-launches-and-layout.md](lines-launches-and-layout.md#reference-layouts-and-rf-lines).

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
- **Never lay a matching part's hot pad over ground copper, and solve the match with its real copper.** On 0.8 mm FR-4 two pads of 1.0 mm and a short
  trace over a patch of ground made 2.3 pF, more than the 1.5 pF capacitor that they belonged to: VSWR 5.4 at 700 MHz, where the circuit on an ideal
  port had said 2.0. With the parts bridging the gap and nothing hot over ground the stray capacitance fell to 0.2 pF and the VSWR to 2.1. Solve once
  with an ideal port and once with the drawn feed, and fit a ladder of strays between the two. (openEMS 0.37; a private radio project, 2026-12-30;
  simulated)
- **Keep the ground pour out of the gap between the two lands of every part that carries much power at radio frequency.** The filler runs a tongue of
  ground through the 0.8 mm between a capacitor's pads. It adds capacitance, and at 16 W into a bad antenna 140 V stand beside it. No rule check speaks,
  because the clearance is kept. Let the script that knows the parts draw a no-fill area between the lands. (a private radio project, 2026-12-30; found because a field solve came
  out wrong)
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
