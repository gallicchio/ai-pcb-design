# PCB coils and magnets

Spiral coils drawn in copper: their inductance, resistance and heat, and what their field can and cannot do to a magnet, to steel and to a conductor.

## PCB coils

- **PCB coils:**
  - Inductance of a planar spiral, from the current-sheet formula of Mohan et al. (IEEE
    JSSC, 1999): L = μ0·n²·d_avg·(c1/2)·(ln(c2/ρ) + c3·ρ + c4·ρ²), with d_avg =
    (d_out + d_in)/2 and ρ = (d_out − d_in)/(d_out + d_in); c = (1.00, 2.46, 0, 0.20)
    for a circle, (1.27, 2.07, 0.18, 0.13) for a square. Identical layers in series on a
    thin dielectric couple almost completely: four give nearly 16 times one layer's L.
    Check anything that matters with a field solver.
  - Resistance: count squares. The skin depth in copper is 66 µm / √(f in MHz): 210 µm
    at 100 kHz (35 µm copper is all used), 25 µm at 6.78 MHz (it is not), and the
    proximity effect between neighbouring turns adds more.
  - Q = ωL/R sets a resonant link's efficiency: at best
    η = k²Q1Q2 / (1 + √(1 + k²Q1Q2))², with k the coupling.
  - A coil is a heater: compute its temperature at its current, and limit duty in
    firmware.
  - Turn-to-turn and layer-to-layer capacitance set the self-resonance; stay well
    below it.
  - A coil is also a sensor: a magnet moving over it induces a voltage (Faraday). Size
    it before relying on it. By reciprocity the EMF is the coil's force per amp times
    the speed: about 3 mV for a 48-turn PCB coil under a pendulum bat (Halloween
    board), where a classic kicker's 1500-turn coil gives volts. A Hall sensor is
    usually the better position sensor; the back-EMF is a bonus.
  - **Void every plane under a coil, on every layer, with a margin.** A plane is a
    shorted turn: it cancels the coil's AC field (no wireless power through it),
    lowers the inductance, and brakes a magnet moving over it with eddy currents.
    - The coil's empty middle counts: electronics on a ground plane inside the winding are a shorted turn too.
      Put them beside the coil. A plane 4 mm outside the winding that never closes round it costs under 1 % of
      the inductance and nothing of the field 20 mm up (Hertz to Heart, 2026-12-23, `sim/physics/plane.py`;
      simulated, not built).
  - **A PCB coil's L/R is microseconds** (31.5 µH and 3.35 Ω is 9.4 µs on the
    Halloween board). Driven by an H-bridge at tens of kHz, its current follows the PWM
    square wave: amperes of ripple, and the heat that goes with it. Switch at hundreds
    of kHz, use 3-level PWM (ripple vanishes near zero mean current), or add series
    inductance.

## Power through the air to small tuned boards

All from Hertz to Heart (a 66 mm heart-shaped coil lighting battery-less 49 mm tokens), 2026-12-24; simulated in time with
the coils as drawn, not built.

- **Feed a series-resonant transmitter from a low rail, not through a resistor.** A half bridge on 5 V needed about 2 ohm
  added to hold the coil to an ampere, and burnt most of the power there. A 1.5 V buck and the coil's own 0.9 ohm give
  the same ampere, and no firmware can pass it: tank voltage, token current and heat are all bounded by the rail.
- **Few turns keep the tank's voltage off a child's fingers.** For the same ampere-turns it goes as the number of turns:
  155 V for 4 layers x 6, 18 V for 2 x 4, on the same outline. Make the worst tank voltage a check that fails the build.
- **In the US, stay under 490 kHz.** FCC 15.209 allows 2400/f(kHz) uV/m at 300 m below it and 24000/f at 30 m above, about ten
  times less field. Work out the highest resonance over the capacitor's and coil's tolerances, not only the nominal.
- **Give the transmitter and the token the same capacitor, from the same reel** (five in parallel in one, one in the
  other). Both are then off by the same share, and one sweep at the transmitter tunes for both.
- **A clamp on a token is a heater on bare FR-4: check its surface, not its rating.** Two SOD-123 zeners side by side,
  at 0.1 W each of an allowed 0.35 W, came to 65 C, because a part's rating is about its junction. Setting them 17 mm apart
  and lowering the rail gave 42 C. A sheet model of the copper as drawn (0.25 mm cells, one sparse solve, 5 s a
  panel) makes the 45 C limit a build check: `sim/physics/heat.py`. Do not spread the heat with a patch of copper
  in the coil's field without working out its eddy loss: it goes as the fourth power of the patch's radius.

## What a PCB coil's field can move

- **For a given outline and copper, the power a coil needs for a given field does not
  depend on its track pitch.** Finer tracks give more turns and more field per amp, and
  more ohms by the same factor squared. An 8 mm spiral through four layers (1 oz outer,
  0.5 oz inner) gives 5.3 mT per root watt at its centre, 0.3 mm above the copper, whether
  its tracks are 0.1, 0.127 or 0.2 mm (6.3 ohm, 3.9 ohm, 1.6 ohm): 5 mT costs 0.9 W each
  way. Choose the pitch for the supply voltage and the driver's current. Only more copper
  helps the power: 1 oz inner layers bring 5 mT to 0.6 W, six layers to 0.4 W. (calculated
  while planning three holiday boards, 2026-12-23, `sim/feasibility/film_pixels.py` in
  HappyBFieldDay; not built)
- **An air-core PCB coil moves a magnet easily and plain steel hardly at all.** The pull on
  soft iron goes as the gradient of B squared, so as the current squared: a 6 mm steel
  ball beside an 8 mm, 50-turn coil at 1 A feels 0.15 to 0.55 mN against 8.7 mN of weight,
  enough to climb a slope of 1 to 4 degrees. A 10 x 3 mm N52 disc over a 30 mm coil gets
  1 to 2 mN·m per amp of torque as a rotor, and a spinner's bearing needs 0.02 to 0.05.
  If the thing must move at tens of milliamps, put a magnet in it; a steel ball needs
  amperes in pulses and a level board. An induction rotor with no magnet (a foil shell
  in a rotating field of 0.2 to 0.4 mT) gets 0.2 to 1.1 µN·m at 5 to 35 W of coil heat,
  no more than its own friction.
  (calculated the same day, `sim/feasibility/` in HappyBFieldDay and EGGdyCurrents; not built)
  - A published attempt agrees: four-layer 26 mm PCB coils at 450 mA made about 1.5 mT and
    "were too weak ... to even hold a ferrous steel" ball of 20 mm; the builder went to
    magnet balls (J. Whittington, "Linear Clock", 2021, as read on 2026-12-23).
  - A steel sheet behind the board helps a coil: one maker's 12-layer PCB coil is rated
    12 mT bare and 20 mT with a steel back-plate (its data sheet, read the same day; not tried).
- **Limit the average power of each pixel of a coil array, not only of the array.** A small
  coil has almost no area to shed heat from, and its turns carry little heat outward: a fin model gives an 8 mm
  coil on 1.6 mm FR4 about 270 K per watt, so 20 K allows it 0.07 W, while the 64 mm array of 64 of them can shed
  1.8 W. One limit at the array's 1.8 W lets a single stuck or re-fired pixel climb by hundreds of kelvin. A
  one-shot alone does not help either: firmware can fire it again. A passive bucket on each column does both: the
  pin pulls down through a diode and a capacitor onto a Schmitt gate's input, a small resistor ends the pulse, and
  a resistor 150 times larger is the only way the capacitor recovers. Check it by searching every on and off time
  for the largest duty, with the gate's threshold limits and input leakage from its data sheet, and plant the
  fault of leaving out the diode (duty goes from 0.7 % to 51 %). (Happy B-Field Day, 2026-12-23,
  `sim/pulse_limit/pulse_limit.py`; simulated, not built)
- **An 8 x 8 array of four-layer spirals routes with no spare layer.** At 8 mm pitch, 0.127 mm track: row lines on
  the front and column lines on the back, both in the 0.5 mm slots between coils, one via in the gap where four
  coils meet and two in each coil's hole, and a SOD-123 diode on the back across that gap. KiCad's DRC is clean at
  7, 8 and 10 mm pitch. Give each coil a net of its own so that DRC holds it to its neighbours, and check its turns
  against each other with a script, because DRC does not compare one net with itself. (Happy B-Field Day, 2026-12-23,
  `sim/pixel_cell/pixel_cell.py`, KiCad 10.0.7; not built)
- **A spare disc magnet and a ruler are a calibrated field source.** On the axis of a 10 x 2 mm N52 disc the field
  is 20 mT at 10 mm, 3 mT at 21 mm and 1 mT at 31.5 mm, good to about 3 % from the grade alone. It measures a
  film's or a sensor's threshold with no coil, supply or bench. (Happy B-Field Day, 2026-12-23, `docs/FILM_TEST.md`;
  calculated, not yet tried)
- **Two crossed pairs of D-shaped spirals make a turning field on an ordinary four-layer board.** Phase A on the outer
  two layers, phase B on the inner two, each spiral following the current sheet that makes a level field in the
  middle: 0.14 mT per root watt 18 mm up from an 84 mm disc, against 0.064 for a ring of four round coils. The two
  phases come out within 2 % of each other in field, with through vias only; the inner one has 12 % more ohms, because JLCPCB's
  1 oz inner copper is 30.5 um thick, not 35 (their impedance calculator's guide, 2026-12). (EGGdy Currents, 2026-12-24,
  `sim/stator/winding.py`; calculated, not built)
- **Time the field from a Hall sensor under the magnet; do not just turn it.** A 14 g egg with a magnet across it stands
  on its end in 27 of 27 simulated runs with the field a quarter turn ahead of the sensed magnet, and in none of 27 open
  loop: it falls out of step as it tilts. Take the coils' own field off the reading first (1.9 mT per amp beside 5 mT of
  magnet). (EGGdy Currents, 2026-12-24, `sim/egg/`; simulated)
- **Put the Earth's field into the simulation of a loose magnet.** Small coils give it 0.1 mT, and the Earth's 0.04 mT of vertical field holds a
  north pole down: 14 of 48 such starts failed and 1 of 48 of the mirror image, which looked like a sign error until the Earth's field was turned round in
  the model and the difference turned with it. (EGGdy Currents, 2026-12-24, `sim/egg/starts.py`; simulated)
- **One three-axis Hall sensor cannot say which side a magnet is on.** A north pole to the left and a south pole to the right make
  the same field, so a display that "points at the magnet" is wrong half the time. Show a needle with a north and a south end,
  which is right for both. A test that brought either pole to eight sides found it. (EGGdy Currents, 2026-12-24,
  `firmware/test/test_board.c`)
- **Choose a small bridge's PWM frequency from its blanking and dead times.** The DRV8833 ignores its current limit for the
  first 3.75 us of a pulse. At 130 kHz a 0.33 A crest in 74 uH and a warm 6.2 ohm needs 4.35 us, so a chip at the low end of its
  limit (160 mV of 160 to 240) would clip it to 0.21 A; at 180 kHz the pulse is 3.3 us and never trips. Reckon with the warm coil and
  the lowest supply: with the cold one 130 kHz had looked safe. **That same blindness means the limit bounds no heat** (the next rule).
- **Make up for a bridge's dead time at both ends of a pulse.** Both switches are off for 0.45 us before the drive and again after it, and each time
  the coil's current holds the output a diode below ground. Firmware that added back only the first got 7 mA too little at every current: 2 % at
  0.3 A, a third at 0.02, and a turning field 1.3 times as strong one way as the other.
  Its inputs also swallow pulses under 0.45 us. (EGGdy Currents, 2026-12-24, `sim/power/power.py`; from the data sheet's
  typical times, not measured)
- **A chopper's current limit is not a heat limit; a small resettable fuse in the motor's own supply is.** The limit does not look
  for the first 3.75 us of a pulse, so firmware that went wrong at 200 kHz could put 4.2 W into coils "limited" to 2.1 W. A 0.125 A
  1206 PTC between the 5 V and the bridge bounds it at 1.2 to 1.5 W whatever the pins do. Its ohms (1.5 to 6) then belong in the
  duty, its hold current in the check of normal running, and the tripped part is itself hot (0.6 W). Two outside reviewers found
  the claim false. (EGGdy Currents, 2026-12-24, `sim/power/heat.py`; calculated from data sheets)
- **A magnet free to roll must be simulated from every roll.** The egg stood in 27 of 27 runs, all begun with its magnets level; laid with
  them upright, 3 to 14 of 27, because a level field cannot turn an upright magnet. Rocking it first, pushing against its swing, brought random
  starts from 82 to 95 %. The first rocking law made things worse: near a flat coil the pull from the field's weakening with height acts about the point of
  contact against the twist, and was 1.4 times as strong. Take the sign of a push from the whole model. (EGGdy Currents,
  2026-12-24, found by an outside reviewer, `sim/egg/starts.py`; simulated)
