# Accurate analog

Read when the board measures or produces an accurate voltage or current.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Ground, not a supply plane, under every accurate analog signal](accurate-analog.md#accurate-analog-signals)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- An integrator's capacitor is a filter part: film or C0G, never X5R: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#capacitor-types-and-their-limits)
- Model an LM358-class output 2 V from each rail: [simulation/circuit-and-system.md](../simulation/circuit-and-system.md#simulate-the-circuit-the-copper-makes)
- For a decision on a multi-level signal, a comparator's dispersion matters more than its delay: [rf/latency-links.md](../rf/latency-links.md#latency-links-and-decision-thresholds)
- A DAC's internal reference at a gain of two needs a supply of twice the reference: [power/power.md](../power/power.md#rail-current-budgets)
- Read every fast net on the routed board for what hangs on it: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#edge-rates-lines-and-impedance)
- A post-route supply pour reaches the layer next to it, over the accurate analog lines there: [routing/stackup-pours-and-fanout.md](../routing/stackup-pours-and-fanout.md#pours-and-plane-nets)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [accurate-analog.md](accurate-analog.md) | Accurate analog | 28 | 15 KB (~4k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Accurate analog](accurate-analog.md)

**[Accurate analog signals](accurate-analog.md#accurate-analog-signals)** (10 rules, newest 2026-12-29)

- ADC inputs and DAC outputs
- references and the thresholds set from them
- a VCXO's or VCO's tuning voltage, and loop filters
- high-impedance nodes, summing junctions and high-gain stages
- anything whose microvolts or picoamps matter
- Ground, not a supply plane, under every accurate analog signal
- Every amplifier in a converter's path must slew its full swing across the band it is sold for
- Set a converter driver's gain by the source's rails, not by its full-scale signal
- Where a finger rests on a sensor, keep the amplifier a finger's width away
- A line smaller than one step of the converter needs dither, and a converter's offset register is a free source of it

**[Op-amps and stability](accurate-analog.md#op-amps-and-stability)** (6 rules, newest 2026-12-29)

- Every op amp's supply range and input common-mode range against the rail it is on
- A class-B output stage needs diodes in its current limiter
- A lesson about budgets
- A capacitor across the feedback resistor can make a fast amplifier oscillate
- Look for instability at more than one DC level
- Two channels on one charge-pump rail share its noise, and averaging one against the other does not remove it

**[Comparators, level shifting and dividers](accurate-analog.md#comparators-level-shifting-and-dividers)** (12 rules, newest 2026-12-30)

- A comparator has a floor; put it in the budget
- An output that drives one way only is held up by its own monitor capacitor
- A divider to the negative rail is a level shift
- A high-ohm divider into a multiplexed ADC needs a buffer: multiply its source resistance by the input's worst leakage
- An ADC ID divider referenced to the ADC's own supply is ratiometric
- Why a differential amplifier stays ahead of single-ended window comparators
- An AC-coupled Schmitt squarer and a logic source
- A comparator with a few mV of hysteresis counts a slow sine twice
- A hysteresis resistor is a load on the threshold at DC
- A calibration resistor from an FPGA pin to an input keeps loading it
- For an optocoupler, choose the pull-up with the guaranteed transfer ratio at the lamp current you really have,
- A common-base PNP takes a logic level down to -5 V in 0.14 us, and fails to "off"
<!-- index:end -->
