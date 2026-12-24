# Fuses, limits and what acts first

Electronic fuses, converters' own current limits and the monitors beside them: which of them acts first, and with what spread.

## Limits beside limits

- **An electronic fuse with a slow start is a linear regulator while it starts: check switch-on into the heaviest resistive load against its
  plot of time to thermal shutdown.** A TPS25947 with 4.7 nF on dVdt ramps at 0.43 V/ms, 47 ms for 20 V. A resistance R takes V^2 / 6R from
  the fuse on average over the ramp: 20 V onto 6.7 ohm is 10 W, which the plot allows for 6.5 ms. It latches off and nothing is harmed, and
  capacitors alone are fine, which is what the ramp was chosen for; but "3 A at 20 V" was true only for a load that comes after the switch.
  Say in the manual which comes first, or raise the supply behind the fuse afterwards. (BenchPower, second review, 2026-12-24, by the method
  of SLVSFC9 8.2.2.3; not yet measured)
- **A converter's programmable current limit has an error in millivolts, not in percent: at a small setting it is the whole setting.** The
  TPS55288 gives 50 +-2 mV and 30 +-2 mV across its sense resistor, and nothing below: with 10 mohm that is +-0.2 A at any setting. A manual
  that promised steps of 0.05 A, a monitor set to act at 1.2 times the limit, and a bring-up step that asked a good board to hold 0.3 A
  within 0.1 A had all taken it for percent. Below about 1 A the monitor may act before the converter does: say so, and judge the bring-up
  where the two cannot overlap. (BenchPower, second review, 2026-12-24, from the data sheet; to be measured)
- **A limit in firmware beside a limit in a chip: compare the firmware's number with the chip's least, not its typical.** A monitor was to
  switch everything off at 11 A on a rail whose converter (TPS56A37) limits at 10 A in the valley at the least, 10.9 A of output with the
  ripple: on such a part the converter hiccups first and nothing says why. And a ceiling of 5.4 V for a port whose comparator opens at 5.52 V
  at the least lay inside the comparator's hysteresis (it closes again only under 5.02 to 5.37 V), 10 mV under the trip with the converter's
