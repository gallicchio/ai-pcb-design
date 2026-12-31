# Antennas, harmonics and regulation

## Antennas, harmonics and regulation

- **Antennas:**
  - A chip or PCB antenna sits at a board edge or corner, with every layer cleared to
    the vendor's keep-out, and the ground plane size the vendor assumed: the ground is
    half the antenna.
  - No metal near it: batteries, screws, shields, cables.
  - A plastic case or a hand pulls the resonance down a few percent (εr 2-3). Design a
    little high and tune down.
  - A custom antenna is simulated with the real stack-up, the board's ground plane and
    the enclosure (openEMS; NEC2 for wire antennas), then measured. FR4's Dk (4.2-4.7)
    and loss tangent (about 0.02) vary from lot to lot.
- **A GNSS receiver on the same aircraft or in the same box: hold every clock's multiples against L1 (1575.42 MHz, GLONASS 1598 to 1606) before choosing it.** 25 MHz, the Ethernet and USB crystal, has its 63rd at 1575.0 MHz, inside
  GPS's 2 MHz; 50 MHz has its 32nd at 1600. Whether it hurts is a matter of level and distance: compare each satellite's C/N0 with the boards off, on and transmitting, before anything relies on the fix. (DroneSAR, 2026-12-26; arithmetic, not measured)
- **Harmonics:** keep the vendor's low-pass at the PA output, and look at the harmonics
  with a spectrum analyser.
- **Regulatory (US):** a certified module keeps its FCC ID only with its own or its
  listed antennas. A bare-chip radio with a custom antenna is uncertified: FCC §15.23
  lets a hobbyist build up to five, not from a kit and not for sale, for personal use. A
  board that radiates says this in its README.
- **For a transmitter that is not a certified module, find the rule that authorizes the transmission before
  choosing the band, and read the rule's own text.** A drone radar was first planned at 5.8 GHz because a published
  one used it. In the US: the unlicensed rule for field disturbance sensors (47 CFR 15.245) gives 30 MHz there at
  about 75 mW EIRP; ultra-wideband may not operate on an aircraft (15.521); the one unlicensed rule for a radar on a
  drone is 60 to 64 GHz at 20 dBm (15.255, since 2023). The amateur 5 cm band lists the emission (97.305(c)), which
  search summaries made look like the whole answer. The sections themselves add that a one-way transmission needs
  its own authorization (97.111(b), 97.113(b)) and that test emissions are "for brief periods for experimental
  purposes" (97.305(b)): a question for ARRL or the FCC that only fetching the text turned up.
  - Ask the owner what licences he holds at the same time as the band: the answer decides it.
  - The board's repository keeps a page with each rule, how it was read (text, search result, memory) and what is
    unconfirmed (`docs/reference/REGULATORY.md` in DroneSAR).
  (DroneSAR, 2026-12-23; a reading of the rules, not legal advice; nothing has been transmitted.)
- **Buy the dish.** Below 24 GHz a bought reflector beats a home-designed patch array on gain, bandwidth, effort
  and risk. (CostasLink-FMC, 2026-11-25)
- **Solve an antenna with the plate, screws and cables that will hold it.** A bare 2 mm FR-4 plate, 120 mm wide, behind a slot antenna at
  9.4 GHz left the match alone (under -20 dB) and took 3 dB from the gain in the worst direction: a sheet that lies along the field leads the wave away. Strips no
  wider than the antenna itself cost nothing. Look at the least gain in any direction, not at the match. (a private radar receiver board, 2026-12-25)
- **Solve a dipole with its cable run the way it will really run: a balun stops the current that comes through the jack, not the current that the
  cable picks up from the air.** With the cable straight out, the balun of a 300 mm dipole looked perfect: no cable at all gave the same gain to 0.1
  dB. The same cable turned upright beside the antenna took up to 4.3 dB from the weakest direction, and moving it from 60 to 200 mm away only moved
  the dip from 600 to 450 MHz. Three ferrite beads on the upright part, 200 ohm each in the model, brought it under 0.8 dB. (openEMS 0.37; a private radio
  project, 2026-12-30; simulated)
- **Keep everything but air 1.5 mm off an antenna's feed lines: plastic is part of a line it touches.** A printed arm (PETG, permittivity taken as 2.8) lay on a 50 ohm
  microstrip on the back of a patch panel. The wave under it is 9 % slower and the line 8 % lower in impedance; 0.2 mm of air halves that, 1.5 mm brings it under 1 %.
  Solved whole, the upper pair of patches fed 9 to 14 degrees late and the beam leaned 2 to 3 degrees, by an amount that hung on where the screws held the arm to a few tenths
  of a millimetre. "Keep metal away from the back" had been written on the panel's page; it had to say "anything but air". The pod's clash check now
  fails on any solid within 1.5 mm of a feed line. (DroneSAR, `antenna/sim/tol_cover.py`, 2026-12-28; solved, not measured)
- **Leave the solder mask off a patch that sits on a thin board over air, or put it into the model.** Four patches on 0.6 mm FR-4 over 3 mm of air at 5.8 GHz: 0.03 mm of mask on that board's two faces moves them down
  by 44 to 50 MHz, and on the ground plane under them by 10. The band has 275 MHz and the panel had 75 to 85 to spare on that side. No solve had the mask and the generator put it everywhere by default. A window 5 mm round
  each patch on both faces takes it away; a script reads it back from the plotted mask, and the order says that it is meant. The same arithmetic says **measure the thin board's thickness when it comes**: 0.1 mm of 0.6
  is 80 to 86 MHz, more than 0.1 mm of air (25 to 48). (DroneSAR, `antenna/sim/tol_join.py`, 2026-12-29; solved, not measured)
- **Before trusting an antenna's simulated frequency, solve it on three meshes, and solve a built and measured antenna of the same kind the same way.** An
  antenna of curved 2 mm tracks came out at 2.96, 3.04 and 3.08 GHz with 2, 3 and 4 cells across a track: still climbing, and headed for 3.2. A published 5.8 GHz antenna of the
  same shape, whose maker shows measurements, came out 7, 3.5 and 2.4 % low on the same meshes. With those factors our three meshes agreed within 1 %: 3.16 GHz.
  Tuned on the quick mesh alone it would have been ordered 5 % too small, more than its whole band. (a private radar receiver board, 2026-12-25)
  - **Two meshes that agree prove nothing about what they share.** A slot-fed patch at 5.8 GHz agreed to 1 ohm on two meshes and showed 10 to 16 ohm of reactance on a third,
    finer one. The third was right: the other two had the same tall cell of air under the feed lines ("Print the largest step between neighbouring cells" in
    [field solves](../simulation/field-solves.md)). Mended, three meshes lay within 17 MHz of each other. (DroneSAR, 2026-12-25; solved)
  - **A reference with every size and a measured impedance on one page:** Sullivan and Schaubert, report RADC-TR-85-274 (ADA165283), page 39: a 40 x 30 mm patch fed through a slot,
    2.21 GHz. openEMS came out 0.8 % low on three meshes alike, 51 ohm for 58. A second reference, nearer in construction (two H-shaped slots, foam, a patch under a laminate), did not come
    out at all, and why is not known: then say so, and order the first antennas as a trial that can be trimmed. (DroneSAR, `antenna/sim/anchor.py`, 2026-12-25)
- **An antenna's outline is a loop.** A bowtie arm made of tube round the triangle's edge resonates where the
  perimeter is about a wavelength (here 91-98 MHz: 1,164 ohm, zenith gain -3 dBi). Open fans of tubes ring
  like thin dipoles. Either use sheet (perforated is fine) or tie the tubes with cross members so every loop is
  well under a wavelength round; a 7-tube, 4-cross-tube grid matched the sheet within 0.3 dB. (meteor-passive-radar, 2026-12-15)
- **RF over a twisted pair.** Signals on the outside pairs, 1-2 and 7-8, through 1:2 transformers (50 to 100 ohm);
  DC on the middle pairs, 4-5 and 3-6, bypassed at both ends so they guard. In an RJ45 the split 3-6 pair couples
  most to its neighbours (3-6 with 4-5 is about 40 dB at 100 MHz in a plug), and 1-2 with 7-8 least. S/FTP shield
  bonded at both ends, a jack with no magnetics, and a "not Ethernet" label on both ends. Skew between pairs (up to
  45 ns per 100 m by the standard) depends on the maker's twist rates: measure it and calibrate it out. DC between
  two pairs is not harmless to an Ethernet device: its "Bob Smith" 75 ohm terminations join the centre taps, so
  check a port's current before leaving it powered. Amplify before the cable: then 25 m of Cat6A (3.5-5 dB at 54-108 MHz) adds
  about 2 K. (meteor-passive-radar, 2026-12-15)
- **Two slots that feed one patch in two polarizations do not fit under it side by side: check that before solving.** A
  patch over 3 mm of air needs a slot about a fifth of a wavelength long to couple (11 to 12 mm at 5.8 GHz); the patch is
  18 mm. Each slot must lie under the patch, and couples best on the centre line that the other slot's also crosses. Slid
  along themselves until they cleared each other, plain slots reached 3 mm past the patch's edge with their ends 1 mm
  apart: -16 dB from port to port, cross-polarization 17 dB down, and a patch whose size no longer mattered. Dog-bone
  slots (a bar with a cross-bar at each end: 8 mm with 3.5 mm bars did what 12 mm plain did) fit under the patch when
  moved a little off the centre line as well, at the cosine of pi d / L in field; the resonance then followed the patch
  (270 MHz per mm on a sound mesh, which is frequency over effective length; 390 was read off a poor one), with 14 dB of return loss over 5 % and 92 % radiated. The ports were still joined at -18 to -20 dB,
  and moving the slots 1 mm farther apart changed that by 0.5 dB: each slot sat off the other polarization's centre line
  and coupled to it through the patch's electric field. **Give the pair a mirror plane**: one slot along the patch's
  centre line, the other across that line (a "T"). The first solve gave -44 dB between the ports and 5 dB less
  cross-polarization, and with the patch board misplaced 0.2 mm across the plane it was still -47 dB. Also from the same
  day: two tuning stubs whose ends came within 0.45 mm joined the ports at -15 dB before the patch did anything; look at
  the coupling far from resonance, where what is left is the feed's own. And arithmetic on a solved impedance, moved from
  the port to the slot along 14 mm of line with a guessed permittivity, had a stub's effect backwards (160 MHz the wrong
  way): put the port's plane at the element, or change one dimension at a time in the solver.
  (DroneSAR, `antenna/sim/element.py`, 2026-12-24; solved, nothing built)
- **Two dual-polarized panels that must not hear each other go corner to corner, or side by side with a metal sheet between; never back to back.** A panel throws its field
  sideways in the plane its field lies in, so H to H suffers one above the other and V to V side by side. Four patches at 5.8 GHz, 216 mm between centres along the track: V to V -50 dB; with a
  sheet half way that reaches 20 mm in front of them -57, the sending panel's gain and beam unchanged. 150 mm along and 150 mm up, no sheet: all four ways -59 or better. Back to back at
  150 mm: -28. One panel's solved near field gives any placement by reciprocity in seconds; full solves of two agreed within 1 dB. (DroneSAR, `antenna/sim/couple.py`, 2026-12-25; solved, not measured)
  - **Then solve the pair again with what stands round it.** Tubes, printed plastic, three boards, a heat plate and four leads took 6 of those 57 dB, the aircraft's rails and legs 1 more, no one part more than 2: a leak
    that far down is a sum of small waves, and each new surface adds one. What helped was the largest of them, over the sheet's front edge: 35 mm of sheet in front of the panels for 20 gave 5 dB back in every case,
    for 0.2 dB of gain. A figure for two bare panels had stood on six pages for three days. (DroneSAR, `antenna/sim/tol_solve.py`, 2026-12-28; solved, not measured)
- **Put flat dipole arrays that must not hear each other end to end along their dipoles, not side by side.** With 200 mm between the ends of two
  arrays 406 mm wide the coupling is -27 dB at worst, at 300 MHz, and -42 dB typically. What sets the gap is the loss of gain at the lowest frequency,
  not the coupling. (a private radio project, 2026-12-30; wire model)
- **Make a patch antenna's air gap out of a short spacer and shims.** Over 3 mm of air at 5.8 GHz, 0.1 mm more gap moves both polarizations down by about 30 MHz, on the finished
  panel and undoably; a bought spacer's own +-0.1 mm is a fifth of a 275 MHz band. Start 0.5 mm short with 0.5 mm of shims, so that both ways are open. (DroneSAR, 2026-12-25; solved, not measured)
- **Give a patch antenna's feed a path to ground at DC, and print on the board that it is there.** Slot-fed patches leave the line floating, and dry wind or a rotor can charge it. A thin line a quarter wave
  long from the jack to a ground via (0.25 mm wide, 8 mm at 5.8 GHz) costs nothing in the band. Without the note somebody rejects the board with an ohmmeter. (DroneSAR, 2026-12-25; solved, not measured)
- **Choose an array's size from the feed as well as from the beam.** Three columns of patches gave the asked-for 25 degrees,
  but a feed that splits one to three needs a 106 ohm line 0.22 mm wide on 0.5 mm laminate, at a maker's 20 % of track
  width, and its three paths are equal only by arithmetic. Two and four columns split in two each time: equal by symmetry
  at every frequency, and mirrored pairs cancel each other's cross-polarization. And put the feed lines' loss in the gain
  before choosing the laminate: to eight patches at 5.8 GHz, 2.2 dB on 0.8 mm FR-4 and 0.8 dB on 0.5 mm RO4350B, each
  counted twice in a radar. (DroneSAR, `sim/antenna_plan.py`, 2026-12-24; textbook models)

- **Ask how far the platform leans before choosing an antenna's gain: more elements put a null inside the lean.**
  An antenna for all round the horizon gets its gain by narrowing its beam in height, and a mast on a float leans. One
  pair of slots in a short waveguide: 2.2 dBi upright and still -0.6 dBi in the worst direction at 20 degrees of
  lean. Two pairs: 4.0 dBi upright, -6.1 at 20 degrees. Three pairs: 5.7 dBi and a null. Turn the solved pattern with
  the mast, for every direction of lean and every bearing, and count the polarization that no longer lines up. For
  plus and minus 20 degrees no such antenna can promise more than about 1.7 dBi, whatever it is made of, so the
  shortest one was the right one. The first design had been tuned for gain before anyone asked for the lean.
  (a private radar receiver board, 2026-12-24; simulated, nothing built)
- **A wire-outline model gets a flat plate antenna's match right and misses how its gain varies round the plate:
  quote least, mean and most over azimuth, never one number.** A 300 x 90 mm elliptical dipole was modelled as wires round
  its outline (NEC2) and then as solid copper on 0.8 mm FR-4 in a field solve on three meshes (2.5, 1.5 and 1.0 mm,
  curves on one line). The match agreed: VSWR at most 2.4 against 100 ohm from 400 to 1300 MHz in both. The gain toward
  the horizon did not: the wire model's one figure of 0.6 dBi at 1300 MHz was -1.3 dBi edge-on to the plate and +2.1 dBi
  face-on, and at 1000 MHz the solve gave 2.5 to 4.2 dBi. A plate 0.3 wavelength wide is no longer a wire. The link
  budget takes the least. (a private antenna study, openEMS 0.37, 2026-12-30; simulated, not measured)
- **For an antenna worn on the body, solve it beside a block of tissue, and move the antenna as well as the block.** A
  book figure for body loss says nothing about where to wear the radio. A 140 x 40 mm blade on a 60 x 30 x 140 mm metal
  case, 20 mm in front of a 300 x 200 x 500 mm block (relative permittivity 42, 0.9 S/m), at 500, 700 and 900 MHz:
  - alone: about +2 dBi mean round the horizon;
  - blade beside the block: -4.2, -1.7 and -2.7 dBi mean round the horizon, -13.9, -16.7 and -34.5 dBi in the worst
    direction (through the block);
  - blade above the block's top edge: -1.1, +0.3 and +0.6 dBi mean, -4.8, -4.6 and -3.7 dBi worst.

  So wearing it high is worth 2 to 3 dB in the mean and 9 to 31 dB in the worst direction. A block is kinder than a
  person, with no arm, hand or head: keep the literature's loss for the budget and use the solve for the difference
  between positions. (a private antenna study, openEMS 0.37, 2026-12-30; simulated, not measured)
  Corrected on 2026-12-30: this rule first gave -21 to -25 dBi beside the block and -12 to -18 dBi above it for the worst
  direction. The far-field step had been given its centre in millimetres where it wants metres
  ([field solves](../simulation/field-solves.md#what-the-solver-gets-wrong)).
  **Do not tell a user where to hold a radio from the current at one frequency.** On 300 mm of blade and radio the current is largest beside the plug at
  400 MHz; at 900 MHz the case carries a second maximum 75 mm further down, inside the hand. Solve the hand in two places instead. (a private radio project, 2026-12-30;
  simulated)
- **Look up two makers' largest board before choosing a printed antenna's size, and bend the longest element back at its tips if it is a little too
  wide.** Standard limits on the makers' pages: OSH Park 406 x 559 mm, Eurocircuits 580 x 425 mm but only 8.75 dm2 without an inquiry, JLCPCB 670 x
  600 mm, DigiKey's board service 254 x 254 mm. A 440 mm dipole with its last 21 mm bent back at each end fits into 406 mm, and a wire model gives it
  the same gain. (a private radio project, 2026-12-30; simulated)
- **Never tune a printed antenna on VSWR alone: print efficiency or gain beside it.** A log-periodic array on FR-4, too short for its lowest
  frequency, showed VSWR 2.1 there, with 25 % efficiency and -10 dBi: the laminate's loss was the match. A lossless model of the same array showed
  VSWR 138. (openEMS 0.37 and NEC2; a private radio project, 2026-12-30; simulated)
  A bench test has the same blind spot: with a cable beside a dipole that took 4.3 dB from one direction, the VSWR changed by 0.26 at most. A plan that
  watches only the analyzer while the cable is moved passes it. (a private radio project, 2026-12-30; simulated)
- **Tune a matching network for the power delivered, not for VSWR, and check the circuit once against a full field solve.** Lines chosen for the best
  VSWR on 0.8 mm FR-4 gave 3.2 in the field solve against 2.65 in the circuit, with 6 to 16 % of the power turned to heat (41 % at the lowest
  frequency). Five small corrections fitted to that one solve (line 4.6 mm longer, open stub 3.5 mm shorter, 1.3 nH, 0.03 pF, 0.02 pF) brought the
  circuit's error in the reflection from 0.175 to 0.042, and the next choice was made with them. (openEMS 0.37; a private radio project, 2026-12-30;
  simulated)
  A circuit that tunes a feed line sees the feed line's loss only. One promised at most 1.3 dB from 300 MHz up, and the field solve gave 3.1 dB at 300,
  because the radiating strips heat too. Write beside a predicted loss what it leaves out. (a private radio project, 2026-12-30; simulated)
- **Before trying other matching parts on a solved impedance, make the circuit reproduce the solve that has the real parts.** The solver's port sat 12
  mm of 50 ohm line below the coil. With the parts added at the port, the circuit said VSWR 7.7 where the full solve had 2.6, and that a coil alone was
  as good as coil and capacitor. With 14 mm of line between them it met the solve to 0.018 in reflection from 300 to 1300 MHz (0.25 without the line),
  and the coil alone came out at 3.9 against 2.4. A line of 1/13 wavelength is not short for this purpose. Let the script refuse to go on when the two
  disagree. (a private radio project, 2026-12-30; simulated)
- **A fast stand-in for the field solver has to carry the material's loss before it can rank designs.** NEC2 wires with a complex inductive load for
  the slab and a shunt conductance on the feed line went from "useless below 350 MHz" to within 0.4 of the field solve's VSWR over an octave. One
  evaluation takes 0.3 s against 20 to 60 minutes. (PyNEC; a private radio project, 2026-12-30; simulated)
- **Look at the centre of the reflection curve before its peaks.** The mean of the reflection over the band gave 38 ohm + 3 nH at once: a wrong line
  impedance and the feed pin's inductance, two separate remedies. A plot of VSWR shows only the peaks. (a private radio project, 2026-12-30;
  simulated)
- **When a wideband antenna has narrow spikes, split its far field by symmetry before tuning anything.** If the structure should look the same after
  half a turn, take the part of the field that has the wrong sign under that turn: `(E(phi) + E(phi + 180)) / 2`. In a printed log-periodic array fed
  by a cable along one strip, that part held 25 to 43 % of the power at the spikes and 1 to 3 % between them. The cure was a dummy cable on the other
  strip, not another size of anything. A wire model with an ideal feed line cannot show such a mode: it promised VSWR 1.7 where the field solve gave
  5.4. (openEMS 0.37, NEC2; a private radio project, 2026-12-30; simulated)
- **Two crossed linear antennas with one radio on each port are not polarization diversity.** Each radio has one slanted antenna: 3 dB lost toward an
  upright or a level antenna on every link, and the link itself when the other antenna leans 45 degrees the wrong way. The 3 dB had been missing from
  every range for a day. Ask of every link in a budget which polarization each end has, and what happens when one end leans. Ways out: the better of two
  ports chosen for each radio (never more than 3 dB), or a 90 degree hybrid (circular, a steady 3.5 dB with a real part). (a private radio project, 2026-12-30; computed)
- **Behind a 90 degree hybrid, what two antennas reflect goes to the other port, and what they couple into each other goes back to the sender.** The
  port that listens gets half the sum of the two reflections, whatever the coupling (matrices, 500 random pairs). So the sender's reflected-power trip
  no longer sees a missing antenna, and the listener gets the power: of 16 W, 3.5 W with one antenna open and 10.5 W with both cables off, where its
  limiter bore 1.2 W. Three boards had to be prepared before the part could be fitted; the first note had said "no change to any board". (a private radio project, 2026-12-30;
  computed)
- **Ask in the first hour which way the partners' antennas stand, and write the plain arrangement down before a clever one.** Two antenna boards were
  crossed at 45 degrees to serve upright and level antennas alike. It cost 3 dB on every link; a hybrid to cure it was studied, parts were priced and
  two boards prepared for it. Then somebody asked how the other antennas stand: all upright. Two upright boards, one above the other, give the 3 dB
  back and need no part. (a private radio project, 2026-12-30)
