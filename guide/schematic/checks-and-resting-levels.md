# Checks on the schematic: pins, netlist walks, resting levels

## Checks every schematic gets

- **The checks every schematic gets** (Rosenberg). Run them from the netlist in the build
  (`guide/verification/gates.md`, gates 13-14), and read their lists:
  - **One-pin nets** fail, except a deliberate test pad: a label typed once is an
    unconnected pin.
  - **One name per rail.** "VCC" on one sheet and "+5V" on another, or "GND", "DGND" and
    "AGND", are three nets that look like one. Print every power net with its pin count
    and the sheets it appears on.
  - **One ground net, poured as one plane,** even when a datasheet draws AGND and DGND
    apart: a split makes return currents detour round it. The exception is real
    galvanic isolation (the Lorenz board's isolated DC/DC).
  - **Copied blocks** bring their net names with them; a repeated name silently merges
    two nets.
  - **Inductive loads** (relays, solenoids, motors, PCB coils, electromagnets) each have
    a path for their current when the switch opens: a freewheel diode, a bridge's body
    diodes, or a clamp rated for the peak current (`guide/power/`).
  - **A comparator or logic input on a connector** gets a series resistor sized to the
    input clamp's current limit at the worst signal a student can plug in (TLV3501:
    10 mA; 1 kΩ for a 10 V generator). An AC-coupling capacitor is a short at the
    signal's frequency, not a limiter (ECP5 CLK IN, build 31).
  - **Polarized parts** the right way round, and every capacitor rated above the
    worst-case voltage across it, with margin.
  - **Coupled windings:** transformer and coupled-inductor dots, and common-mode chokes
    wired common-mode.
  - **A single coil can have a direction too.** The RP2350's core regulator misbehaves with its coil the wrong way
    round (hardware design guide, "inductor"): the dot goes to the 1.1 V end. A two-pin part with a dot is a polarized
    part: make its direction a check on the netlist. All three on one board were turned, after the pad numbers had been
    copied and the drawing had not. When the turn is put right, look at the copper again: the pour that led to the old
    pad now ends on the other one. (BenchPower, layout review, 2026-12-23)
  - **No floating inputs:** unused logic inputs, op-amp sections (wired as grounded
    followers) and ADC channels go to a defined level.
  - **Every amplifier and comparator input needs a direct-current path** (a resistor, a coil or a chip's output) to a
    defined voltage. An AC-coupled input without one drifts to a rail. AMOD-A's x100 microphone amplifier had only its
    coupling capacitor on the + input in rev A; ERC, the pin audit and the signal walks all passed it, because the net
    is connected and leads to the right pin. Search the netlist for it, name the exceptions (a hold capacitor, a sensor
    that plugs in), and prove the search by removing a bias resistor. (AMOD-and-RFMOD, 2026-12-30; its
    `scripts/check_pins.py`, `floating()`)
  - **Values.** "10" typed for "10k" is a classic. Assert each design equation against
    the values the netlist really carries (gain, cut-off, divider ratio, LED current,
    time constant), as the Lorenz board's 147 assertions re-derive its equations.
  - **Each equation's inputs: the guaranteed figure, at the operating point, through what
    the next stage really sees** (CostasLink's design review, Prompt 18; four reviewers found
    one each):
    - the datasheet row for the operating frequency (the ADL5611's 6 GHz P1dB, 16.0 dBm, sat
      in a 5.8 GHz budget whose row says 12.8);
    - the minimum or maximum, not the typical (the THS4541's input range is VS+ − 1.3 V
      guaranteed, VS+ − 1.2 V typical; the HMC536's isolation and P0.1dB were printed on the
      silkscreen at their typicals);
    - a supply's drop at every series part's maximum resistance from the lowest supply the
      board is promised (a PTC's R1max, a FET's RDS(on) max, the bead), and a pin's bias
      current through the divider that biases it (the ADL5375's 2 × 41 µA lifted a 0.5 V
      divider to 0.61 V);
    - a detector's gain as its load sees it: a switch that passes one leg of a pair against
      mid-supply passes half the differential swing (CostasLink's Kd was 2× too high, the loop
      ran at 2.05 kHz and ζ 0.48).
  - **Ratings:** every part within its voltage, current and power at the worst-case
    input and temperature (`guide/parts/`).
  - **Options where unsure:** an empty footprint for the alternative, and a configuration that
    software can set rather than a jumper (`guide/bringup/`, "Remote first"; `guide/planning/`, "Think five steps ahead").
  - **The drawing:** few wire crossings, sheets in order from input to output, and a
    block diagram first when there are many sheets. Rosenberg allows labels for buses
    and MCU I/O; Jason's rule above (wires, not labels) stands.
- **ERC passes a sheet from which parts are missing.** A driver's sheet was drawn with none of its 36 LEDs, since the loop looked them up under the wrong key; each output
  had its label and stub, and KiCad 10.0.7 reported nothing new. The picture showed it, and a check that walks the design's own table
  (output, name, colour, fitted or not) through the netlist now does. Plant the fault "a part left out" in that check. (HappyBFieldDay, 2026-12-26, `tools/net_check.py`)
- **Check that every footprint named exists, at the time the sheet is drawn.** One eFuse's package has no footprint
  in KiCad: better to know on the first day. (CostasLink-FMC, 2026-11-25)
  Number a chip's exposed pad as that footprint does, too, or the netlist and the land disagree and nothing says so.
  (a private radio project, 2026-12-30)

## Pin checks and netlist walks

- **Pins.** Check every pin of every generated symbol against the datasheet's pin
  **figure**. ECP5 found, all with checks passing:
  - an FDA's output pair swapped, making positive feedback;
  - a mini-HDMI with type-A numbering;
  - a SOT-23-6 EEPROM numbered like a SOIC;
  - a bit-reversed DAC port;
  - a TCXO's ground drawn as an enable;
  - a photodiode whose LCSC footprint has pad 1 = anode where KiCad's symbol has pin 1 =
    cathode;
  - three header pin-name lists printed in reverse;
  - a three-die LED (HL-AF-5060S22OC) whose generated symbol called pins 4-6 the anodes:
    the datasheet's circuit and JLCPCB's drawing ("+" at pins 1-3) both say 1-3, and the
    pumpkins would never have lit (OWLternating Current). Check every diode's anode
    against the datasheet **and** JLCPCB's drawing of the LCSC part.
  **Type each pin table a second time from the data sheet, without looking at the first.** The second typing showed that an AD8314's filter
  capacitor goes from FLTR to the output V_UP, not to ground. KiCad's own symbols are a weaker witness: some lack a pin's name (the INA180's, KiCad 10.0.7),
  and the comparison must then report "nothing to compare", not "equal". (a private radio project, 2026-12-30)
- **Trace every path** with a netlist walk (`trace_paths.py`): signal paths end to end,
  power from the input to every pin, every configuration and strap pin, every clock.
- **Play every state of the control lines on the netlist, from the processor's pin to what it switches.** A script followed all 512 states of one
  board's lines through gates and switches to the antenna in a second, and found an RF switch with the opposite control sense. On a second board 320
  cases of an interlock (each requester first, each other one later, each permission taken away and given back) took less than a second.
  - **Follow latches through time, and plant faults the same day.** The first run found 15 of 18. The three misses each named a missing check: a latch
    cleared by the wrong line, two supply pins exchanged where both rails lay inside both limits, and two threshold pins exchanged.
  (a private radio project, 2026-12-30)
  - **Play the whole logic at the resting levels as well.** Then "what does the board at the other end of the cable do with this code?" has an answer
    for reset, not loaded, absent and unpowered. (a private radio project, 2026-12-30; computed)
  - **Hold each line at 0 and at 1 as well, and let it break in the middle of an action.** On a carrier board three permission lines let two
    transmitters on at once when they are stuck, not all of them from rest: one has to break during a burst. Prove first that the model can say yes: a
    reviewer's reported "never sends" until a resistor and a diode that carry a signal had been added to it. (a private radio project, 2026-12-31; a
    model made from the netlist, in review)
- **A resistor put into a line takes it out of every check that walks nets: after a cure compare what each check looked at, not only its verdict.** A
  cure put 1 kohm between a controller and two electronic fuses. The check of undriven lines asked which chip sits on the same net, found none, and
  passed: the two lines that switch the 50 V were looked at no longer. Its count had gone from 159 inputs to 158 while the board grew, and that was
  seen only when a table on the page found no row for them. Let the walk pass one series resistor. It then found an older weakness of the same kind:
  with the controller not started, its hidden pull-up of 37 kohm put 0.72 V on three inputs that read low up to 0.80 V. With 4.7 kohm to ground in
  place of 10 it is 0.39 V. (a private radio project, 2026-12-31; computed)
- **List every I2C address by bus with a script.** Two parts of different makers may share one default: 0x48 is a common one. (a private radio project, 2026-12-30)
- **Give each pin of a level shifter the direction that it is strapped to.** Typed "bidirectional", it makes KiCad's electrical rules report errors that are none and
  miss a line with two real drivers. (KiCad 10.0.7; a private radio project, 2026-12-30)
- **A filter drawn by hand is checked by its nets, not its picture** (CostasLink, Prompt 31).  Both
  ADS1115 "10 k / 100 nF" input filters had the capacitor hanging from the SOURCE end of the line, so
  100 nF sat on the fast arms' outputs; the blue box said 160 Hz and five reviewers read the box.  For
  every RC at a chip's pin, assert in the netlist that the capacitor is on the pin's net and the
  resistor between the pin and the source (`tools/net_check.py` can walk it); a fresh-eyes review with
  the netlist as ground truth found it in an hour.
- **Compare the drawn circuit with the circuit that was simulated: a check of the drawing against the model cannot see a fault that both share.**
  Eight pairs of equal coils were computed side by side (half the inductance) and drawn one after the other (double). KiCad's electrical rules, the
  netlist against the model pin by pin, the ratings and 18 planted faults were all clean, because one program had written both model and drawing, and
  the simulation shared only the table of values with it. As drawn, three of four filters lost 7 to 98 dB in their own band. Found by reading the
  simulation again while the layout was planned, by no check.
  - **The cure is one short script:** take every R, L and C between two nets from the netlist that KiCad exports, compute the S-parameters with ideal
    parts, and compare them with the simulation's own function. The difference is 0.0000 when right and was 1.5 when wrong.
  - **Try it on the known-bad drawing first.** The script's first draft called all networks but one different, a correct filter among them: it had
    missed the capacitor at the last node. On the good drawing alone that would have looked like more faults in the drawing.
  (KiCad 10.0.7, own nodal solver; a private radio project, 2026-12-30; computed)
  On a second board the same script gave 0.00000 for eight networks and 1.4 to 1.9 for each planted swap of two coils from side by side to one after
  the other. (a private radio project, 2026-12-30; computed)
  **This comparison proves only the networks on its list, so the list is checked too: every net of the signal's path is on it, or is named with a
  reason, and the script fails on any other.** The comparison later passed a board that had a fault, and so did the checks behind 68 planted faults:
  the network was on no list. The receive amplifier (PGA-103+) was drawn with the 51 ohm of its feed in series with the supply, where the simulation
  had 51 ohm and 10 nF as a branch to ground. At the rated 97 mA the resistor would lose 4.9 V of a 5 V rail; the amplifier would have settled near
  2.4 V and 50 mA. A reader who had never seen the board found it in a quarter of an hour. (a private radio project, 2026-12-31; found in review)
  Make that list complete by construction: a script walks from jack to jack, and every part that hangs on the way (101 parts on 56 nets there) is
  compared, or named with a reason, or stops it. Plant a missing entry too. (a private radio project, 2026-12-31)
- **A line's name is not its meaning: list every part that a control line reaches in the netlist, then read the interface's sentence again.** A line
  called "receive select" also chose the source of the transmit amplifier, and the page between two boards spoke of receiving only. So the other
  side's FPGA lowered it while it sent: the amplifier would have been on, its input joined to a silent radio, and nothing at the antenna. (a private
  radio project, 2026-12-30; found in review, from netlist and Verilog)
- **Read every page of a BGA's ball map.** An eMMC symbol stopped at ten VSS balls; the eleventh was on the next page. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Mini-Circuits' AT224-1A case numbers its pins 1, 2, 3, 4, 6.** KiCad's centre-tapped transformer symbol
  numbers 1-5. Renumber the symbol's pins in the generated library (primary dot 6, primary 4, secondary dot 1,
  centre tap 2, secondary 3) so the netlist meets the pads. (meteor-passive-radar, 2026-12-15)

- **Tie a strap to the supply its limit is written against.** An ADC's output-enable was strapped to the digital 1.8 V while its
  absolute maximum is the analog 1.8 V plus 0.3 V, and the two rails have no fixed order at power-up. The voltages are equal,
  so ERC and every level check pass. For each strap read the pin's own line in the absolute-maximum table, and put the net's
  name in the netlist check. The same table catches a clock driven into a chip whose supply is still off. (a private radar receiver board, GPT-6.3 Astra's review, 2026-12-23)
- **A mode pin can demand wiring as well as a level: check the two together.** The AD9238's SHARED_REF was tied high, which its data
  sheet allows only with REFT_A joined to REFT_B and REFB_A to REFB_B outside the chip. They had separate capacitors and no
  connection. Each channel's gain then moved with the other channel's level, by up to 88 codes of 4096 (measured). The gate had
  passed it because its own table said "SHARED_REF (high)": written from the schematic, not the data sheet. For each mode pin read
  the paragraph that describes the mode, not only the pin table, and make the check compare the level with the nets the mode
  needs (`check_pairs.py`, "ADC reference mode"). The cause rests on the data sheet and the measured pattern; no repaired board
  has proved it yet. (ECP5-2ADC-2DAC, rev A and the first rev B release, 2026-12-25)

## Resting levels of control lines

- **Every host line needs a level of its own when the host is not there.** Writing the driver's per-board pin profiles
  (what each line does with the FPGA's pin high-impedance) was a second review of the nine boards (ECP5-2ADC-2DAC bring-up plan, 2026-11-15):
  - two chip selects with no pull-ups, so two parts could drive one MISO;
  - clock and logic inputs of CMOS parts with no pull-downs, on boards that run from USB with no host at all;
  - a laser's blanking line whose resting state was "on";
  - a load switch whose own pull-down lets go after its first "on".
  - **The rule:** for each line, write down what the tile does with the line floating, low and high, and give it the
    resistor that makes floating the safe one. A board that must work with no host is in that state all the time.
- **A line's resting level is a voltage to compute, not a pull resistor to count.** Three control lines had 100 k to 3.3 V, and behind each stood a
  divider of 3.3 + 5.6 k to ground for a switch that takes 2.7 V at most: they rested at 0.27 V. The check had counted "one pull-up, so 1" and passed
  for a whole phase. It now solves the network of all fitted resistors and wants at most 0.4 V or at least 2.4 V. (a private radio project,
  2026-12-30; found while answering a reviewer's question, and by the repaired check in the old circuit first; computed)
  On another board 5 of 99 such lines, read at 158 inputs, had less than 0.05 V left or were on the wrong side. One "had a pull-up" and rested at 1.69
  V, where 2.0 V is the least that reads as high: that line erased the keys. Put all errors against it at once: supplies 3 %, resistors 1 %, every
  input's leakage, and the pulls of the next rule. (a private radio project, 2026-12-30; computed)
  Choose a pull-down against every pin that touches the line, one that is stuck high included. A port's pin behind 102 k held a line with 102 k to
  ground at 1.8 V, neither high nor low; 10 k hold it. (a private radio project, 2026-12-31; computed)
- **Work out a line's resting voltage with the pulls that no drawing shows: a processor in reset, a pin released, a neighbour plugged in and not
  configured.**
  - An RP2350's pads pull down with 36 to 113 k in reset (data sheet, table 1683): a line with 100 k to 3.3 V stands at 0.70 to 2.11 V, neither 0 nor
    1.
  - The pins of a 7-series FPGA or Zynq-7000 that is not loaded can pull up with as much as 330 uA each (DS187, page 4). One strap decides it, PUDC_B,
    so look for it in the schematic of a bought module: one of two modules tied it low. 10 k to ground on an amplifier's enable then reads "1"; 1 k
    holds it at 0.33 V.
  - Pull-ups that make a bare module easy to look at can undo the resting levels of the board it is plugged into. List every pull inside the FPGA
    beside the resistor it works against, for every board that takes the module; no simulation knows of them.
  (a private radio project, 2026-12-30; computed over all tolerances, not measured)
  - **Every pull on a line, at both ends, in every state.** One board pulled an open-drain fault line up with 10 k; the FPGA at the other end pulls it down on
    purpose, so that a missing cable reads as a fault. A 7-series pad's pull-down takes 68 to 330 uA at 3.3 V (DS187 v1.21, page 4), like 10 to 48 k, so the
    line could stand at 0 to 2.6 V, "fault" for ever. 2.2 k holds 2.35 V or more. Each author had checked one end; the logic's author found it by putting
    the two numbers side by side. The old value is now a planted fault. (a private radio project, 2026-12-30; computed)
  - **More of them, from the sheets.** A Compute Module 5 pin has 35 to 98 k down or 37 to 86 k up until a program sets it; the shutdown pin of a
    TPS1663 pushes out 10 uA, the enable pin of a TPS62933F 1.4 uA. They add up: on a line that three processors share, 36 k is 12. (a private radio
    project, 2026-12-30; read)
  - **A pin can be a strap while its chip starts.** A GNSS receiver's time-pulse output is its safe-boot pin as well: held low at power-up it
    starts the emergency program, and a buffer behind it may leak 25 uA. No tool asks this; read what the sheet says of each pin in reset, and give
    the first start a step for it. (a private radio project, 2026-12-31; read)
- **Before a pull resistor is made stronger, look at everything the line drives and at whoever drives it.** 2.2 k on a line behind 330 ohm costs 0.5 V
  of its high level: no matter for a logic gate that wants 2.0 V, too much for a 2N7002 whose threshold may be 2.5 V. For 1 k to ground the
  processor's pins were set to more than their 4 mA drive, and a level shifter there has to be of the push-pull kind: one that finds its direction by
  itself cannot feed 1 k. (a private radio project, 2026-12-30; computed)
- **An input without a resistor of its own rests where the processor's reset pull puts it, not where the program's pull-up would.** An "erase"
  button's line stood at 0 to 0.34 V, "pressed", until the program ran. It has 4.7 k to 3.3 V now; check the other side too, that the pressed line
  still falls below the low threshold with that resistor and any series diode in the way. The firmware keeps a list of the lines it must hold, and a
  check compares it with the board's: of six, two were right, one was pulled the wrong way and three were forgotten, which the firmware's own tests
  could not see. (a private radio project, 2026-12-30; computed)
- **Put a pull-up on the driver's side of a series resistor, or work out the zero the receiver sees.** On the receiver's side the two resistors divide.
  An FT2232H's settings memory (93LC56B) had 2.2 k from its data output to EEDATA and the 10 k pull-up on EEDATA: a zero of 0.2 V arrived as 0.77 V,
  0.88 V with a 40 k pull-up in the chip, where the chip accepts 0.8 V. FTDI's pin table puts the 10 k on the memory's output. (DroneSAR found it,
  2026-12-25, in a circuit copied from ECP5-2ADC-2DAC, whose reviews had all passed it; two more boards had it)
- **A pull-up on a wire that a chip's pad can pull down is divided against the pad's strongest pull-down: in reset, and for as long as its program leaves the pin alone.**
  An RP2350 pad has its pull-down on while the chip is in reset, blank or in its boot ROM: 36 to 113 k at 3.3 V. A 10 k pull-up on the wire
  that resets five I2C expanders left that wire at 0.78 of the supply at the worst, where the expanders read high from 0.7: 0.27 V of margin on
  a wire across the board, in exactly the states where no firmware can help. 3.4 k gives 0.91. Then look at what the faster RC changes: the
  wire's rise went from 1 ms to 0.34 ms, and two planted faults in the firmware's wait for it were no longer noticed, because the simulated
  board stepped in 0.5 ms and the real chips now answer before the firmware can ask one. The model got finer steps and the test a slower wire.
  (BenchPower, second review, 2026-12-24; from the data sheets, not measured)
  - The same day, on a wire the review had passed: two debug probes' SWDIO had 100 k to 3.3 V and the probe's own pad behind 100 ohm. It stood
    at 0.9 to 1.75 V at a buffer that is low under 0.8 V and high above 1.37, and not only in reset: Raspberry Pi's debugprobe leaves the pad as
    the reset left it until a debugger first connects. 10 k now. No test had seen it, because the emulated board gave pads only to the chip whose
    program it ran. **Give every chip on the emulated board its pads' reset state,** also those that are only looked at from outside.
    (BenchPower, 2026-12-24; emulated, not measured)
- **A USB bridge's spare JTAG-side pins are modem outputs until a program changes the mode: wire a reset only to one that is an input in both.** With a blank or no EEPROM both
  channels of an FT2232H start as serial ports. There ADBUS4 is DTR# and ADBUS2 RTS#, both outputs, and a PC that opens the port pulls DTR# low. One board had
  ADBUS4 through 1 k on its FPGA's PROGRAMN, pulled up by 4.7 k: about 0.6 V while anything holds that port open, so the FPGA would sit unconfigured. ADBUS7 (RI#) is an
  input as a serial port and GPIOL3 under JTAG. (ECP5-white-rabbit's drawing, 2026-12-26, before its order; from the data sheet's pin table, not tried)
- **Let a dead board and a missing cable both read "not ready" on the fault line.**
  - **Dead board:** two transistors on the far board, fed with the near side's 3.3 V through the cable, pull the line low unless the board says
    "ready".
  - **Missing cable:** 10 k to 3.3 V on the near board read "ready" with the ribbon out, so the radio would have sent into nothing and counted it as
    sent. The far board had a pull-up of its own, so the near one could go to ground instead, at 100 k: 3.0 V with the ribbon in, 0 V with it out, and
    no new part. The processor's own pull-up must then be off, and its input must let 100 k pull it down (not an RP2350 of stepping A2:
    [firmware/rp2350.md](../firmware/rp2350.md#rp2350-and-pico-sdk)).
  (a private radio project, 2026-12-30; found in review, drawn, not built)
