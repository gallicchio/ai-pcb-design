# Placing by rule: anchors, placers and keep-outs

A placement that a script makes: which part is tied to which pin, what an automatic placer may move, and what it has to leave free.

## Rule-based placement

- **Three hundred passives are placed by rule, not by hand, and the rules are the schematic's own**
  (CostasLink, 2026-10-09, gen/placement.py): a shunt stands perpendicular at the pin it serves, outside
  the chip's courtyard, its signal pad nearest the chip; a series part lies on the line between the two
  pads it joins; a part whose far end's net has nothing placed yet hangs off its known end and becomes
  the next part's anchor; a capacitor between a rail and ground belongs to the chip the SCHEMATIC drew
  it beside (the netlist cannot say: read the sheets' symbol positions and take the nearest chip on that
  rail on the same sheet); a part hangs off a chip pin, then a placed passive, then a jumper, and off a
  40-pin connector last.  Then push apart until no courtyards overlap (outward first, then sideways,
  then a spiral), report what stayed overlapping, and draw the plan (courtyards, pads, designators) to
  look at BEFORE KiCad: the picture found the socket mirrored and the USB-C turned into the board,
  which the overlap count could not.
- **A series part placed at the midpoint of a long line strands it under whatever is there**
  (CostasLink, 2026-10-09).  The rule "a series part lies on the line between the two pads it joins"
  put the slow Q stage's 1 k resistors in the middle of a 32 mm run, under the RX synthesizer, and the
  resolver could not push them out of its fan band.  When a two-terminal part's two ends are far apart
  the placement is wrong, not the part: move the destination (the slow comparators went under their
  stage, 5 mm away) and the rule works again.  Print the span of every rule-placed series part and
  look at the long ones.
- **A hand anchor keyed by reference follows the number, not the part.** References are handed out
  in drawing order, so adding one part to a schematic helper renumbers every part drawn after it
  on that sheet. CostasLink's Q arm gained a trim resistor in Response 14, and its two anchored
  feedback resistors slid to R117 and R118. The anchor for "R116" then placed the new trim where a
  feedback resistor belonged, and the routing failed there. After any schematic change, check each
  anchored passive's value and nets against what its anchor's comment says it is. Better, give the
  parts you anchor explicit references in the generator.
- **Check that every shunt's signal pad is the one nearer its chip, in code, after placing**
  (CostasLink, 2026-10-09, Response 9).  The rule that turns a two-terminal part to stand at a pin
  had its sense inverted for parts above or below a chip (KiCad's rot 90 puts local -x at +y, i.e.
  below), so every rail capacitor and every shunt on a chip's top or bottom row faced the pin with
  its GROUND pad, and the fan-out planner then reported "C126.2 GND" in front of pin after pin.
  The picture of the plan could not show it (a 0402 looks the same either way round); a six-line
  check that measures both pads' distances to the pin found 65 of 65 wrong, and 0 after the fix.
  Any rule that orients a part by a case split needs a measurement after it, not a reading of it.

**A generated board that will not route: placement first** (CostasLink-FMC, Prompts 13 and 15, 2026-11-26; 688 parts
on a 120 × 68.5 mm six-layer FMC module). Its routing went from 84 nets in pieces to 40 by changing the placement
and the planned copper, not the router:
- **Measure the placement before routing it.** For every two-pin part, the distance to the nearest other part on
  any of its signal nets (`tools/placement_spread.py`). 155 of 388 were more than 5 mm away, 26 more than 20 mm:
  every one a long net across the board. A bigger board (140 mm) routed no better: the walls were local.

- **A floorplan's anchors go stale when a fixed part moves.** The vertical jacks were spread for a torque wrench after
  the anchors round them were drawn; the anchors then overlapped by 1,435 mm², and the legalizer threw 51 anchored
  chips 1-23 mm. The passives' places, worked out from the anchors, stayed behind. (CostasLink-FMC, 2026-11-26)
  - Move each passive with its chip's displacement in the legalizer.
  - Let small resistors, capacitors, inductors and beads off the 50 Ω nets take the back face where the front's
    nearest free spot is further away (0.8 mm of distance is worth a via).
  - Place the chips by annealing from the anchors (`gen/chip_place.py`): wire length through series parts (a
    resistor between two signal nets joins them), local supplies at a third, 50 Ω-class nets at four times, room
    for each chip's passives, the fixed parts and edge as walls, and a spring of 1 per mm back to the anchor. Start
    cold (about three millimetres of wire): a start at the overlap's own scale let every chip wander 50-70 mm.
    Keep the switchers' hot loops and the input protection on their hand anchors.
- **A greedy legalizer beats pushing apart.** Pairwise push-apart of 687 parts left 418 overlaps after 400
  rounds; placing chips first, then each passive in the model's order at the nearest free spot to where its rule
  puts it (a 0.2 mm spiral, both axes tried), left none in 20 s. (CostasLink-FMC, 2026-11-25)
- **An annealer places by wire length, and wire length does not know what is noisy.** It put a charge pump 8 mm from
  the demodulator, a VCXO 18 mm from its synthesizer with 70 mm of control line through the logic, and nine
  comparators over 30 mm. Place every chip on a hand anchor by function, and let the program only make the
  passives fit. Run it with the annealing off once the anchors are deliberate: at one per millimetre of spring it
  still moved chips 30 mm, and swapped two of them. (CostasLink-FMC, 2026-11-26)
  It also stood an I2C pull-up inside the pour of a 6 V converter's switch node, and every rule passed. List the foreign pads inside each switching pour before routing.
  (DroneSAR-D, 2026-12-25)
- **For a block of 15 to 45 parts, annealing works well, if the rules name the few distances that matter.** (BenchPower,
  2026-12-23) A repeated block is solved once as a tile and copied: the anchors and keep-outs given by hand, a weighted
  spring from a pad to a pad for each short connection (gate, sense, bootstrap, bypass), no overlap of courtyards, 60
  to 90 starts in parallel, the best kept in a file with a hash of its rules. 20 s to 3 minutes a tile; 13 tiles hold
  a thousand parts, and the bypass and Kelvin checks passed on what it gave.
  - **Do not solve a good tile again to add a part.** Three late parts gave a new arrangement each time, 5 % better by
    its own cost and worse for the copper planned over it: twice it cut a 5 A lane. List the free spots by distance
    to the pins the part serves, and put it in one (a 40-line script).
  - **Include the fixed parts just outside each region,** or the parts pull towards nothing. (a private radio project, 2026-12-30)
- **Report every anchored part the placer moved off its anchor.** An anchor that does not fit (5.9 mm of pads in a
  6.4 mm gap between two jacks) is not an error to a legalizer: the chip went 3.8 mm into a row of drivers, a latency
  line ran under its body, and two nets failed on every route for days. The same report found three of four status
  LEDs pulled out of their row at the board's edge. Since CostasLink-FMC rev B (2026-12-01) a part more than 5 mm
  off its anchor also stops the run: see "'Anchored parts moved off their anchors' must stop the run, not scroll
  past". (CostasLink-FMC, 2026-11-27)
  - **Then ask why it moved them, before fixing them in place.** I took the LEDs for parts drawn toward their pins,
    fixed them in the row, and routed for two hours: the row crossed a mounting hole's pad, which is what the placer
    had been moving them off. One LED was shorted to the hole. A placer's "moved" line is a finding about the
    anchor until shown otherwise, and the placement step now stops when a part stands on a hole or a fiducial.
- **A chip that has a hand-placed cell is fixed in place.** The cell is laid about the chip's anchor; if the
  legaliser then moves the chip, the cell stays behind (a reference capacitor was 6 mm from its DAC, under
  another chip). And a cell part must clear its own chip's courtyard and every lane, or it is the chip that moves. (CostasLink-FMC, 2026-11-27)
- **Anchors go stale.** A second case of "A floorplan's anchors go stale when a fixed part moves": a level
  translator and an oscillator anchored two days earlier stood against an ADC's analog pins after the ADC was
  turned, and its reference capacitors were 6 mm out beyond them. When a chip is
  moved or turned, look again at everything anchored within a centimetre of it. (CostasLink-FMC, 2026-11-27)
- **"Anchored parts moved off their anchors" must stop the run, not scroll past** (CostasLink-FMC rev B, 2026-12-01).
  A comment added at the end of one floorplan line, `"U101": (...),  # on the back ...`, swallowed the two anchors
  written after it on the same line. The two chips they placed drifted onto the TCXO's place. The TCXO, a DAC and
  an inverter were then pushed 5 to 12.6 mm off theirs. One DAC's SPI pin ended up walled in by a regulator's
  pins, and two full routes ended with that net in pieces. Every run's log said "U932 12.6 mm", and nobody read it.
  The generator now refuses to route when any anchored part lands more than 5 mm off its anchor. Two rules:
  - never put a comment at the end of a line that holds more than one dict entry;
  - read the placer's moved list after every floorplan edit.
- **Placer boxes that include the courtyard's line width; a placement-only run before every long route** (same day).
  Offsets computed from the courtyard's outline (an 0402's 0.46 mm half-height) left five overlaps; the placer's
  boxes add half the 0.05 mm line (0.505). A run that stops after placement and the planned copper takes 5 minutes
  and catches overlaps and keep-out breaches before an 80-minute route. (CostasLink-FMC rev B, 2026-12-09)
- **A free patch for a part means free of the copper laid before it too, and a crossing track has no end inside**
  (same day). The EEPROM's first new place, 12 mm from its pins, was free of courtyards and of every track that
  ended inside it. Eight LVDS pairs, routed first and frozen, ran straight across it on the same face and between the
  SOIC's two rows of pins. That is legal copper under a body, but it walled three of the part's nets in, and the route
  left them in pieces. Search for a place against the courtyards and the frozen nets' copper, clipping each segment to
  the box, and run the placement-only pass before the long route. (CostasLink-FMC rev B, 2026-12-09)
- **A legalizer's small move can split a chip from its cell** (same day). A comparator's anchor moved 0.5 mm. The
  legalizer set the chip back 0.2 mm, under the 0.3 mm it reports, and the chip's cell stayed at the anchor. The via
  in the chip's pad then met a capacitor on the back. Anchor a chip where it lands, and compare the chip with its
  cell, not with the anchor. (CostasLink-FMC D+2, 2026-12-16)

## Keep-outs in the placer

- **Planned copper taken as the placer's keep-out must not vanish because a part is not placed yet**
  (DroneChirp-TXR RC3, 2026-12-01). The row function read the pad positions of parts that the same pass
  placed later, raised KeyError, and the caller's `except KeyError: pass` dropped every row silently: a
  capacitor landed on the heater bus's escape line. Draw rows round anchored parts (fixed x, y, turn,
  face), let the row function return its rows when a part is not yet placed, check positions only when
  routing, and print the keep-out count so an empty list shows.
- **Reserve every labelled connector's name-and-limit strip in the placer, not only the edge
  rows.**  CostasLink's REF OUT jack (J108) was in no label row, so nothing kept its strip clear;
  when build 18's reshuffle moved a tap resistor under its name, the silkscreen found no place for
  "25 MHz, 1.6 Vpp/50R" and the release's label gate failed.
- **Keep a band round every fine-pitch chip free of parts, in the placement, before any fan-out is
  planned** (CostasLink, 2026-10-09).  OWLternating Current's fan reported the pins it could not
  serve and the parts were moved by hand; with 25 chips that is a day.  Give the placer the rule:
  a chip of 16 pads or more owns a band (1.8 mm beyond its courtyard) that no part may stand in; its
  own shunts are placed just outside the band, and the resolver pushes everything else out.  The fan's
  vias then always have the room they need, and the fan's "why" list shrinks to the parts placed
  before the rule existed.
- **The band holds on the OTHER face too: no part straight under or over a fine-pitch chip's pin field**
  (DroneChirp-TXR RC3, 2026-12-02).  A through via meets both faces, so a 0402 on B under a QFN's pin row on F takes
  every via spot those pins have, and a part on F over a B chip does the same to it.  A nearest-spot placer ("put the
  pull-up at the pin it serves") does this by itself: it found the B side free under a PLL and a pMCU and put pulls,
  filter parts and a converter's caps there, and 23 nets were left in pieces in all 8 seeds of a campaign.  The
  diagnosis that found it was a trial route of each failed net ALONE on the planned board, naming for each walled-in
  pocket what bans each via spot (0 of 600 cells free; banned by the other face's pads).  Give the placer the rule
  (keep off a 10-pad-or-more chip's courtyard + 1 mm on the other face, unless no other spot is left, and say so);
  a decoupling capacitor under its own chip is the one case to allow on purpose, with its vias planned.
- **Keep the 50 Ω runs between fixed parts free of every other part.** A line is not a part, so the annealer and the
  legalizer put the RF detector on the line between the last gain stage and the balun, and the line went round it
  at 0.15 mm. Make each straight run between two fixed pads of a 50 Ω net a keep-out ±0.9 mm wide before placing. (CostasLink-FMC, 2026-11-26)
- **Check every placement candidate against the outline before offering it** (DroneChirp-TXR RC3, 2026-12-10). The
  thermal gate's model takes a heater position as a point and computes a result for any point, on the board or off it.
  A "cold-end corner" offered to the owner as a site for Q501 was the cutaway beside the tongue, outside the board. The
  owner chose it before the error was found. Test candidates against the board outline, its slots and its cutaways in
  the script that generates them, and draw the shortlist on the board.
- **Give a regulator cluster the room its parts need before adding to it.** An 8 mm cold-end strip held three LDOs.
  Adding their telemetry shunts made the automatic placer push an NR/SS capacitor 12 mm away, into the heated zone.
  Check that every part of a regulator stays in its region, and move the slot rather than accept a scattered cluster. (DroneChirp-TXR, 2026-11-22)
- **Keep the general placer out of RF areas, and DRC every planned build.** Pushed by collisions, it had parked
  control-line capacitors between DroneChirp-TXR's filter rows and a 1206 heater sense resistor across the high band's
  line, which would have shorted it to ground. A top-layer keep-out over each bank (placement.BANK_KEEP), and the same
  keep-out for the router after the switches' fan-outs, fixed both. (DroneChirp-TXR, 2026-11-22)
- **Bottom parts block through-vias.** A TMP1075 and a heater resistor on the bottom under the GHz rows left no room for
  seven arm ground vias. Reserve the bottom under any via field (placement.BANK_KEEP_BOTTOM), and give the thermal
  search the same keep-out. (DroneChirp-TXR, 2026-11-22)
- **Mirror a differential pair's legs by hand.** The flip-flop's Q and Q-bar DC blocks were 3.9 and 4.6 mm out to
  either side (2.7 mm of skew), with Q's feed choke 7 mm from its node. Hand-placed (placement.ff_legs), the two
  blocks straddle the pins 2.05 mm apart, each choke lies outward from its block's pad, and each tap stands beside the
  chip's courtyard above it. (DroneChirp-TXR, 2026-11-22)
- **Keep the connector's pad field free on the top face too.** A back-side connector's lines go down through vias
  next to its pads; parts above it block the via spots. A keep-out over the field, in the placer. (CostasLink-FMC, 2026-11-25)
