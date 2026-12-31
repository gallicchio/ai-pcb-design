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
  Ask the first question again of the finished bring-up plan: where does the remedy go if this step fails? One step asks whether a receiver starts
  although a line may sit low. The plan's remedy was to leave out a chip, which also takes the time pulse from every radio of the board. An unfitted
  place for one resistor costs nothing, and a cut track on the first board costs a day. (a private radio project, 2026-12-31; found by a second
  reader)
  The place is on the board now, empty: 10 kohm from that line to 3.3 V. (a private radio project, 2026-12-31; as drawn)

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
- **A research agent's facts go into the repository as a document with its sources, the same hour, each marked
  with how far it was checked.** Its report lives only in the conversation otherwise. (CostasLink-FMC, 2026-11-25)
  Ask the agent to mark every item *opened* (it read the page or PDF), *snippet* (search-result text only) or
  *memory*, and keep the marks in the document. In a survey of some fifty drone radars, tools and courses, the one
  finding that argued against the planned chirp source (another group's report of fractional-N spurs in its
  images) was a snippet from a repository that was down; without the mark it would have read as settled as the
  items around it. (DroneSAR, 2026-12-23)
- **A schematic published as a PDF with outlined text can still be read in full: render it, tile it, and have
  agents transcribe it under a printed-or-inferred rule.** `pdftotext` returned nothing from a 20-sheet KiCad PDF
  whose text is drawn as outlines, and a fetch tool returned binary. What worked:
  - `pdftoppm -r 300` for each page, then six overlapping 1400 px tiles a page with ImageMagick, so that small
    text is legible to an agent reading images;
  - four agents with five sheets each, told to write only what is printed (reference, value, pin, net, the
    author's notes word for word), to begin anything else with "Inference:", and to end with what they could not
    read;
  - a cross-check worth copying from one of them: the 463 ball numbers transcribed from the units of a 484-ball
    part were all valid and all different, which a misread would normally break.
  The result is 2,100 lines that later sessions search instead of looking at images again, and the author's own
  errata on the root sheet (a bank on the wrong voltage, a part he could not buy) came out with it. Not checked
  against the source files, which are not published. **The PDF and the transcription both stay in the ignored
  `reference/`** (next rule). (DroneSAR, 2026-12-23)
- **Find the licence before committing anything made from another person's design; a published PDF with no licence
  gives no permission to copy, and a sheet-by-sheet transcription is a copy.** This guide said "the transcription is
  ours, the drawing is not", and 2,100 lines went out with a public repository under our own open licence. The
  author's site said only "© 2026" and a name, the PDF had no notice, and none of the author's repositories held that board.
  - Look in four places: the title block (as a picture: its text may be outlines), the page the file is linked
    from, the site's footer, the author's repositories. A licence on the software, or on an earlier board, does not
    reach this one.
  - None found: commit the facts the design uses (which parts, what order, what is missing) in our own words, with a link.
  - Decide before the first push. Afterwards it takes a rewrite of every commit and a force-push, and GitHub's own
    documentation says the old commits can still be opened by whoever knows their hash.
  - A rewrite changes every later commit's hash. On that board 7 files named commits, and one of them, the test
    of the release, fetched an old board by its hash: carry the old hashes over to the new ones inside the files too,
    and compare the commits in pairs before the old history is let go.
  (DroneSAR, 2026-12-25)
- **Cut a system into boards only where no fast signal crosses, and give each cut its reason in the plan.** A
  radar's plan said "an RF head and a digitizer" and "small boards" without saying where the cut was or what it
  bought, and the owner had to ask (Jason, 2026-12-23: "Where would you break up the 'one board'? The more it's
  broken up, the more likely things are to cause problems on the drone, and the more expensive the connectors
  become, etc. But I'm not opposed to reasonable modularity if it makes sense."). What the plan says now, and what
  a plan should say for every cut:
  - what crosses it (here four differential IF pairs below 5 MHz, a reference clock, slow logic and one supply, on
    one board-to-board connector; nothing at microwave frequency, so no coax and no RF connector between boards);
  - what it buys, in the owner's terms (the risky half is proven on a board he already has; a second try at it
    does not carry the FPGA, converters and GNSS module: about $2,000 a try by a comparable board's draft order,
    against an estimated $700);
  - what it costs (a connector pair, standoffs, grams, millimetres, one more thing to shake loose);
  - what is deliberately not cut, and what is separate only because it must be (antennas, a bought computer);
  - the merged board as the alternative, and when it would be chosen.
  The owner's default is fewer boards. "A large board once failed to route" is not a reason by itself: a later
  board of his with RF, converters and an FPGA on 198 by 119 mm did route. (DroneSAR, planning, 2026-12-23)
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

- **Ask how hard a date is before planning round it.** Three holiday boards were planned with
  the nearest holiday as a deadline: one plan was "kept small on purpose" and two of its
  features were to be dropped "the moment either costs a day". The owner had set no deadline,
  and said so unasked when he answered the first questions (Jason, 2026-12-23): "If these are
  late for the holiday, that's not the end of the world." A date in a request is a target
  until the owner calls it a deadline. Ask with the first questions, write the order date as
  a target, and trade no check, review or data sheet for it. (three holiday boards,
  2026-12-23; the plans were corrected the same evening)
- **Rate each idea by the hours a person must spend at the bench to make it work, beside its
  cost and its odds.** The Halloween board's ideas table gave difficulty, cost and the chance of
  working first time. Its levitation worked, after bench sessions from 2026-11-06 to 11-11 with
  the owner at the bench for every step, three printed owls and a bat that had to be weighed
  again. Jason, choosing features for the next boards (2026-12-23): "The
  balancing bat was great, but on the high end of the 'human effort' scale for bring-up and
  debugging." Add a column: what the owner must do with his hands and eyes before the feature
  works, and whether an agent with a camera or an instrument could do it instead. (three holiday boards, 2026-12-23; a request, not yet carried through a board)
- **When a design follows a published one, mark every number and part class that came from it, and ask of each what the
  requirement alone would have chosen.** A drone radar planned after a well-documented one was reviewed from first principles
  before ordering. The architecture stood. Six inputs had no reason on record but "his": antennas of 10 dBi, 50 dB between
  them, 110 m and 5 m/s, a sweep rate of four per wavelength of travel, and a linear 1 W Wi-Fi amplifier for a steady 0.1 to
  0.25 W. The amplifier makes 2.3 to 2.8 W of heat whatever it sends and put its junction at 186 C in the stack against a limit
  of 170; antennas of 14 dBi give 8 dB of image where the I/Q receivers that had been argued over gave 3; the sweep rate an
  image needs was 243 Hz, not 386. His flying site, open fields, came along too: ours is among houses, and Wi-Fi in 240 of
  the sweep's 265 MHz had no number. The author's own regrets in the write-ups are the best list of what to question, and two
  of his four had been repeated. Keep a table in the plan, one row a choice: the reference's, ours, the reason on record. An
  empty last cell is a task. (DroneSAR, review of 2026-12-24; computed, nothing built)

- **Write the firmware against a simulated board before the schematic is drawn: it reviews the circuit.** On a board with an 8 x 8 array of coils it changed five
  things while they were still a paragraph in the plan: the comparator that ends a pulse could not guarantee one 50 ms dot at the worst corner; one
  decoder for the rows made a second limiter unnecessary; each active-low gate needed its own pull-up, since an RP2350's pins wake with a pull-down;
  the PWM's rate had to miss a multiple of the converter's; and the moving piece needed a smoother foot. (HappyBFieldDay, 2026-12-24; simulated)
- **Give an option a place of its own.** A 16 W part in the place of a 0.1 W part would have changed every board; a second footprint on the same line, not
  fitted, changes none. Let a script refuse half of the option. (a private radio project, 2026-12-30; netlist check)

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
- **Look for a data sheet in the sibling boards' folders before the web, and search their logs for the part.** An agent told Jason that the
  LTC6957's sheet could not be had, after four failed downloads; three of his other projects held it, and one of their logs already
  said that the family is in "last time buy". One `find -L ~/pcbs/*/datasheets -iname '*6957*'` and one grep would have saved the
  search, the question and a part that cannot be bought. (ECP5-white-rabbit, 2026-12-24.)
- **Before the schematic, put the driver's output table beside the receiver's input table for every pair of parts, in a script.** Each sheet had been read; four
  faults sat between two sheets: Lattice's own LVPECL33 network (2.05 V typical, 1.95 at a low supply) into an MC100EP52 that wants 2.0 V; an LVDS buffer into the same part's
  clock; a 50 ohm driver whose short-circuit current is exactly the chip's limit; a clamp that feeds an unpowered board. The script is `sim/levels.py`.
  (ECP5-white-rabbit, 2026-12-24; computed.)
- **A data sheet whose pages are pictures answers no text search: look at its pages before writing "not given".** `pdftotext`
  returns nothing from an oscillator's data sheet (YXC YSO110TR), and the notes said "no phase noise in it". Page 1, rendered
  and read, gave what the loop model needed: jitter 0.7 ps at most from 12 kHz to 20 MHz (-149 dBc/Hz if flat, 6 dB worse
  than had been assumed), 12 mA where the model had 5, and a duty cycle of 45 to 55 % that sets the synthesizer's lock window.
  The same review found an amplifier's current against power, also "not given", in its plot of efficiency against power. For
  each "not in the data sheet", say what was searched and how: the text, the tables, or the curves by eye.
  (DroneSAR-C, review of 2026-12-24)
  **And do not take the answer to another question for the missing one.** A clock chip's sheet says down to which voltage its
  memory is kept, not at which voltage it is lost. A circuit that has to clear that memory by cutting the supply needs a
  measurement, not that figure. (a private radio project, 2026-12-30)
- **Check every page number you cite against the page.** Of about forty in one project's notes three were wrong, two of them
  written from memory. Turn the data sheet into text, one file a page (`pdftotext -f N -l N`), and search it for the figure:
  a minute for all of them. (a private radio project, 2026-12-30)
  **Check it again when a new sentence leans on it.** A bridge's rating stood in a parts list for two days as "80 V", with the page of a block
  diagram. The sheet says 100 V, two pages on. It came out when "the parts behind it bear 100 V" was held against each sheet. (a private radio
  project, 2026-12-31; read)
- **Ask of each function of a chip whether it still works on the backup supply.** A real-time clock's event input can be dead
  while the clock runs from its coin cell. To remember an event while the main supply is gone, put a flip-flop on the cell
  (0.9 uA). (a private radio project, 2026-12-30; from the data sheets, not built)
  And whether the change-over itself is on: the RV-3032-C7 is delivered with it off (register 0xC0, BSM = 00), so what its memory should keep is gone
  at the first power cut. Set it at every start, but only after the chip has loaded its stored settings, and keep the chip from loading them again
  ([when a chip reloads itself](../firmware/stored-state-and-limits.md#power-cuts-and-stored-state)); write the value on the board's page. (a private radio
  project, 2026-12-30; from its manual; corrected the same day: "at every start" alone was overwritten 66 ms after power-on)
- **A diode "or" from a coin cell leaks through the diode that does not conduct: add its reverse current to the backup budget, hot.** With the board
  off, 3 V stand across it. A BAT54C leaks 0.4 uA at 25 C and 27 uA at 85 C (typical), beside a clock chip that takes 0.16 uA: a 40 mAh cell is empty
  in two months in a hot car. A BAS70-05 leaks 0.4 uA at 75 C and 10 V and drops 0.1 V more. (a private radio project, 2026-12-30; from the data
  sheets)
- **Read a circuit's topology from the drawing, never from the text that comes out of the PDF.** In the text a 24.9 ohm gate feed seemed to join at
  the input; the drawing shows it at the gate. With the wrong joint the model missed the measured gain by 4 dB, with the right one by 1.6 dB, although
  the transistor's own model fitted the maker's curves within 0.04 dB. (a private radio project, 2026-12-30; simulated against the maker's table)
- **When a script pulls one rating out of many data sheets, let it list the sheets that gave nothing.** A search for "power" over some two dozen balun
  sheets gave no figure for at least five, did not say so, and was cut short by `head` as well. One of the five was rated 2 W and met the requirement;
  it was found by searching those sheets again before "none does" was written. (a private radio project, 2026-12-30)
- **A chip whose full data sheet is secret may be described completely by its neighbours.** The ATECC608C's sheet needs an agreement; the "complete"
  sheets of its pre-configured variants, and the constants and tables in the maker's open library, gave every command, bit and typical time that a
  driver needed. Write down document, revision and page for each, and list what is still open with the one command on a real chip that would settle
  it. (a private radio project, 2026-12-30; read, not tried on a chip)

## Parts the board plugs into

- **Decode the off-board part's order code before trusting "a 10k linear track".**  The lab's
  fader turned out to be a Bourns PSM01-082A-103B2, not the SparkFun part the design assumed:
  its "B2" taper is linear only from 10 % to 90 % of the travel (flat 10 mm at each end), and
  the linear one is the second, "servo" track.  The same data sheet gave the motor polarity
  (A positive moves the lever toward terminal 1), so the handbook can say "1, 2, 3 to POT 1,
  2, 3" instead of "swap the wires if it runs away".  Ask for the exact part number of
  anything the board plugs into. (PID motor board, 2026-10-24/26)
- **A bought board's "USB-C" may be power and a serial console only: read its schematic before planning a data link over
  it.** A radio module's published schematic led its USB-C socket to a USB-to-serial chip and the 5 V supply, and left the
  processor's own USB pins open. The network link that was planned over that socket had to become a second Ethernet port,
  which changed the architecture. (a private radio project, 2026-12-30)
- **Open the schematic of a bought module up to its jack, and compare the most that each jack can give with the most that the other side bears.** Do
  not compare nominal with nominal. A module's transceiver chip gives 8 dBm by its data sheet, but the module has an amplifier behind the chip: up to
  about +21 dBm, into a board that takes +10. The other way round, its receiver bears 2.5 dBm and could be given about 20. A 15 dB pad cures the
  first, a clamp or a limiter the second. (a private radio project, 2026-12-30; from schematics and data sheets, the amplifier's figure at second
  hand)

## Budgets, estimates and prices

- **Count the microcontroller's free pins before promising a feature; put telemetry on I2C.** (DroneChirp-TXR, 2026-11-22)
  - The pod's 48 pins were all spoken for, and the fourth heater loop cost two rail monitors.
  - INA3221s (three channels each of shunt current and bus voltage) and TMP1075s (32 addresses, 0x4C-0x4F clear of
    TMP117s) on the existing sensor bus restored the rails and added four thermometers, with no pins.
  - A negative rail reads on a positive-only monitor through a divider to the positive rail.

- **An error budget lists the terms that are not electronics.** A budget for a drone transmitter's time of sending had fifteen electronic
  and atmospheric terms and came to 11.8 ps. It lacked the lever arm between the two antennas on the airframe (0.6 m and 1 degree of attitude:
  17.5 ps, the largest term of all), the antenna's carrier wind-up as the drone yaws (1.76 ps a degree) and the ionosphere. An auditor told to
  ask "what is not in this list" found all three, and the total became 22.5 ps. Mark each term as published, computed, bounded or assumed, and
  print what share of the squared sum the assumed ones carry (85 % here). (DroneChirp-ECP5, audit of 2026-12-28; a model)
- **State a shortfall in the unit that the user feels.** "12 W short" says little; "0 to 2.8 dB less transmit power, by
  channel" can be decided on. (a private radio project, 2026-12-30)
  Heat likewise: "101 K above the air without a pause" sounds like a failure; "59 % of the time in air of 25 C, 34 % at 50 C, always on a metal plate"
  tells the user what to do. (a private radio project, 2026-12-30; computed on the layout's copper)
  Turn a table round into the number that the user can set: "64 C at 50 %" is a finding, "33 % of the time holds 60 C" is a rule for the program. (a
  private radio project, 2026-12-30; computed)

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
- **A safety figure that was derived is computed again when its inputs are solved.** The distance to keep from a transmitting antenna was computed
  from an assumed gain of 5 dBi and rounded to a rule of 3 m. The field solver gave 5.5 dBi, and with a reflection from the ground the computed
  distance became 3.0 m: no margin. The rule is 4 m now. Let the tool read each power, gain and cable loss from its owner's published file and print
  where each came from. With the solved figures no radio range of that project moved by more than 0.1 km, which is worth knowing too. (a private radio
  project, 2026-12-30; computed)

## Payload safety and radio silence

- **List everything else on the airframe that transmits, against the payload's band.** A radar was planned for
  5650 to 5925 MHz and the owner then named 5-inch and 7-inch FPV quadcopters as its airframes: their analog and
  digital video links use that same band, and so do Wi-Fi channels 149 to 165 on a companion computer. A video
  transmitter of 25 mW to 1 W, tens of centimetres from the receive antenna and inside the receiver's band-pass,
  would swamp it, and the radar's sweep would cross the video channel 900 times a second. The plan now says: no
  5.8 GHz video on a radar flight, the recorder's Wi-Fi on 2.4 GHz or off, the autopilot flies the line. Check
  control, telemetry, video, Wi-Fi, remote ID and their harmonics the same way for any payload that receives.
  (DroneSAR, planning, 2026-12-23; from the band plans as remembered, nothing measured.)
- **In a band shared with Wi-Fi, put a number on the other users before choosing where to fly.** A burst of power P at the
  receive jack, on while an FMCW sweep crosses its channel, multiplies that sweep's noise by 1 + w P / (N0 B), B the whole
  sweep and w the window's weight there; the channel's width cancels. For 265 MHz at 5.8 GHz from 110 m, with published duty
  factors and an airborne measurement as the check, the image's noise rises 2 to 7 dB over a suburb, up to 13 dB over a
  campus with outdoor access points, and 0.2 dB over open country. Antenna gain raises the echoes and leaves a field of
  emitters where it was. Two more points from the same review. The part of the band offered as a refuge (5650 to 5725 MHz) is
  where access points must vacate for radar, and a 1 ms chirp is inside their test waveform: it is the worst place. And cutting
  a burst out of a sweep works only behind a real anti-alias filter: with one pole a fold was 14 dB down and the cut cost 16
  to 18 dB, with four poles 0.5 to 2.3 dB. A listen-only flight measures all of it and transmits nothing.
  (DroneSAR, review of 2026-12-24; a model from the literature, nothing measured)
- **What is strong enough to spoil an FMCW image is strong enough to be seen in the sweep; take it out, and never leave the hole.** The receiver hears 3 MHz of a 265 MHz sweep at a time, so an emitter that doubles the image's noise stands 19 dB
  over the noise while the sweep crosses it. Find it as what the neighbouring sweeps do not foretell. In a whole simulated recording a suburb's Wi-Fi added 5.2 dB to the image: hits cut to zero 21.7 (the strong echoes smear), filled from six
  neighbours 1.2, a weighted least-squares fit of the ground 0.2. Clocks of the payload's own computer count too: ten tones of -97 dBm at the jack cost 3 dB, so put "listen with everything on, nothing sent" into the bring-up.
  (DroneSAR, `processing/interference.py`, 2026-12-29; simulated)
- **Never route flight-critical wiring through a payload board.** Read a GNSS receiver on a port the autopilot doesn't
  use. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
  - A u-blox receiver's per-port message rates and its I2C port's 1.5 s timeout mean the payload can't disturb the
    autopilot's UART.
  - Write the RAM layer only, never global settings, and re-apply after any reset. Log MON-COMMS as proof.
- **Near radio telescopes, nothing radiates without an explicit command.** No power-up self-test that transmits; run it
  as a commanded pre-flight check. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **A second band means reading its rules from the text again: the list of emissions changes with the band.** A C-band
  amateur radar blanks its amplifier for 0.1 ms between sweeps, which is fine at 5 cm, where 47 CFR 97.305(c) lists "pulse".
  The 3 cm row does not, and footnote US128 forbids pulsed emissions at 10 to 10.5 GHz to all but the military; whether a
  sweep with gaps is a pulse, no ruling says. The X-band head therefore sweeps up and down with its carrier on, which also
  removed the fly-back its loop would have had to settle. Read the allocation table's footnotes and the emission row for
  each band from the regulator's own text, not from a summary of the neighbouring band, before the block diagram: here it
  changed the waveform. (DroneSAR-X, survey of 2026-12-24; a reading, not advice)
- **An instrument with a return date puts what only it can measure first, and that is usually the cheap passive hardware.**
  A 20 GHz network analyzer was the owner's for four more months, and the plan had the 10 GHz head last, behind a 5.8 GHz
  head not yet ordered. What needs that analyzer is the antenna panel and the board's lines, launches, divider and filter
  lands, and none of those needs the head, a chip or a missing data sheet. They became two boards at the front of the
  order, a panel and a coupon of the head's stack-up, and the head kept its place. Ask of each borrowed instrument what
  only it can measure, and whether that can be built without the rest. (DroneSAR-X, 2026-12-24; a plan, nothing built)
- **Before taking a part on a risk, put the risk in the system's own units and look for a sibling on the same pads.** A
  receiver chip's noise below 5 MHz was in no data sheet, and the owner chose not to buy its evaluation board. Two things
  made that a fair bet. The budget script, given noise corners of 0.3 to 10 MHz, said the far swath loses 1 dB at 1 MHz
  and 6 dB at 10 MHz, and the near swath has 20 dB to spare. And the maker's part for the neighbouring band, whose sheet
  does show its outputs flat from 1 Hz, has the same 32 terminals at the same numbers: a land pattern drawn from both
  drawings and one regulator set by a resistor (4 V or 5 V) keep the second chip open. The board then measures the unknown
  itself, with its input on a load. (DroneSAR-X, HMC1113LP5E and HMC908A, 2026-12-24; data sheets compared, nothing built)
- **A power amplifier's headline figures have a duty cycle: find the row for yours, and plan at that row.** An X-band
  amplifier was chosen from its product page for 28.5 dBm at 50 % efficiency, for a radar whose carrier never goes off.
  Its data sheet gives those figures "pulsed VD", 0.1 ms at 10 %, on every table and curve. One row of the thermal table
  is for a continuous carrier: 26.4 dBm at 10 dBm in, 260 mA, a third of the supply into the load. That row became the
  design point, and it happened to be what the level plan asked. The same sheet showed what no product page does: a
  -5 V rail for its bias network, an enable that is on at -5 V and off at 0 V, and an order of supplies, which are a
  rail, a level shifter and a drain switch on the schematic. Read the test conditions under each table before the
  figures in it, and write down which of them your use breaks. (DroneSAR-X, QPA0813 Rev. C, 2026-12-24; read, nothing
  built)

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
