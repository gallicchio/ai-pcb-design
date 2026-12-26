# Fuses, limits and what acts first

Electronic fuses, converters' own current limits and the monitors beside them: which of them acts first, and with what spread.

## Limits beside limits

- **An electronic fuse with a slow start is a linear regulator while it starts: check switch-on into the heaviest resistive load against its
  plot of time to thermal shutdown.** A TPS25947 with 4.7 nF on dVdt ramps at 0.43 V/ms, 47 ms for 20 V. A resistance R takes V^2 / 6R from
  the fuse on average over the ramp: 20 V onto 6.7 ohm is 10 W, which the plot allows for 6.5 ms. It latches off and nothing is harmed, and
  capacitors alone are fine, which is what the ramp was chosen for; but "3 A at 20 V" was true only for a load that comes after the switch.
  Say in the manual which comes first, or raise the supply behind the fuse afterwards. (BenchPower, second review, 2026-12-24, by the method
  of SLVSFC9 8.2.2.3; not yet measured)
- **A current monitor that switches an outlet off must read for longer than a board's start lasts.** A board with 0.55 mF behind its own power switch
  (TPS2121, 7 V/ms) takes 3.9 A for 0.7 ms when it gets power. An INA226 that judged by single conversions of 332 us would have latched the port off,
  whatever its limit up to 3.3 A. In firmware alone:
  - **Lengthen the conversion, do not average.** The INA226 compares its limit after every single conversion (SBOS547C, figure 6-1), so averaging delays
    no alarm. A conversion weighs its whole time alike (figure 5-1, first zero at 1 / its time): at 2.1 ms that start reads 1.4 to 1.8 A.
  - **What it costs:** an overload lasts one conversion, the other channel's, and a share of the next: up to 4.4 ms for 0.8. Check that something quick stands
    behind it for shorts (here the electronic fuse), that this fuse's own timer outlasts the start too (1.1 ms at the least), and leave the monitors
    of whatever the outlets share quick.
  - A grace time after switch-on was the other way, and the worse one: it does nothing for a cable pushed into a live port. (BenchPower with ECP5-white-rabbit,
    2026-12-24, by a review of how the boards connect; simulated, not yet measured)
  - **Clear an INA226's latched alarm by reading its mask register, never by writing its configuration.** SBOS547C's text (6.3.1.2) says that either does it, its register table only the read. A real one
    (die 2260) kept its alarm, and its pin low, through every write to the configuration but the reset bit. On that chip an alarm did come after one conversion at any averaging, a reading equal to the limit
    raised none, and conversions took 1.8 % longer than nominal; the sheet allows 10. (BenchPower, 2026-12-25, measured on a ZCU102: `firmware/test/real_ina226/`)
- **A converter's programmable current limit has an error in millivolts, not in percent: at a small setting it is the whole setting.** The
  TPS55288 gives 50 +-2 mV and 30 +-2 mV across its sense resistor, and nothing below: with 10 mohm that is +-0.2 A at any setting. A manual
  that promised steps of 0.05 A, a monitor set to act at 1.2 times the limit, and a bring-up step that asked a good board to hold 0.3 A
  within 0.1 A had all taken it for percent. Below about 1 A the monitor may act before the converter does: say so, and judge the bring-up
  where the two cannot overlap. (BenchPower, second review, 2026-12-24, from the data sheet; to be measured)
- **A limit in firmware beside a limit in a chip: compare the firmware's number with the chip's least, not its typical.** A monitor was to
  switch everything off at 11 A on a rail whose converter (TPS56A37) limits at 10 A in the valley at the least, 10.9 A of output with the
  ripple: on such a part the converter hiccups first and nothing says why. And a ceiling of 5.4 V for a port whose comparator opens at 5.52 V
  at the least lay inside the comparator's hysteresis (it closes again only under 5.02 to 5.37 V), 10 mV under the trip with the converter's
- **A series resistor "that burns instead of the track" is a heater: work out its watts at the full supply.** 100 ohm in a battery's pin to a second board had 6.8 W to take on a short at 26 V, in an 0603, beside
  a live connector. The other board had 100 ohm of its own for surges, so this one only cost voltage. A resettable fuse of the same size (50 mA held, 60 V, 0805) opens and comes back. (DroneSAR-D, 2026-12-25)
