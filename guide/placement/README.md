# Placement

Read before the floorplan, and whenever a part moves.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Measure how far every passive stands from the pin it serves, on every build, and gate on it](placement.md#passives-at-their-pins)
- [A placer's model of the back must be KiCad's](placement.md#reversed-parts-on-the-back)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- One relation per row, enforced: [silkscreen/silkscreen.md](../silkscreen/silkscreen.md#connector-labels)
- Sort a planned board's FAILs into "routing will fix it" and "only placement can" before any campaign: [routing/router-and-closure.md](../routing/router-and-closure.md#closure-campaigns)
- RF matching, decoupling and bias parts are anchored by hand to the pad they serve, and the build measures the distance: [rf/lines-launches-and-layout.md](../rf/lines-launches-and-layout.md#laying-out-the-rf-chain)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [placement.md](placement.md) | Placement | 58 | 32 KB (~8k tokens) | 2026-12-31 |
| [placers-and-keep-outs.md](placers-and-keep-outs.md) | Placing by rule: anchors, placers and keep-outs | 27 | 17 KB (~4k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Placement](placement.md)

**[Floorplan and orientation](placement.md#floorplan-and-orientation)** (19 rules, newest 2026-12-31)

- Floorplan first: Decide where the connectors and blocks go
- Orientation: Placement follows the schematic: a horizontal series resistor is horizontal on the board, along the trace; a vertical shunt is ver
- Rotation: Verify what 0/90/180/270 actually do to each footprint's pads before relying on them
- Blocks: Each functional block sits in a silkscreen box
- Unshielded inductors couple when they lie in line along their axes: space them or turn one 90° (Rosenberg)
- Aggressors and victims (Rosenberg). Switching converters, motor and coil drivers and fast logic are aggressors; receivers, ADCs, sensors and high-gain analog are victims
- Turn power parts so their current pins face their loads
- Keep a corridor for the board's long lines before the tiles are laid
- Plan each tile's crossings before its coordinates
- A board's fixed furniture must yield to its parts
- A dual op amp in SOIC-8 rarely fits a cell's quarter; two SOT-23-5 singles usually do
- Count the lines through each corridor, layer by layer, before placing anything in it
- Then move parts to the pins they belong to
- When two rows of pins meet in opposite order, every line changes layer once: find the side where they meet in the same order before choosing the floorplan
- The tallest part that cannot go on the back sets the height: list what cannot go where before drawing
- Add up the parts' courtyards zone by zone before the outline is fixed
- A floorplan check must know what goes on outside the blocks
- Measure a promised distance, do not only draw it
- Choose the size of a shield's frame from a packing estimate before placing

**[Passives at their pins](placement.md#passives-at-their-pins)** (14 rules, newest 2026-12-31)

- Decoupling at the pins: straight to a ground via, on the back if that is closer (ECP5 P9, Icepi P28)
- Place an amplifier's feedback, gain and shunt resistors at its pins, by hand, and check the pair order first
- A shunt-at-pin rule on an ADC's inputs walls its neighbours
- Check a placement change on a board built from it
- Judge decoupling by copper path, not distance, and again after every new routing
- Measure how far every passive stands from the pin it serves, on every build, and gate on it
- The critical cell by hand, the same for each channel
- A differential drive network is a cell laid by hand, both polarities mirror images, and its pin nodes are measured
- After a re-floorplan, ask of every regulator how far it now is from its load
- A switcher's small input capacitor gets its own gate, against VIN and GND both
- A rail gate held only by a pour is luck: put a part beside the connector pins it hangs on
- Gate every part the placer put by a home pin on its distance from that pin
- Put a grown board's new circuits in the new area
- The smallest decoupling capacitor goes within 1 mm of the pin it serves

**[Courtyards and clearances](placement.md#courtyards-and-clearances)** (11 rules, newest 2026-12-30)

- Room to assemble: parts packed tighter than the assembler's spacing rules cannot be placed, inspected or reworked (JLCPCB publishes its own)
- Pin-header footprints anchor on pin 1
- A part moved by hand gets the hole check before the build
- A connector's courtyard is what the placer says, not the body
- Get the geometry from KiCad, not from memory
- Place against courtyards before the first DRC
- An automatic placer optimises what it is told
- A pad 0.3 mm from two straight edges is nearer than 0.3 mm to the rounded corner between them
- Raspberry Pi's 0402 footprints draw their courtyard inside their own pads,
- An LTCC filter's suggested land pattern is wider than its body, and drilled
- A shield frame's footprint needs a courtyard shaped as a ring

**[Placing for routability](placement.md#placing-for-routability)** (10 rules, newest 2026-11-27)

- Low-noise LDOs at their loads; only the switchers' buses cross the board
- Turn a flow-through part so that no pin faces its neighbour
- Two fine-pitch chips facing each other need room for both fan-outs: 1.8 mm for a pin's two rows of vias, and the same for the chip opposite
- An anchored chip can stand in another chip's fan-out rows and nothing says so
- A part placed at a chip's pins must leave those pins their vias
- A late batch of additions can break a board that routed before
- Test pads belong beside their sources
- A through-hole jack takes both sides
- Pick-off resistors go on the line they tap
- Courtyard overlap tests miss what DRC finds

**[Reversed parts on the back](placement.md#reversed-parts-on-the-back)** (2 rules, newest 2026-12-01)

- Read every hand-placed part's pads back from the board
- A placer's model of the back must be KiCad's

**[Fiducials and layer markers](placement.md#fiducials-and-layer-markers)** (2 rules, newest 2026-12-26)

- Fiducials: three on the board, at three corners and as far apart as possible, and three more at the corners of a box round each fine-pitch part (Rosenberg)
- Layer markers: each copper layer's number in copper on that layer, all at one spot, so the fab (and anyone holding the board against a light) can

### [Placing by rule: anchors, placers and keep-outs](placers-and-keep-outs.md)

**[Rule-based placement](placers-and-keep-outs.md#rule-based-placement)** (16 rules, newest 2026-12-30)

- Three hundred passives are placed by rule, not by hand, and the rules are the schematic's own
- A series part placed at the midpoint of a long line strands it under whatever is there
- A hand anchor keyed by reference follows the number, not the part
- Check that every shunt's signal pad is the one nearer its chip, in code, after placing
- Measure the placement before routing it
- A floorplan's anchors go stale when a fixed part moves
- A greedy legalizer beats pushing apart
- An annealer places by wire length, and wire length does not know what is noisy
- For a block of 15 to 45 parts, annealing works well, if the rules name the few distances that matter
- Report every anchored part the placer moved off its anchor
- A chip that has a hand-placed cell is fixed in place
- Anchors go stale: A second case of "A floorplan's anchors go stale when a fixed part moves": a level translator and an oscillator anchored two days
- "Anchored parts moved off their anchors" must stop the run, not scroll past
- Placer boxes that include the courtyard's line width; a placement-only run before every long route
- A free patch for a part means free of the copper laid before it too, and a crossing track has no end inside
- A legalizer's small move can split a chip from its cell

**[Keep-outs in the placer](placers-and-keep-outs.md#keep-outs-in-the-placer)** (11 rules, newest 2026-12-10)

- Planned copper taken as the placer's keep-out must not vanish because a part is not placed yet
- Reserve every labelled connector's name-and-limit strip in the placer, not only the edge rows
- Keep a band round every fine-pitch chip free of parts, in the placement, before any fan-out is planned
- The band holds on the OTHER face too: no part straight under or over a fine-pitch chip's pin field
- Keep the 50 Ω runs between fixed parts free of every other part
- Check every placement candidate against the outline before offering it
- Give a regulator cluster the room its parts need before adding to it
- Keep the general placer out of RF areas, and DRC every planned build
- Bottom parts block through-vias
- Mirror a differential pair's legs by hand
- Keep the connector's pad field free on the top face too
<!-- index:end -->
