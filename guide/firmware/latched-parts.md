# Latched parts behind I2C expanders

## Latched parts behind I2C expanders

- **An expander can't update a 10-bit word in one write,** so sequence it round the part's latch. (DroneChirp-ECP5, 2026-11-26)
  - **To enable:** write the output register with the latch held, then switch the pins from input to output, then
    release the latch in a write of its own. If the latch is released together with the first drive, it races the
    part's setup time (200 ps for an MC100EP196B).
  - **To change the word:** write both ports while the latch holds, then release it. Otherwise a mixed word passes
    for about 90 us: stepping 511 to 512 passed 767.
- **Leave the expander's pins as inputs at power-up (0xFF),** so nothing drives the part until firmware enables it. (DroneChirp-ECP5, 2026-11-26)
- **Write an expander's output values before making its pins outputs, and look up what the value register wakes as.** The ADS7128's wakes as 0, so the ordinary order (direction,
  then value) pulled an active-low "arm" line low and would have armed a transmitter. A pull-up does not protect against it. (RabbitEars, 2026-12-24, found by an outside review.)
- **"Off" must not hang on the bus that may have failed.** With its expander silent, an "off" command answered with an
  error, the output stayed at 12 V, and the firmware's own table said OFF. When the write fails, pull the hardware line that
  resets every expander, before the command answers. Ask a simulated board for it: make each chip on the bus go silent and
  give every "off" again. (BenchPower, 2026-12-23)
- **A limit kept in a chip's register has to be looked at again.** A current monitor that lost its registers read on
  and stopped nothing, and the two that guard the whole board could be missing at power-up without a word. Compare the
  configuration and the limit of each in turn, for ever, and switch nothing on while a shared guard does not answer. Do
  not read a latched alarm's register for it: that read clears the alarm. (BenchPower, 2026-12-23) A TMP117 that restarts by itself
  comes back with its EEPROM's limit, 192 C from the factory (DroneChirp-TXR, 2026-12-24).
- **A read from a chip that the stop switches off can be torn: look at the stop again before believing what was read.** When the button came
  down in the middle of a converter's status byte, its enable went with the expander's reset, the rest of the byte read as ones, and one of
  those is the flag for "more than 22 V on the output": the firmware reported that beside the button. It happened at one press in 160 on the
  emulated board, and only when the sweep of the button's moment ran a second time with other steps; the fast simulator, whose bus reads are
  whole, cannot show it without a press planted inside the read. Sweep an asynchronous event at more than one step, on the model that has the
  pins. (BenchPower, second review, 2026-12-24; `test_a_press_while_a_converter_answers` and its planted fault)
- **After a restart with outputs on, switch off what cannot be read back whole; never fill the gap with a default.** The
  firmware takes over what a watchdog reset left on. Six ways to get that wrong, all in one image, all found by an outside
  reviewer with the board's own simulator (BenchPower, GPT-6.3 Astra, 2026-12-23):
  - a converter that did not answer was taken for off, and stayed at 20 V;
  - a monitor that had lost its 0.1 A limit was given the default 1 A;
  - a ceiling of 3.3 V became the range's 5.3 V, because only the DAC's range could be read back;
  - an interlock opened for a port that was off stayed open, and nothing looked at ports that were off;
  - "switch off when the PC is gone" waited for a PC to have been seen first, which was before the restart;
  - no error said that a restart had happened.
  Put a restart into the middle of the simulator's tests, each time with one chip silent or without its registers.
- **Before writing an expander, read back that it is as you left it.** Its registers were changed by a reset line that a
  finger can pull for less time than one round of the loop: the next one-bit change then writes the other fifteen from
  memory, and what the button switched off comes on again. After a reset that did not arrive, make the lines inputs first and
  only then write levels. (BenchPower, the same review, 2026-12-23)
- **A command that waits has to ask, before it switches on, whether everything was stopped meanwhile.** "Off for 60 s, then
  on again" went on after the red button and after the PC had gone: count the stops nobody asked for, and compare. (BenchPower,
  the same review, 2026-12-23)
- **A power budget counts the higher of where a supply is and where it is told to go.** Told 5 V at 0.1 V a second, a supply
  at 20 V and 3 A was allowed 5 A at once: 100 W of a 60 W converter. (BenchPower, the same review, 2026-12-23)
- **A sensor that is broken counts as over its limit.** An open thermistor gave NaN, and `NaN > 95` is false. Test it with the
  sensor broken off and shorted. (BenchPower, the same review, 2026-12-23) Test it **while hot** as well: a fallback of "no thermometer: half current"
  gave half the current back to a board that had just shut down for heat. Keep the last limit until a cool reading, and believe the first
  reading after a restart whole, not through a filter that begins at 25 C. (EGGdy Currents, outside review, 2026-12-24)
- **A guard that looks for "nothing there" must first see its sensor move.** Before an output was switched to its strong drive, the program measured the jack with its own drive low: near 0 V meant that nobody else drives it. A monitor
  that is dead reads 0 V too, with a 5 V source on the jack. It now wants to see its own weak pulse come and go at that monitor first. (ECP5-white-rabbit, 2026-12-31, found by an outside review of a guard that an earlier review had asked for; simulated)
- **No answer from a chip is "not known", never "no fault" and never "off".** One missed acknowledge from a port expander was read as zero, and zero meant that no supply switch reports too much current; the line that switches the
  drive off was not heard either, and the program went on. Try three times, read back what was written, and then stop with what the user should do. (the same, 2026-12-31; simulated)
- **A touch pad that never rises is shorted, not touched.** The timeout of the timing loop went on as a very long time, so a pad bridged to ground
  started a motor. Drop readings at the timeout. (EGGdy Currents, outside review, 2026-12-24)
- **A timed output ends by the clock of the core that makes it.** "On for 1 s" was counted in frames of the other core, which a blocking
  UART reply of 26 ms slowed: it could last 6 s. (EGGdy Currents, outside review, 2026-12-24)
- **A sensor can answer and have stopped measuring.** A Hall sensor that acknowledged with an old reading would have held a motor's coils at
  full current for ten minutes. Read the chip's conversion counter with the data (TMAG5273: the top bits of CONV_STATUS, the next byte), and
  add a check that needs no sensor: pushing for 10 s with nothing turning means rest. (EGGdy Currents, 2026-12-24, simulated)
  A "data ready" flag that the reading itself clears can miss for ever: with a conversion as long as the polling period, each one ends between the
  look and the reading. After a clear flag leave the next reading out, and look again. (DroneChirp-TXR, 2026-12-24, simulated)
- **A check that switches something off for one bad read needs a second read, if the part sends no checksum.** A watch on four TMP117s compared
  their limit registers with what they should hold, and called a sensor failed at the first difference. One bit lost on the bus put a good
  heater out for 2 s and threw its integrator away. Read the same register again, and act on two in a row; the same bit wrong for good is still
  caught one cycle later. Test both: a bit flipped in one read, and in the register. (DroneChirp-TXR, 2026-12-24, simulated; found by a reader of the change, not by its tests)
- **State a limit on light in each LED's own range.** A slew limit of "0 to full in 300 ms" on the driver's scale let colours capped at half of it
  reach their own full in 170 ms; and a loop that catches up on late frames plays a fade at double speed. (EGGdy Currents, 2026-12-24)
- **Blame no part while a shared stop or reset line is low, or was a moment ago.** The line rises by an RC, and each chip calls it high at another
  voltage: chip A is awake and answers while chip B is still in reset. Count from the first moment at which the slowest must see it (BenchPower, 2026-12-23, simulated).
- **Make a stop latch, and let it be cleared only with the number of the stop that was seen.** Otherwise a script that clears errors before each step
  clears the stop that somebody pressed a second ago (BenchPower `:STOP:CLEar n`, 2026-12-23).
- **An over-temperature limit has to let the permitted load through.** A thermistor limit of 65 C was a guess; a heat model put the
  sensor at 82 C with every output inside its rating, so the unit would have shut down in normal use (BenchPower, 2026-12-23, computed).
- **Take a sensor's "data ready" by its level as well as by its edge, if it stays up until it is read.** A motion sensor was set up over SPI before the recording was switched on; its line was already high, no edge ever came, and
  the flight would have had no motion record at all. One read that goes wrong does the same in the middle. The reader now also reads when the line has stood for more than half a period with nothing asked, and counts it.
  Every test had passed: the model of the sensor was switched on after the recording, which no flight does. Write the test in the order of the first flight's own script.
  (DroneSAR, `gateware/rtl/imu.v`, 2026-12-29; found by writing that script, simulated)
- **Check the CRC and the status word that a converter sends anyway.** An ADC whose data line hangs on a pull-up reads -1
  count in every channel, a good 0.0000 V on a live input. (ADS131M08; BenchPower, the same review, 2026-12-23)
- **Test the write order in a host model** of the expander and the part, and check that breaking the order fails the
  test. (DroneChirp-ECP5, 2026-11-26)
- **An FT2232H's ACBUS0 and BCBUS0 are TXDEN while that channel is a serial port**, not free pins: a line that must
  rest where the board puts it goes elsewhere (data sheet, table 3.5). (ECP5-white-rabbit, 2026-12-24)
- **Look for your board's chips on boards you already have, and run your driver on them before you order.** A ZCU102 on the bench has eighteen INA226 on Linux's I2C. BenchPower's own `monitor.c`, compiled for that
  Linux with a ten-line I2C function (`I2C_RDWR` works although a kernel driver holds the chip), and 24 questions to the chip took ten seconds, and one answer was not the simulator's.
  - Write the question list from the simulator's model, one line for each thing that it takes from the data sheet. Try the program on a made-up chip with planted faults first.
  - Before raising an alarm on somebody's board, find out what hangs on that wire. Put every register back, also when the program is interrupted.
  - A development board's parts are listed in its user guide: search it for each of your part numbers before saying that a board on the bench cannot help. (BenchPower, 2026-12-25; it had said so)
