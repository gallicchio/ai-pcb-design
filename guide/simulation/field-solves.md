# 3D field solves and S-parameter cascades

openEMS and the cascade of solved pieces with part files.

## Running a believable 3D solve

The tools are `CostasLink-FMC/sim/launch` (openEMS: `launch_fmc.py`, `endlaunch.py`, `launch_ab.py`, `launch_dry.py`) and
`sim/aslaid` (`chains.py` section by section, `cascade.py` the chains whole, `rf_board.py`). What a night of them taught (CostasLink-FMC, 2026-11-26):

- **Check in the first minutes that the port is driven:** the energy non-zero and rising, and no "Operator::CalcField
  Excitation: Warning, no excitation properties found". An older script's `excite_amp=1` is swallowed by the newer
  openEMS's `**kw` (it is `excite=1`) and the solve runs for hours on nothing. (CostasLink-FMC, 2026-11-26)
- **Trace every "Unused primitive" warning to its primitive** before trusting the result: set the geometry up and run
  it for two time steps with one feature taken away at a time (`launch_dry.py`); the warning that goes is the one.
  Harmless: a fence via that lands inside the absorbing boundary; a 0.02 mm sliver standing for "no taper". Fatal: a
  dielectric cylinder given a priority above the coax port's own conductors (PTFE at 56, the port at 40), which left
  the port with no centre conductor. Order: board metal, then a dielectric that bores through it, then the port's
  conductors, then pins. (CostasLink-FMC, 2026-11-26)
  - When taking away a whole class of features each clears the warning, **bisect box by box**. Skipping boxes
    [0, k) or [j, N) can only make the warning go, never come, so two binary searches find the pair in about ten
    two-step runs. Then **ask openEMS what it actually made metal**: `Run(..., setup_only=True, debug_pec=True)`
    writes `PEC_dump.vtp` (read it with `vtk`), and the suspect counts its PEC edges against its mirror image. The
    end launch's warning needed the top pour and one pad via together, and that via had 2016 vertical edges like the
    other five: harmless.
  - Name no helper script after a standard module (`bisect.py`): numpy imports `bisect`, and finds yours first.
- **A solve's result goes into the simulation record the day it lands**, with the file it came from. The end
  launch's −15.1 dB, which the board's antenna jacks rest on, was in no document until the README needed it. (CostasLink-FMC, 2026-11-26)
- **The smallest cell sets the time step for the whole solve.** Merge mesh lines closer than about 0.02 mm (two
  lines 8 µm apart, a coax radius beside a smoothing line, cost a factor of 2.5), refine only where fields bend and
  grade outward from there (the end launch went from 18 M cells to 5 M). (CostasLink-FMC, 2026-11-26)
- **An energy that stalls (−32 dB for an hour) is a resonance that is not draining**; the step limit ends the run.
  Say so beside the result. (CostasLink-FMC, 2026-11-26)
- **Test a suspected cause with a coarse A/B pair before redesigning**: the geometry as drawn and the same with the
  cause removed (the pin's stub: −4.2 against −11.2 dB). It turns an explanation into a measurement. (CostasLink-FMC, 2026-11-26)
- **When an array matches worse than its element, solve apart the three things that can do it:** the mesh (one element on the array's own), the neighbours (all elements driven, no feed), and the feed
  alone, from its jack and then from its ends. Joined as a two-port they gave the solved whole back within 2 dB, and a trim then costs a second of arithmetic where a solve costs twenty minutes. A circuit of
  ideal lines had the same feed 10 dB wrong at the band's edge and sent the first trim the wrong way. (DroneSAR, `antenna/sim/join.py`, 2026-12-25; solved)
- **When EM and circuit disagree, first change the circuit, then the EM.** (DroneChirp, 2026-11-26)
  - Rebuild the circuit with the solver's assumptions.
  - Then run EM variants, each removing one suspected path: no stubs, extra stitching, ideal inductors, no pads.
  - Have each variant dump frequency-domain fields at the frequencies that disagree.
- **Each solved element becomes a library entry:** a Touchstone file, a compact model and the geometry that made it.
  The circuit models read them, and the as-laid chain is assembled from them. (DroneChirp, 2026-11-26)
- **Each solve takes 3-5 hours at 5 threads, so queue them.** Dry-run every model (mesh grading, PML, ports on
  copper) before it queues, and give each solver its own PID file. (DroneChirp, 2026-11-26; DroneChirp-TXR and
  DroneChirp-ECP5, 2026-11-25)
- **Solve a frozen copy of the board, and take a window's place from the plan, not from typed coordinates.** A crosstalk solve of four runs read
  the live board file while a build was rewriting it, so its ports came from two different boards; it was thrown away. Later the same
  window, typed in millimetres, pointed at empty copper after the tracks were reordered ("no track crosses edge x0"). Copy the board
  file first, name the copy in the run (`EM_BOARD=`), and compute the window from the net's own via. (BenchRF, 2026-12-23)
  **Before a result is quoted, compare the copy with the board to be ordered.** One copy was from before the last routing pass: its radio lines were the finished ones, the ground beside them was not.
  Solved again on the finished copper, one matching capacitor of a power stage changed (0.5 to 0.6 pF). Keep the board file's hash with each result. (a private radar receiver board, 2026-12-25)
- **A window's edge must not cut a part, a pad or a side arm.** An edge through an edge connector's ground leg made 1.3 dB of loss that is not there; the window drawn wider then cut a splitter's
  second arm and lost 2.5 dB. Whole, the piece loses 0.02 dB. Let a window have corners cut out of it, and list what crosses its edge before the solve: planes, and lines that end in a port. (a private radar receiver board, 2026-12-25)
- **Give a result its model's fingerprint, never only a name.** A script kept "result.npz if it is there" and showed the fields of the antenna before last. Hash the geometry, the mesh and the ports into the
  file's name or a key beside it. (a private antenna project, 2026-12-25)
- **A shape's drawing function must give the mesh both its ends.** One for polygons passed on the near end only, so an enclosure's far edge lay between mesh lines and was not there: the gain was off by up to
  0.8 dB in a model that looked right. What found it: the mirrored case, which must give the mirrored answer. Solve one such pair in every antenna model. (a private antenna project, 2026-12-25)
- **On a shared computer, solve small windows of the board, two threads each, side by side.** The whole 53 x 11 mm board on ten threads crawled beside other
  work. Six windows, one to a match, took 40 s to 3 minutes a port and did about three times the work. Keep the whole board for the question that needs it: what leaks from
  one end to the other. And keep mesh lines a sixth of a step from each copper edge, not midway: midway falsifies a line's impedance by several ohm.
  (RabbitEars, 2026-12-24.)
  Before adding solves side by side, compare the total rate, not the count of cores: one openEMS solve on 4 threads ran at 75 to 133 million cells/s
  alone, five together at 28 to 39 each, 140 to 190 in all (32 cores, others' jobs running too, so the ratio is rough). (openEMS 0.37; a private radio
  project, 2026-12-30; measured)
- **Run the board's design-rule check on the shared geometry before the first long field solve.** Generator and solver drew from one geometry file.
  The first DRC found the feed line's bend overlapping a ground land of the edge connector by 0.4 mm; the solver had been running on the same short
  for 5 minutes and said nothing. A test in the geometry file itself, the distance between copper of different nets, now stops both. (KiCad 10.0.7,
  openEMS 0.37; a private radio project, 2026-12-30)

## A stable FDTD recipe

Tools: `sim/em_lib` (lines, launches, vias, footprints; Touchstone files plus `compact.json`), `sim/em_region`,
`sim/em_stubs`, openEMS 0.37 in `~/.local/micromamba/envs/em`. The late-time-growth causes are under "openEMS late-time growth, the usual causes"; this is
what else a long weekend of solves taught. (DroneChirp, 2026-11-26)

- **The recipe that decayed monotonically to -90 dB** on a 6-layer board window: PML_8 on all six sides, in air
  (top and bottom too), with no small metal in or touching the PML; copper through a 2 mm buffer with the vias
  kept inside it; only uniform planes extruded through the PML; a DC-free Gaussian; the default time step; a mesh
  grading ratio of at most 1.3 between neighbouring cells. Proved by a thru line's S21 settling to its line loss,
  and energy falling to -90 dB. (DroneChirp, 2026-11-26; DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **openEMS late-time growth, the usual causes:** (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - lumped elements with L or C in series (use plain R, or a parallel L||C);
  - small metal (vias, pads, fill edges) inside the boundary's outer 8 cells;
  - dispersive (Debye/Lorentz) dielectrics with a pole near the time step;
  - MUR next to dielectric slabs;
  - sliver cells or mesh ratios above about 1.4.

  Bisect one change per run on a small window, and dump the late field to see where the growth starts. The proven
  fix is the recipe above.
- **openEMS: keep small metal out of the boundaries.** A board region whose planes ran into the
  side PMLs decayed to -45 dB and then climbed back to 0 dB, which is a late instability that wastes hours. What
  may cross a PML is in the recipe above. Watch each run's energy, and abort automatically if it
  climbs 20 dB above its minimum. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Use `dc_free=True` for every run, and never read a DC-free run at low frequency.** A conductor with no DC path
  to ground (an SMA's centre pin and line) holds a static charge from a Gaussian with DC content, and the energy
  plateaus. But a DC-free pulse has almost no energy below about fmax/30 (about 0.2 GHz on these runs), so its
  S-parameters there are noise: a launch's S11 read -30 dB at 10 MHz against a true -69 dB. Either run a second
  pulse that carries DC for the low band, or fit a lumped model in band and cross-fade it in below.
  (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25; DroneChirp, 2026-11-26)
- **openEMS takes every core unless told.** `FDTD.Run(..., numThreads=N)` defaults to all of them. On a
  shared machine always pass it, and nice the job. (meteor-passive-radar, 2026-12-15)
- **A file named `ABORT` in the run's folder ends an openEMS solve cleanly, results and all.** (DroneSAR, openEMS 0.37, 2026-12-25)
- **Two mesh lines a millimetre apart cost a factor of 3-16 in run time.** The time step follows the smallest
  cell. Lines from neighbouring features (a tube edge 2 mm from a sheet edge) must be merged: keep the feature
  lines, drop any other line closer than the fill spacing, and drop feature lines closer than about 2 mm. (meteor-passive-radar, 2026-12-15)
  In a mesher of your own, do not turn the borders of refinement zones into mesh lines: beside copper edges they made cells of 0.09 mm. A cell size
  that grows by 0.25 mm per mm away from the zones, with lines pinned only to copper edges, made the smallest cell 0.19 mm, which about doubles the
  time step. (openEMS 0.37; a private radio project, 2026-12-30; dry runs)
- **Print the smallest mesh step before the run, and end ports ON existing lines.** A port edge 0.3 um beside a mesh line set
  the time step of the whole model: 0.56 fs, so 260,000 steps covered 0.15 ns of a 2.6 ns pulse and nothing came out. With
  the port's edges moved to the nearest lines the step was 111 fs, and the same 1.5 million cells finished in 7 minutes. openEMS's hint is "the timestep seems to be
  very small"; stop there. (openEMS, a private radar receiver board, 2026-12-23)
  The other way round is as bad: a port at 0.23055 mm beside a line rounded to 0.2306 lay on no line, and openEMS 0.37 integrated its current round an
  empty loop: voltage normal, current 1e-19, no warning. Let the script assert that both faces of a lumped port lie on mesh lines to 1e-9 mm (a
  tolerance of 0.2 um had let this pass), and look at the port's current after the first minute. (a private radio project, 2026-12-30)

## Ports in a field solve

- **Keep a port's plane off the absorbing boundary.** An early stability test was invalid because its port sat on the
  MUR plane. (DroneChirp, 2026-11-26)
- **Keep it off every pad.** A line port 1.0 mm in landed inside a filter's pad 0.45 mm away. The port measured a
  negative line impedance, and the S-matrix gained 3 dB. The tool now refuses a port plane off its track or within
  0.15 mm of a pad. Where a part's model attaches at its pad, use a lumped port there instead. (DroneChirp, 2026-11-26)
- **Check that both ends of every port touch copper, and look at every line's loss before joining anything.** A SOT-89's ground tab is
  T-shaped; the script took the edge of its bounding box, so the port ended 0.4 mm short of the ground leg. The solve ran without complaint and the amplifier's output
  line came out 22 dB down, 0.09 pF where a line should be. A direct line that loses more than a decibel or two is a wrong model until shown otherwise. (a private radar receiver board, 2026-12-23)
- **Terminate each undriven port in its own impedance,** not an assumed 50 ohm. Use the solved line's (53.7 ohm here)
  as the reference. (DroneChirp, 2026-11-26)
- **Read the impedance of the model's own line before believing a small reflection, and state every S-parameter in
  50 ohm.** A coarse mesh made a 50 ohm line 53 to 55 ohm, and that mismatch hid part of the launch in front of it: 22.5 dB
  of return loss was reported where a solve against a true 50 ohm gave 17, and the board was routed on the better figure. The
  model's coax is not 50 ohm either (48.3 here): the same solve read 33 dB in its own reference and 28 in 50 ohm. (BenchRF, 2026-12-23)
- **Check every result for passivity** (no |S| over 1, no gain) **and reciprocity** (S21 = S12 within about 1e-3)
  before anyone uses it. (DroneChirp, 2026-11-26)
- **Lines extruded side by side out of the model window become a semi-infinite coupled pair.** Their backward
  crosstalk saturates at Kb = (Ze-Zo)/2(Ze+Zo): -19 dB for a 0.35 mm differential pair (physical, since the board's
  pair runs on) and -58 dB for two lines 2.5 mm apart (an artifact, since on the board one turns away). (DroneChirp, 2026-11-26)
  - An S-matrix solved with every port driven (S = B A^-1) is immune, because the coupling sits beyond the port planes,
    in the cascade's lines.
  - Undriven ports' readings, and per-run sums of b/a, are not immune. Judge passivity on the full S only.
  - Fan the lines apart where the board does, or drive every port.
  - What the board's far end gets can still be read from one run: the constant part is the pair's Kb and the far end's own part stands in
    quadrature to it, so take the imaginary part of (far wave / through wave) and divide by the length. BenchRF's pair read a flat -36.5 dB at
    every frequency until this was done; the true far end grew with frequency, 0.00144 a mm at 6 GHz. (BenchRF, 2026-12-23)

- **Put a capacitor's port above the board, where the capacitor is, not between its pads in the copper's own layer.** Pour runs under a part to within a
  clearance of the far pad, so a 50 ohm port laid there was bridged by metal and measured 6 to 23 ohm, and the supply it stood on looked shorted. Two ends
  on the pads, a plate 0.2 mm above the copper and the port across a gap in it gave 50 ohm, and holds the body's own inductance (BenchPower
  `sim/field/window.py`, 2026-12-23, openEMS).
- **End a port where the pour begins, and balance the power at low frequency.** The same pour, from the other side: a port from pad to ground pad ran on over the pour
  that reaches in between the two. Past the line where its current is read, half its resistor stood on that pour: a load that is not on the board, 14 ohm to ground, and an amplifier's
  output corner lost 7 dB instead of 2. Every S-parameter was below 1, so passivity did not show it. The test that did: drive one port, add up what the others take, and look at 0.5 GHz, where
  a window without a resistor gives back everything. A share missing that is the same at every frequency is a resistor of the model's own; its ratio to a port's share gives its ohms. Then a
  check without a solve: no copper on the line where a port's current is read, and none of a third net within a cell of its sides. Pour keeps its clearance from the pads' corners, so between two pads it may stand
  level with their edge; the mesh rounded the port 0.04 mm outward on to it, a leak of 80 ohm from the resistor's middle. Draw a port narrower than its pads. (a private radar receiver board, 2026-12-25)
- **Let the script find every node of the mesh that two nets share, and stop.** Copper of two nets becomes one when the gap is under half a cell: with
  0.35 mm cells away from the parts, a third net's via joined 12 V to ground and nothing in the result said so. The check takes a second
  (BenchPower `Window.meets()`, 2026-12-23).
- **Before believing a loop's inductance, solve it with the supply's port alone:** the pour has to look like a capacitor. If it does not, take things out one at a time;
  each coarse window ran in 20 s and three of them found the cause that an hour of reasoning had missed (BenchPower, 2026-12-23).
- **A window with metal walls shorts every pour that reaches them.** Good for ground, wrong for a supply: end all other copper half a millimetre before the wall
  (BenchPower `Window(trim=...)`, 2026-12-23).
- **Copper that nothing holds keeps a little charge for ever, so an energy criterion never ends the run.** Stop by time, and write the tail at the driven port
  into the result (BenchPower, 2026-12-23).
- **Cut a window where the line is plain: not through an opening in the plane, and with every layer that joins its nets.** Two "faults" were the window's own. A cut
  through the opening under a resistor made the port's line 70 ohm, and a switch's pad seemed to reflect -15 dB at 1 GHz; cut 0.2 mm further on it was -39. A
  window without the third layer left a pull-up supply in two pieces, and the synthesizer's pin seemed 7 dB mismatched. Look at the port's own impedance and
  at every net's pieces inside the window before believing a bad figure. (BenchRF, 2026-12-24, openEMS)

- **Ask every passive port of every solve for its own resistance: voltage over current must be -50 ohm.** A 50 ohm port
  0.2 mm wide fell between two mesh lines, 0.29 mm apart there: openEMS 0.37 left it out and said nothing. All else in that solve was
  right; the figure at that port was 15 dB low, which looks like a design that has changed. Two guards: an assertion after the mesh is
  made, that each port's box holds a mesh line along both of its sides; and one pass over all stored solves, 159 passive ports, that prints
  those which do not read -50. One was absent. (Ports that hear less than -50 dB read other values and are sound: there the current is
  the stray field's.) (DroneSAR-C, 2026-12-28)
- **Count the vias that no mesh line meets, after meshing, and stop on the first.** A barrel of 0.25 mm between two lines 0.3 to 0.5 mm apart is not in the solve, and
  openEMS says nothing. Windows with 0.15 mm steps had lost none of 323; coarser ones had lost 137 of 722 round three shield cans and 162 of 281 in a strip across the board. What it did hung on the
  question. Four test lines on a coupon seemed to lose 0.3 dB at 9 and 10 GHz, as the ground beside each fence, without its outer row of vias, was a duct open from 8 GHz (a quarter wave across);
  a can's ring moved by 4 MHz, and the loop gain round its amplifier by 0.6 to 1.8 dB. Stand a lost barrel on the nearest crossing of two lines as a wire, put that choice into the result's name, and
  solve again whatever a decision hangs on. Compare two such runs by their raw signals over the same time: a fit to a record cut short invented 17 dB. (DroneSAR, 2026-12-29)
- **Rehearse a measurement on solved data before the board is ordered.** The coupon's rungs were solved whole, jack to jack, and put through the same thru-reflect-line sum as the analyzer's files will be: it gave back the line that was put
  in up to 8 GHz and nonsense at 10, the frequency the coupon is for. The cure was one more row of ground vias: no strip of ground wider than 3 mm without one at 10 GHz. (DroneSAR-X coupon, 2026-12-29, computed)
- **A layer thinner than a mesh step needs lines on both faces and in its middle, and a test that they are there.** A 0.1 mm absorber sheet under a metal cover had
  a line at its face and one at the cover; the mesher merged the two, half of the sheet's only cell was metal, and the solve said that the sheet did nothing (quality of the ring unchanged). The formula 1/Q = mu'' t / h said 5.5, and
  that is all that made it look wrong: with the lines in place the ring was gone. Assert after merging that every height asked for still has a line, and hold a cure's effect against a hand formula before believing "no effect".
  (DroneSAR, `sim/field/fieldmodel.py`, 2026-12-29)
- **Balance the power of every solved section: a lumped port takes in whatever copper lies in its box.** A port drawn
  between the two pads of a choke stood over a ground via: a tenth of its box was ground copper, which put 73 ohm
  from the line to ground that is not on the board. The section's loss came out 2.4 dB more than its resistors explain,
  and nothing warned. What found it: for each driven port, the power reflected, plus what arrives at the other ports,
  plus what the model's own resistors take, against what went in. That section lost 80 to 93 %; the 27 others closed
  within 4 % (25 % at 9 GHz, where copper and radiation take their share). Make it a test that fails the build, with
  two more: the same pair of ports solved both ways must agree (here within 8 %), and no lumped part may lose more than
  a set share of its value when snapped to the mesh (ask the solver's geometry which cells of its box are metal). A
  part that sits over a via is better drawn as a part of the model (its R, L, C in the box) than as a port.
  (a private radar receiver board, 2026-12-24)
- **A lumped port has a reflection of its own: solve it alone, and read the waves on the line.** An antenna fed
  through a coaxial jack was reported at -24 dB of reflection; it was -10 to -13 dB. The port (resistors across the
  coax's end) and the coax as the mesh drew it were not 50 ohm, and the first figures were taken at the port against
  50. Solve the port into a line that ends in the absorber, and adjust the drawn conductors until the line itself
  reads 50 ohm on that mesh (here four 200 ohm resistors, and the pin and wall radii scaled by 0.75 and 0.93 on a
  0.45 mm mesh, gave 50.0). Then take the forward and backward waves from voltage and current on the line, not from
  the port, and print in every run the power on the line against the power the port reports: 0.998 to 1.000 is right.
  (a private radar receiver board, 2026-12-24)
- **Solve every corner before writing a tolerance or a correction rule down.** An antenna's probe was to be cut to the measured depth of its guide. Six of the eight corners (depth, slot, cut) gave -12 dB
  or better and the rule was written up; the seventh gave -9, as bad as no rule. Following 0.6 of the depth error gave -13 in all eight. The corners already solved showed it: thin guides
  preferred the longer cut, thick ones the shorter. (a private radar antenna, 2026-12-24; simulated, nothing built)

## What the solver gets wrong

- **Model a coupled pair by its coupled impedance, not as two single lines.** The DroneChirp circuit models built each
  leg from the single-line library, so a pair coupled at 0.15 mm on a 6-layer inner layer counted as about 107 ohm.
  The 2D solve says 82-87 ohm, and no gap reaches 100 with those widths. Solve the pair's own cross-section, coupled
  and uncoupled, and feed the eye and clock models per segment. (DroneChirp, 2026-11-26)
- **A constant-conductivity dielectric has the right loss at one frequency only.** Set for tan d 0.02 at 5.5 GHz, it
  acts as tan d 0.059 at 1.875 GHz and 0.44 at 0.25 GHz. Before you believe a gap between EM and circuit, rebuild the
  circuit with the solver's own assumptions (here the dielectric, and lossless inductors). That reproduced the EM within
  0.1 dB, and left one real gap. (DroneChirp, 2026-11-26)
- **A nearly lossless lumped inductor can make an FDTD run unstable.** openEMS ran stably with a decoupler modelled as
  0.02 ohm + 0.4 nH on one board's mesh, and diverged on the other's: the energy fell to -55 dB, then grew tenfold
  every 5,000 steps. (DroneChirp, 2026-11-26)
  - Model a sub-ohm decoupler as a short.
  - Run every job under a watchdog that stops it when its energy rises well above its minimum (25 dB here).
- **A shield can's walls drawn as zero-thickness sheets between mesh lines are silently dropped** (openEMS: "Unused
  primitive"). A day of GNSS-isolation runs had cans with lids but no walls, open on all four sides. Snap every
  zero-thickness sheet to a mesh line, and count the "Unused primitive" warnings against the primitives you expect
  to lose (CostasLink's rule above applies here too). (DroneChirp, 2026-11-26)
- **Model the copper as the CAD will build it:** removed unused pads, the fill clearances, and KiCad's via-join rule.
  An 0.85 mm ground via inside a 0.9 mm antipad can't be built. (DroneChirp, 2026-11-26)
- **openEMS's far-field centre is in metres, whatever the mesh's unit, and it is more than a phase reference.** A patch
  antenna's model gave `center=[0, 0, 3]` meaning 3 mm. The radiated power came out negative, the directivity with it, and
  the efficiency as -73 %: each face of the near-field box takes its outward side from that centre, and a centre 3 m above
  the box turned the top face, where a patch sends nearly everything, inside out. The patterns computed from it were wrong
  too, and looked plausible. Given in metres: 10.6 dBi and 89 %. A negative power or an efficiency over 100 % is a fault of
  the model, never something to take the absolute value of. (DroneSAR, `antenna/sim/element.py`, 2026-12-24)
- **The absorbing layer is inside the box: count the air from its inner face.** `PML_8` takes the outer eight cells of the
  mesh. A model with "22 mm of air to the boundary" and coarse cells of 2.1 mm had 5 mm of air between its boards and the
  absorber, a tenth of a wavelength, and the absorber took reactive energy: the ports reflected only -1.1 to -1.5 dB far from
  any resonance, where nothing should be absorbed. Make the box the air you want (a quarter wavelength at the lowest
  frequency of interest) plus eight coarse cells, and print the distance from the structure to the absorber's inner face in
  the dry run. (DroneSAR, 2026-12-24)
- **Ask for the far field at all frequencies in one call.** `CalcNF2FF` writes its result to one file in the run's folder and
  reads it back next time; a second call for another frequency stops with "Frequency array does not match", after an
  eleven-minute solve. Pass the list, with `read_cached=False`. And split a solve script so that its working-up can be run
  again on the kept fields: the three runs that died there were saved by a ten-second second pass. (DroneSAR, 2026-12-24)
- **If a dimension changes nothing, the model is not doing what the drawing says.** A slot-fed patch was solved at 18.0 and
  18.6 mm and gave the same match, coupling and impedance to an ohm across 1.8 GHz. The slots, 11.5 mm long and slid 6.5 mm
  along themselves to keep the two polarizations' slots apart, reached 3 mm out from under the patch and were radiating by
  themselves. The match looked excellent (14 dB over 5 %). Vary the dimension that should set the resonance before tuning
  anything else, and draw the copper from the solver's own primitives before a long run. (DroneSAR, 2026-12-24)
- **Move the structure a fraction of a cell before tuning to a percent: the mesh may be what moves the answer.** A patch's
  match at 5.8 GHz missed two straight-line estimates by 50 MHz each, then moved 90 MHz when the patch was displaced
  0.2 mm, which no patch does. Every metal edge had its two lines (a third of a cell inside, two thirds outside), but
  `SmoothMeshLines` had put a third between them in some cases and not in others, and with one there the metal is in
  effect larger. With such lines taken out, the same copper matched 80 to 150 MHz away from where it had. So print the
  lines within a cell of each resonant edge for every case, and solve one case on a finer mesh before spending solves on
  the last 1 to 2 % of a frequency. (DroneSAR, `antenna/sim/element.py`, 2026-12-24)
- **Print the largest step between neighbouring cells, and look where a line's edge is.** `SmoothMeshLines` leaves alone any gap already under the largest cell allowed, however sudden the
  step (the usual limit is a ratio of about 1.4). A cell of air 1.7 mm high beside board cells of 0.17, right under the microstrip, moved every slot by 10 to 16 ohm, made a jack's transition read 19 dB for
  15 and a feed 22 for 16, the same on two meshes, and sizes were tuned on it for a day. Lines of your own that grow by 1.4 cured it for 5 % more cells.
  (DroneSAR, `antenna/sim/solve_panel.py`, 2026-12-25; solved, nothing built)
- **Print every copper edge that has no mesh line of its own.** A mesher that merges close lines drops an edge without a word: a 1.12 mm line was solved 0.9 mm wide until a dry run listed the
  edges. (DroneSAR, 2026-12-25)
  **In a finite-difference solver written for a line's cross-section, put a grid line on every edge of a conductor.** With an even grid the same 50 ohm line came out at 47 ohm. This holds for a solver
  whose metal ends on a grid line; for openEMS this page asks for lines a little to each side of an edge ("On a shared computer", "Move the structure"). Hold a solver
  of your own against a formula first: a bare microstrip came within 0.5 % of Hammerstad and Jensen. (a private radio project, 2026-12-30)
- **An efficiency from the far field is noise wherever the port accepts under a few percent of the power: print the
  accepted fraction beside it.** Efficiency is radiated power over accepted power, and far from resonance both are small.
  A lossless strip dipole in air (150 mm; it resonated at 926 MHz with 72 ohm and 2.1 dBi, as theory says) read 0.50 at
  300 MHz and 1.50 at 400 MHz, where it accepted 0.5 % of the incident power; 0.92 at 500 MHz (2.9 %); and 0.96 to 1.03
  from 600 MHz up (7.7 % and more). That was at an end criterion of -50 dB; -40 dB was worse. Keep such a lossless anchor
  in the same script as the real antenna (its efficiency must read 1), run to -50 dB, and do not quote an efficiency
  where the anchor's is off. (a private antenna study, openEMS 0.37, 2026-12-30; simulated)
- **When a model is laid into the solver by swapping axes, check its handedness.** (u, w, v) to (x, y, z) is a mirror image, (w, u, v) is not. One
  board of a crossed pair was solved mirrored and the other not, and the layouts then have to be mirror images too. A reflection changes neither gain
  nor match, so no result shows it. The test is the cross product of the three axes, on both sides of the interface. (openEMS 0.37; a private radio
  project, 2026-12-30)

## Whole-chain S-parameter cascade

- **A cascade of windows knows only what one window holds: solve two neighbouring jacks in one window before you quote isolation.**
  BenchRF's chain of 82 windows held one jack each and gave 48 dB between the worst two routes at 6 GHz. Two edge-launch SMA jacks 14 mm apart,
  solved together and driven at one coax, gave -47 dB out of the other's coax at 6 GHz, -60 dB at 3 GHz and -70 dB at 1 GHz, whatever is routed. Add it to the
  chain as amplitudes in the worst phase, and call that row an upper bound. Two such solves differ by up to 2 dB at one frequency, 60 dB down: say so. (BenchRF, 2026-12-24, simulated)
- **Find a leak's way with barriers in the model before you name its cure.** Block all the air above the board half way between the two parts, then all the air round it, then
  cut the board through as well; each run says what the rest carries. On BenchRF twelve what-if ground vias had changed nothing, and the agent wrote "it goes through the air, no
  copper cures it". A day later the barriers showed the reverse at 6 GHz: with all the air blocked the leak fell by 2 dB only, because a 3.3 V plane carried it
  ([the plane's rule](../rf/lines-launches-and-layout.md#ground-supplies-and-isolation)). At 1 GHz it was the air (16 dB less). So ask at each frequency, and at each pair:
  between two jacks on the board's other edge it was the air at 6 GHz too. One failed cure rules out that cure, not the path. (BenchRF, 2026-12-25, simulated)
- **A solved transition goes into the circuit as an S-parameter block, and its S22 is not its S11.** A solve fed from
  the coax gives S11 and S21; for a reciprocal, nearly lossless 2-port, S22 = −S11*·S21/S21*. Taking S22 = S11 put
  the coax plane's phase on the line's side, and the launch's reflection met the LNA's at the wrong angle: 1.85 dB of
  error in the receive chain's gain. (CostasLink-FMC, 2026-11-26)
- **Clip the solved region out of the extraction.** A segment extractor does not see a zone of the signal net (the
  launch's taper) and would see the pad as a 1.2 pF plate; cut the net's copper at the block's port plane. (CostasLink-FMC, 2026-11-26)
- **Join a solved block where the solve's port was, and prove it with the block's delay.** The jack's block came from a solve whose
  port stood 8.4 mm from the board's edge; the chain took over at the end of the drawn launch, 4.8 mm in. So 3.6 mm of line was
  in the solve and in the extraction both, for a month, and moved the as-laid gains by 0.1 to 0.2 dB. The block's group delay
  gives it away in one line: 69 to 72 ps where the launch alone is about 50. Write the port's distance beside the file, and let
  the script that joins compare the two. (CostasLink-FMC, 2026-12-28; found by solving a plain line both ways)
- **De-embed a vendor amplifier file's test-board shunts when the board has its own.** Mini-Circuits' PMA3 files were
  measured on the test board with the reference circuit fitted ("no port extension"): its shunt parts at the pins are
  inside the file. Take them off (Y at each port minus the shunt's admittance, from the maker's measured part file, a
  measured stand-in where that is missing), or the board's own 0.3 pF counts twice: a 2 dB swing in the chain's
  comparison. (CostasLink-FMC, 2026-11-26)
- **Gate a whole chain on absolute gain, not on a difference of ripples.** A reference with lines between its stages
  ripples ±2 dB as the stages' small mismatches beat, at phases that move with every millimetre, and so does the
  board; two ripples compared give either sign. The gate that works: the as-laid gain no more than 1 dB below the
  makers' circuit at the pins less the path's own line loss (0.034 dB/mm at 5.8 GHz for 0.30 / 0.25 mm CPWG on
  0.21 mm of 7628), across the band. Report flatness beside it: a chain flatter than its amplifiers (it misses their
  gain peak by a mild mismatch) is not a fault where there is gain to spare. (CostasLink-FMC, 2026-11-26)
- **An eye from solved copper is only as good as the pins at its ends: look up each part's capacitance.** BenchPower's
  USB eyes had 5 pF at every chip and said "all parts at their worst". The isolator's sheet gives 19 pF at 240 MHz (14 at
  6), the switch's has a maximum beside its typical, and the standard lets a hub have 10. With those, a port with 20 mV
  to spare was 4 mV short. Judge each link by its own template (at a plug, or at a receiver, which needs half), and
  write "usual" and "all at their limit" as two results. (Found by Kimi, 2026-12-23)
- **A section-by-section check with 50 Ω ports misreads sections built round non-50 Ω parts** (an amplifier's 0.3 pF
  output match reads as 8 dB return loss between two 50 Ω ports). Use it to find copper faults (a 30 mm detour at
  67 Ω, a pad), and the cascade with the measured files to judge the chain. (CostasLink-FMC, 2026-11-26)
- **Ask each stretch between two devices for its own match, beside the chain's gain.** The gate on a whole chain asks for gain, and gain hides a reflection: about 10 % of the power turned back at each
  antenna jack cost 0.5 dB, and so passed for a month. That wave goes up the antenna's cable, and the antenna returns a little of it: a copy of every message, 16 dB down with a 14 dB antenna and short cables.
  The check by sections had existed since rev A, was in no gate, and read -300 dB on three sections after a change of the layout: a track that ended on another track's side counted as open. **A reading that no board can give is a
  fault of the check: chase it.** The cure moved no copper. The DC block and the amplifier's shunt coil are the match's two free values (100 → 1.5 pF, 18 → 2.7 nH: 11 → 22 dB of return loss). (CostasLink-FMC, 2026-12-29, simulated)
- **Calibrate the solver on the maker's own evaluation board before you let it move a power stage's match.** A stage that wants 2 to 5 Ω sees 0.2 nH as a shift of 5 to 8 % in frequency, and a
  lumped port at its pin adds about that much. A solve of a board as laid put a 3.0 GHz match (TQP7M9103, SOT-89) at 2.7 GHz and 10 dB of gain at the band's end, against 15 dB from the line
  model that had placed the parts. The data sheet has the maker's stack-up, line, land pattern, part distances and measured results for two bands: drawn from it and solved with the same ports (half a
  million cells, 23 s a port), both came out 0.2 GHz low too. One number, 0.2 to 0.26 nH taken off at the input pin, brought both to within 1.3 dB of the measured gain, and with it the board's
  match was at 2.93 GHz: one capacitor from 0.6 to 0.5 pF, no copper moved (a private radar receiver board, 2026-12-24).
- **The 50 Ω copper is laid first and never moved, so check it before the routing finishes.** Pour the planned copper's
  ground fills into a copy (`rf_board.py`) and run the cascade: a placement change is checked in five minutes, not
  after a three-hour routing. It found the demodulator 25 mm from its chain's end, the lines into fine-pitch pins
  falling back to 0.15 mm, the RF detector placed on the line, and the 45 mm interstage line. (CostasLink-FMC, 2026-11-26)
- **The as-laid chain's shortfall, localised by sections.** Terminating one section at a time in 50 ohm (jack to
  first LNA; PA to jack) and leaving out one shunt part at a time found in ten minutes what two days of whole-chain
  numbers had not: the PA's output shunt capacitor, copied from the maker's test board, costs 0.4 to 1.0 dB on a
  board whose own pad and line are already that capacitance. A maker's matching part is for the maker's board;
  make it a place and let the as-laid model say whether to fit it. (CostasLink-FMC, 2026-11-27)

## Part files and extraction traps

- **An amplifier's S-parameter file may already hold the parts of its application circuit.** The maker measures the part on
  its test board, with the trim capacitors and bias coils fitted (the header or a footnote names the board). Joining it
  to a solve of your layout with those same parts in counts them twice: 0.7 dB too low here. Leave the trims out of the
  solve you cascade, keep them in the one you judge alone. (a private radar receiver board, 2026-12-23)
- **Compare copper, not hashes, after a rebuild.** A refill starts its polygons at another corner, so a hash of the
  coordinates calls every window new. Carry a solved window over when the symmetric difference of the copper is nil on
  every layer and the vias are the same: 21 of 25 windows were. (a private radar receiver board, 2026-12-23)
- **Use the makers' measured passive files, and look at them before using them.** Murata's (SimSurfing: series-through,
  fixture removed, 50 MHz-20 GHz) showed: the LQW15AN 39 nH self-resonates at 5.0 GHz and the 27 nH at 5.6 (kilohms
  in band: good chokes); the LQW18AN 33 nH and the LQG15HS 18 nH are capacitive throughout 5-6.5 GHz; a GJM 1.5 pF
  block's series resonance is 7.45 GHz, not the 5.8 GHz guessed from 0.5 nH. Coilcraft's site answers scripts with a
  browser check: ask for its zips by hand (docs/TO_FETCH.md). (CostasLink-FMC, 2026-11-26)
- **Coilcraft's files end just above each part's self-resonance; its SPICE note says how to go on.** The 0402CS and
  0603CS S-parameter files and the lumped models in Document 158-1 stop at an "upper limit" (0402CS-39N 5.2 GHz,
  0603CS-33N 3.7 GHz), below a 5.8 GHz band. The model, Z = R2 + [(R1 + 1/jωC) ∥ (k√f + jωL)] (R1 is the capacitor
  branch's loss, not a shunt), reproduces the files to the digit, so it can carry the part above the limit: say
  "extrapolated" beside any result that leans on it. (CostasLink-FMC: at 5.8 GHz the makers' 0603CS-33N is 472 Ω
  capacitive, this board's Murata LQW18AN33N 481 Ω.) (CostasLink-FMC, 2026-11-26)
- **Never fill a missing part file with a self-resonance from memory.** Mine had the 0402CS-39N at 2.4 GHz and the
  0603CS-33N at 2.35; Coilcraft's data put them at 4.58 and 3.08. A part with no maker's data is a fetch-list item,
  not a guess. (CostasLink-FMC, 2026-11-26)
- **Two extraction traps.** A line that stops 0.1 mm short of a neck touches it through their round ends, and KiCad
  calls that joined; an extractor that joins only coincident ends calls it open (every section −300 dB). And a
  value parser that reads "1p5" as 1e-125 and "0p3" as 0: the letter is the decimal point. (CostasLink-FMC, 2026-11-26)
