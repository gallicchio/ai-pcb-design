# Before the schematic

Requirements, architecture and budgets settled before any part is placed.

## Questions before each block

- **Think five steps ahead** (Rosenberg). Before drawing each block, ask:
  1. What could go wrong, and what on the board would rescue it? A DNP footprint for
     the alternative part, a 0 Ω choice, a pi network, a spare pin brought to a pad.
     Prototype the subcircuit you are least sure of, in simulation or on the bench.
  2. Can it be assembled (by JLCPCB, with no hand work), and serviced?
  3. Will it last? Heat, ageing, and voltage, current and power at the worst case.
  4. Can one part do two jobs? "The best part is no part."
  5. Is there a simpler way?
  6. Can the number of unique parts drop, especially resistor and capacitor values?
     Fewer BOM lines mean fewer Extended fees, fewer feeders and fewer chances to fit
     "10" where "10k" was meant.

## Writing a plan

- **"Copy it from the other board" cites that board's schematic, not a description of it.** An earlier study planned
  to copy "comparator inputs with DAC thresholds" from a colleague's board for the photon detectors. The schematic
  has logic buffers with fixed thresholds; the comparator is on the radio. Brief a survey agent to say **where the
  files contradict the brief**: that question is what surfaced it. (CostasLink-FMC, 2026-11-25)
- **Every number in a plan has its row, or it is not in the plan.** Two figures written from memory ("11 DAC trims",
  "4 dB overnight") were wrong or unsupported and came out when each was checked against the log before sending. (CostasLink-FMC, 2026-11-25)
  - **A size is such a number.** A bench switch matrix was planned with 8 board ports because the stocked switch has 8
    throws. Asked "What determined the numbers?" (Jason, 2026-12-22), a count of the jacks named in one set of boards'
    bring-up steps gave 16, 16 and 23, and the plan changed to boards that chain. Take a size from a count of what it
    serves, not from the size of a part. (planning a bench switch matrix, 2026-12-22)
- **When a term is the same in every option, say so first.** The cable between a roof and a lab is crossed twice
  whatever it carries: RF, a trigger or a detector pulse. The options differ in what else they add. Finding the
  common term turns a five-way comparison into a short one. (CostasLink-FMC, 2026-11-25)
- **A research agent's facts go into the repository as a document with its sources, the same hour.** Its report
  lives only in the conversation otherwise. (CostasLink-FMC, 2026-11-25)
- **Say what replaces a thing in the same line that drops it.** The plan listed "the I2C ADC and DACs" among what
  was dropped from rev A, meaning the slow bus. Jason read it as losing the threshold DACs and the telemetry
  (2026-11-25: "Wasn't it useful to have DACs to set the comparator thresholds and ADCs to measure telemetry?").
  A "dropped" list names the function that stays and the part that now does it. (CostasLink-FMC, 2026-11-25)
- **"None found" after one search is a count, not a finding: search for the products that contain the block.** A
  research note listed "whether any open 6 GHz switch matrix exists (one search, negative)" among what it could not
  verify. The project list then said "no open 6 GHz switch matrix was found", and a board was about to be planned
  round the gap. Four more searches found three: an open four-port electronic calibrator, sold assembled, whose own
  page calls it a switch matrix (four SP6T switches, with open, short and load on each port); a student 4 x 2 matrix
  that missed its loss target and was not released; a controller for bought coaxial relays. The gap that was left is
  narrower (N x M, with calibrated paths), and the calibrator became a part of the plan.
  - Search under the names of the **products that contain the block** (a calibrator, a test set, a multiplexer), not
    only under the block's own name.
  - Carry the number of searches with the claim ("one search, negative") until more are made, and do not let a
    summary drop it.
  (planning a bench switch matrix, 2026-12-22; from planning, before any board)

## Reading every data sheet

Forty-eight data sheets were read into checked part definitions before any block was designed. A parts survey made
from stock, price and headline figures had chosen five parts that their own data sheets ruled out (a
converter, two eFuses, an LDO and a gain block), and three more needed a rail or a part the plan did not have. (CostasLink-FMC, 2026-11-25)

- **Read the data sheet of every chosen part before designing its block, and expect it to change the choice.** What
  the survey could not see: an amplifier that needs 8 V; a gate driver whose input may need 2.6 V to read high, on a
  board whose logic is 1.8 V; a comparator whose inputs must stay 1.5 V above its negative rail, for pulses that go
  below ground; a clock buffer that runs at 2.5 V only; an LDO family stocked at 3.3 and 1.8 V and not at 5 V. (CostasLink-FMC, 2026-11-25)
- **A part remembered is a part not read.** I gave a rail to a regulator from memory of its family ("1 A, low
  noise, 18 V in"); its data sheet says 5.7 V in. The model's supply rule would have refused it, but only once the
  part was transcribed. Do not write a part into a plan, a table or a note with a figure that is not from its sheet;
  write "to read" instead. (CostasLink-FMC, 2026-11-25)

**What the data sheets caught while the last eleven blocks were written** (each would have made a dead board):

- **A pin table and an evaluation-board table can disagree; the pin table, the theory of operation and a built
  board outvote the eval table.** The ADL5380's ENBL is active low by its pin table and its description ("grounded
  or left open, the part is fully enabled"); its evaluation-board table says the device is active "when connected
  to VS". Rev A grounded it and worked. Tied to the supply as first drawn, the demodulator would have been half off. (CostasLink-FMC, 2026-11-25)

## Parts the board plugs into

- **Decode the off-board part's order code before trusting "a 10k linear track".**  The lab's
  fader turned out to be a Bourns PSM01-082A-103B2, not the SparkFun part the design assumed:
  its "B2" taper is linear only from 10 % to 90 % of the travel (flat 10 mm at each end), and
  the linear one is the second, "servo" track.  The same data sheet gave the motor polarity
  (A positive moves the lever toward terminal 1), so the handbook can say "1, 2, 3 to POT 1,
  2, 3" instead of "swap the wires if it runs away".  Ask for the exact part number of
  anything the board plugs into. (PID motor board, 2026-10-24/26)

## Budgets, estimates and prices

- **Count the microcontroller's free pins before promising a feature; put telemetry on I2C.** (DroneChirp-TXR, 2026-11-22)
  - The pod's 48 pins were all spoken for, and the fourth heater loop cost two rail monitors.
  - INA3221s (three channels each of shunt current and bus voltage) and TMP1075s (32 addresses, 0x4C-0x4F clear of
    TMP117s) on the existing sensor bus restored the rails and added four thermometers, with no pins.
  - A negative rail reads on a positive-only monitor through a divider to the positive rail.

**A price marked "unverified" is a decision waiting to happen** (DroneChirp-TXR, 2026-11-24)

- **Check the price before building on the part.** Rev B's filter study chose a notch part whose price it had marked
  "distributors, unverified". The parts survey found $170.48 each (six a board) after the rows were drawn around it.
  It became about 90 % of the board's cost rise, and the owner learned of it in a status summary, not as a question. (DroneChirp-TXR, 2026-11-24)
- **When a part's real price or lead time moves the board's cost by a large factor, stop and ask,** even mid-build and
  even under a conditional go-ahead like "if they are significantly better". Better performance does not settle the cost. (DroneChirp-TXR, 2026-11-24)
- **Simulate the cheaper neighbours too.** For each expensive part, show the chain without it, or with one fewer.
  Here, three $1.74 SAW extractors came within 2-5 dB of the $170 notch, with a flatter pass band. (DroneChirp-TXR, 2026-11-24)
- **A mask is a requirement only if it is derived.** Note where each stop-band number came from before spending money
  to meet it. (DroneChirp-TXR, 2026-11-24)
- **Calibrate a timing tool against one bench figure on the same family before quoting it.** Vivado's slow-corner
  delay for a clockless path on a ZedBoard matched what it had given rev A's own path on the same chip family, and
  rev A's bench had measured two-thirds of that. The estimate for the new carriers is the tool's figure times that
  ratio, and it says so. (CostasLink-FMC, 2026-11-25)
- **Time a reloadable table as a table.** Fixed patterns with no structure (digits of pi) stop the tools from
  simplifying the logic away. (CostasLink-FMC, 2026-11-25)
- **An estimate given to the user is a file with each piece's source**, so that when a part changes the estimate
  changes with it (9 to 10 ns became 8 to 9 ns with a faster comparator, the same evening). (CostasLink-FMC, 2026-11-25)
- **Mass can be estimated from the netlist** (footprint classes times typical masses, plus FR4 and copper by layer) and
  from the cover's STL volume, before anything is built. Say it's an estimate. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Payload safety and radio silence

- **Never route flight-critical wiring through a payload board.** Read a GNSS receiver on a port the autopilot doesn't
  use. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - A u-blox receiver's per-port message rates and its I2C port's 1.5 s timeout mean the payload can't disturb the
    autopilot's UART.
  - Write the RAM layer only, never global settings, and re-apply after any reset. Log MON-COMMS as proof.
- **Near radio telescopes, nothing radiates without an explicit command.** No power-up self-test that transmits; run it
  as a commanded pre-flight check. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

## Boards for an optics lab

- **Every LED can be turned off** (Jason, 2026-11-25: "In an optics lab, it would be good to be able to turn the
  LEDs off"). All indicator current, a hardware signal bar included, goes through one switch set from software and
  read back; on at power-up, when the LEDs are needed, and dim. Say plainly what it does not reach: a carrier's own
  LEDs still need a cloth. (CostasLink-FMC, 2026-11-25)
- **A station that must agree in time with others takes the lab's reference in**: 10 MHz and 1 pps on SMA, the
  reference selectable as the FPGA's clock, and a reference out for the next board (the same request, for
  synchronizing verifiers without trusting the party under test). (CostasLink-FMC, 2026-11-25)

## Product names and trademarks

- **Check a product name against trademark rules, not just search results.** Raspberry
  Pi's rules forbid "Raspberry" as a brand for hardware; "RaspberryGPiB" was proposed and
  had to be declined.
