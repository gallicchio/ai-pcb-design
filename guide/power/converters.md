# Converters, regulators and current sensing

Switching converters, bridges, shunts, and the regulators beside a receiver. Split from power.md on 2026-12-24.

## Converters, bridges and current sensing

- **Inductive loads** (coils, motors, solenoids, relays) keep their current when
  switched off. Give each a freewheel path (an H-bridge's body diodes, or a diode across
  a low-side-switched coil). Expect regeneration: a decelerating motor or a collapsing
  coil returns energy through the bridge into the supply, and if the bulk capacitance
  (with a TVS or clamp) cannot absorb it, the rail rises and kills what hangs on it
  ("supply pumping"). An RF choke behind a switched supply is such a load too: the 350 mA in an amplifier's bias coil have
  nowhere to go when the load switch opens. A Schottky diode from ground to the switch's output carries them.
  (a private radio project, 2026-12-30; drawn, not built)
- **Switching converters:** the datasheet's layout is the layout. Keep the hot loop
  (input capacitor, high-side and low-side switches) as small as possible, the switch
  node small (`guide/routing/`), the feedback trace away from the inductor and the switch node, and
  the controller's ground at a quiet point of the plane. Exposed pads get via arrays to
  the inner planes.
  - **Check that the loop closes on one layer.** In a generated layout every pad on a plane's net gets its via, so nothing
    is unrouted when the switch and its input capacitors, 1.5 mm apart, meet only through vias and an inner plane.
    BenchPower's four 60 W converters were so until the author looked at the front copper alone; a small pour closed them,
    and `tools/check_board.py` (loops) now asks it of both ends of every converter's input. (2026-12-23)
  - **Count the ground side's vias as carefully as the input's.** "Every pad of a plane's net gets a via" gave a 10 A
    converter's ground pad two 0.2 mm vias, 2 A each, on a 2.8 mm2 island; four 60 W converters had one. The pad that
    carries the whole load current back is the one whose net name draws no attention. Draw the data sheet's row of vias
    by hand, in the chip's coordinates. (BenchPower, layout review, 2026-12-23)
- **Current sensing:** a Kelvin (four-terminal) connection to the shunt, the two sense
  lines routed as a pair, an RC filter at the amplifier or ADC. A low-side shunt lifts
  the load's ground; a high-side one needs an amplifier with the common-mode range.
  - **A router and a pour both undo a Kelvin connection, and DRC is content: plan the sense lines and check them.**
    (BenchPower, 2026-12-23) The netlist knows only that the monitor's pin and the shunt share a net. On 22 INA226 the
    via-in-pad rule had dropped the pin into the 12 V plane 3.6 mm from its shunt, and pours ran over sense pins. The
    TPS55288's ISP pin stands between its output pins: in the output's pour it saw 1.3 mohm more than its 10 mohm shunt,
    so a 5 A limit would have acted at 4.4 A.
    - **Lay them before the router:** a track from the pin to the inner edge of the shunt's pad, where no current runs;
      no via at the pin; a no-pour rule area where the pin stands in the pour; a via and an inner layer if it must
      leave from the middle of one.
    - **Check on the finished board:** from the pin follow tracks and vias, and fail where they first touch a pour or
      plane of the net anywhere but at the shunt (`tools/check_board.py`, sense). A DC solve gives the error in mV.
- **Gate drive:** a small gate loop (driver, gate, source, back), a gate resistor to set
  the edge and damp ringing, the bootstrap capacitor at the driver, dead time between
  the two switches of a half bridge.
- **Before drawing a converter, read the maker's evaluation board (circuit, parts list, layout) and its forum.** A
  TPS55288 supply was drawn from the data sheet alone. TI's board has gate resistors, snubber places and four vias at
  VCC's capacitor that the sheet leaves out, and a forum thread tells of chips lost to SW2's overshoot. All of it went
  in after the board was routed (BenchPower, 2026-12-23).
- **Read when a converter's "output discharge" works: often only while it is enabled.** The TPS55288 empties its output (40 to
  170 mA) with EN high and its output bit off. Firmware that dropped EN left 254 uF at 20 V on the jack for the next board: 6.7 s
  through a 10 k bleeder. Output off first, wait until it is measured low, then EN; and size the bleeder for the case that
  nothing else works. The simulator had set the voltage to 0 at once and hid it. (BenchPower, GPT-6.3 Astra's review, 2026-12-23)
- **Count the regulator's own shunt and the copper after its feedback point in the drop to a connector.** The feedback was
  taken before a 5 mohm shunt: 40 mV at 8 A, and 47 mV of copper, neither in the sum that said "4.77 V, enough for USB-C's
  4.75": it was 4.73 V. With 0.1 % resistors in the feedback it holds, for $0.05. (BenchPower, the same review, 2026-12-23)

- **Add up every capacitor on a small regulator's output and compare the sum with its maximum.** An LP5907 is stable with 0.7 to 10 uF; its
  own 1 uF, a chip's bulk 10 uF and six 100 nF came to 11.6. Each value was right on its own sheet, and only a sum over the net sees it:
  `ldo_caps()` in DroneSAR's `head/gen/circuit.py`. (DroneSAR-C, 2026-12-23, found in review)
  A buck converter with inner compensation has such a maximum too: the TLV62569 is proven to 47 uF (its table 4), and an FPGA core's supply had 120 on it, where 54 is enough (estimate).
  The other way round, a chip with a regulator inside asks for its own at the pin: the RTL8211F wants 4.7 uF and 100 nF within 5 mm of pin 29 and says that without them the chip "will" be
  damaged; its 10 uF stood 21 mm away. (ECP5-white-rabbit, 2026-12-26, found in review)
  What stands behind a ferrite bead counts too: 31 uF in all on another LP5907, two of the values copied with a circuit from a board that had them. (a private radar receiver board, 2026-12-26, found in review)
  So "one more capacitor cannot hurt" is wrong at such a part. (met again on a private radio project, 2026-12-30)
- **A constant-on-time buck holds the valley of its feedback ripple, so its output lies above what the divider says.** An LM5013 wants ripple at its feedback pin and gets it from an RC on purpose; the average is then higher by half of it, times
  the divider's ratio. A 6 V rail set by 453k and 113k came to 6.41 V with every tolerance, over amplifiers that stand 6.27. Put the ripple, least and most, into the script that adds up the tolerances. (a private radar receiver board, 2026-12-26,
  from the data sheet)
- **Read a boost converter's input limit for the start, not only for the run.** A TPS61022 takes 5.5 V, but at most 4.8 V while its output is still under 0.7 V (its sheet, 6.3 and 8.3): from a bus of 4.9 to
  5.35 V it would have started outside its limits every time. A Schottky diode from input to output lifts the output first. (ECP5-white-rabbit, 2026-12-26, found in review)
- **If a bridge's supply never gives up on a short, make the short impossible in hardware: one drive pin, squared before it is
  split.** An inverter for the lower switch and an RC and diode in each leg are safe only
  while the pin has clean edges. **Let go of the pin on paper, again and again:** on each slow release an inverter and a driver of
  different families disagreed for up to 1.05 us, and a stronger pull-down only made it shorter. Two Schmitt inverters in one
  SN74LVC2G14, the first feeding the second and one leg, leave at least 38 ns. (Hertz to Heart,
  2026-12-24, GPT-6.3 Astra's review; `sim/physics/bridge.py`; not built)
- **Take the voltage of a resonant tank from ground, not across its capacitor.** A finger meets the capacitor's swing
  plus the supply's step: 26.2 V where the check had passed 21.8. (Hertz to Heart, 2026-12-24, both reviewers)
- **Leave the bootstrap capacitor out of the switching node's pour.** The convex hull of "every pad of SW" reached over to the capacitor and cut the converter's input pin from its own
  input capacitor. Pour SW between the chip and the coil, give the capacitor a line of its own where the maker's layout has it (LM61460: between pins 12 and 13), and check that each input capacitor
  meets the input pin on the front without a via. The same check found a SOT-23-5 converter turned with its switch pin away from the coil. (ECP5-white-rabbit, 2026-12-24)
- **"Within 5 mm of the pin" is a rule about copper, so measure it along the copper.** A 4.7 uF put 1.6 mm from an RTL8211F's converter pin, to close a finding, reached it only through two
  vias and the inner layer; its sheet (9.1.1) forbids vias there and says that a breach damages the chip. The 100 nF beside it had the pin's own copper: exchanging the two values cured it, with no
  part moved. (ECP5-white-rabbit, 2026-12-29, Kimi K3's review)
- **An INA3221 stands 26 V on its inputs, so a raw supply jack reaches it through a divider**, or it watches a rail
  behind the converter instead. (ECP5-white-rabbit, 2026-12-24)
- **Gate every regulator fed from 5 V with the FPGA's own 3.3 V.** One that starts first drives an unpowered FPGA's
  pins through its loads. (ECP5-white-rabbit, 2026-12-24)
  A compute module's rule "no voltage on any pin while the module is off" asks for the same: switch the rail of everything
  that touches the module from the module's own 3.3 V. (a private radio project, 2026-12-30)

## Power over Ethernet and bought converter modules

- **Budget a powered device from its own jack, with every loss, before promising anything downstream.** Class 8 of IEEE
  802.3bt gives 71.3 W at the device, not the 90 W at the switch. After the bridges, a converter of 91 % and the board's own
  15 to 21 W, 37 to 49 W were left for a load that wants 46 to 55. A script that takes each converter's efficiency from its
  data sheet at its real load found it. (a private radio project, 2026-12-30; computed)
- **A power-device controller may need a bias supply that a bought converter does not provide.** The TPS2373 expects it from
  a winding of the converter's own transformer. Without it the chip's start-up source runs out after 50 ms and starts over,
  and its status pins never say which class was granted (its sheet, 7.3.6 and 7.3.7). A 12 V zener diode fed from the input
  gives it. (a private radio project, 2026-12-30; read, not built)
- **A converter's largest load capacitance decides whether energy can be stored on its output.** The brick that was
  chosen may start into 1000 uF; to carry the load through a burst of a quarter of a second would have taken 114,000. So the
  converter has to be rated for the burst itself. (a private radio project, 2026-12-30; computed)
- **The tolerances of a trimmed converter eat most of a window of +-4 %.** Set point, trim, line, load and temperature came
  to 3.1 %. Ask the load for +-6 % before both sides are drawn. (a private radio project, 2026-12-30; from the data sheet)
- **Two brands' converter modules can be the same part, and one sheet can hold what the other lacks.** The same body and
  pins came under two names, and only one of the sheets gave the formula for the trim resistor. Such a twin is also the
  second source. (a private radio project, 2026-12-30)

## Regulators near a receiver

- **Where the signal's band is the switching converters' own band, lock them to the sampling clock and to the measurement's period.** An FMCW
  radar's echoes lie at 0.15 to 3.6 MHz, where every converter of sensible size switches. Each converter of the digitizer takes the sampling
  clock over a whole number (50 MHz over 100 and over 50), and one sweep of 1100 us holds a whole number of its cycles (550 and 1100): the ripple
  is the same in every sweep and leaves with the average sweep. Three conditions: a converter with a clock input and no spread spectrum; a
  resistor or divider that runs it before the FPGA does; a clock pin that may be driven while the FPGA has no supply. Filters are then only for the
  time before lock. Computed, not measured. (DroneSAR-D `sim/digitizer_power.py`, 2026-12-24)
- **Draw a synchronization input from the maker's figure, not its sentence, and compute the level at the pin with the clock running, stopped high and stopped low.** Two of two kinds were wrong on one board, and
  no check of the netlist could say so. (DroneSAR-D, 2026-12-25, found by reading the drawn sheets against the data sheets; now lines in `sim/digitizer_power.py`)
  - **An FPGA pin wired to EN/SYNC of the converter that feeds the FPGA can switch the board off for good.** The TPS62913 reads 10 us of low as a shutdown. A flash image whose pin rests low drops the 3.3 V,
    reloads and drops it again, and the USB chip that would replace the image hangs on the same rail. A capacitor in series, sized so that EN is back above its threshold within 8 us of a stop, over
    tolerance: 3.3 nF, 100 ohm, on a divider of 5.1 k over 1.78 k.
  - **A square through a capacitor onto a high-impedance pin centres on 0 V.** The TPS54560's text recommends "10 pF"; its figure puts the timing resistor from the source to the pin and the 10 pF across it.
    With the resistor to ground instead, a 3.3 V square of 50 % gives +-1.7 V at best where the pin wants more than 2 V and no less than -0.3. Narrow pulses (60 to 100 ns in 2 us, through 18 pF) keep the
    average near the low level, meet every limit, and leave a stuck pin harmless, which the maker's own figure does not.
  - Ask of every logic pin that can reach a supply, a reset or a clock: does the logic that drives it need it to be loaded again?
- **A buck converter's suffix letter can decide whether it belongs near a receiver.** The plain part of one family
  skips pulses below a peak inductor current that this board's load sat on, and dithers its frequency; its F version
  runs at one frequency in continuous conduction at every load. Read the variant table, and compare the load with
  the pulse-skipping threshold, before choosing. (CostasLink-FMC, 2026-11-25)
- **Ask of every switching part what it does at light load.** Besides the pulse-skipping converter of "A buck
  converter's suffix letter can decide whether it belongs near a receiver": a charge pump sold as "2 MHz fixed
  frequency" that drops under 2 kHz unloaded. Near a receiver the spur's frequency matters more than its size. (CostasLink-FMC, 2026-11-25)
- **Work out a converter's start and stop voltage over its enable pin's limits, not at the typical threshold.** A TPS54560's divider for "about 10.5 V" gave 10.7 V typical and 9.5 to 12.1 V with the
  threshold at 1.1 to 1.3 V, the pull-up current at its limits and 1 % resistors: the worst board would not have started on an empty 4S pack (12.0 V less a lead). The check had tested the typical part and passed.
  Ask that the worst one starts at the lowest supply, and that the longest-lived one stops before its output leaves regulation. (DroneSAR-D, found by two reviewers, 2026-12-25)
- **A low-noise LDO has three figures to read before its headline one**: its input maximum (one family stops at
  5.7 V), its own ground current (15 mA each, 41 mA at full load: four of them are a load), and its rejection at the
  converter's frequency at the headroom it will really have. (CostasLink-FMC, 2026-11-25)
