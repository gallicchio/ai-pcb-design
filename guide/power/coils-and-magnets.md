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
  - **A PCB coil's L/R is microseconds** (31.5 µH and 3.35 Ω is 9.4 µs on the
    Halloween board). Driven by an H-bridge at tens of kHz, its current follows the PWM
    square wave: amperes of ripple, and the heat that goes with it. Switch at hundreds
    of kHz, use 3-level PWM (ripple vanishes near zero mean current), or add series
    inductance.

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
