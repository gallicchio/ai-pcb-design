# Routing

Read before any copper is laid. The files follow the order of the work: stack-up, pours and fan-out; planned copper; the router and closure, with trials and diagnosis for a board that does not close; then tidy passes and checks.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [Ground: Keep an unbroken ground reference under every fast signal, and ground, never a supply plane, under every RF and accurate analog si](stackup-pours-and-fanout.md#stack-up-ground-and-layout-basics)
- [Plan every fine-pitch chip's fan-out; never leave it to the router](stackup-pours-and-fanout.md#fine-pitch-fan-out)
- [No vias in holes](stackup-pours-and-fanout.md#stack-up-ground-and-layout-basics)
- [And every RF net's length against the shortest path through its pads](cleanup-and-checks.md#net-length-and-detour-checks)
- [A near-miss join is bounded by its own length, not by its target's box, and is tested for clearance](cleanup-and-checks.md#tidy-passes-after-routing)
- [A clean-up that removes "dangling" stubs must check that nothing comes apart](cleanup-and-checks.md#tidy-passes-after-routing)
- [A pad and a via of the same net are invisible to DRC, and solder still drains into the via](stackup-pours-and-fanout.md#fine-pitch-fan-out)
- [A net can pass DRC whole and be held together by two shapes' edges](planned-copper.md#joins-that-kicad-recognises)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- Power: Distribute it in pours or wide traces: [power/power.md](../power/power.md#current-in-copper-vias-and-connectors)
- Fill zones in the file you ship: [manufacturing/fab-package-and-order.md](../manufacturing/order-form-and-release.md#release-folder-and-upload-files)
- A ground-piece search must not walk through a zone object: [kicad/kicad.md](../kicad/kicad.md#drc-connectivity-and-net-classes)
- JLC06161H-7628 as JLCPCB's Layer Stackup dialog lists it: [manufacturing/fab-package-and-order.md](../manufacturing/order-form-and-release.md#order-form-options)
- What an 8-layer, impedance-controlled order costs at JLCPCB (a real quote, DroneChirp-ECP5, 2026-12-01): [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#bom-and-cost)
- Where a via must change to an inner layer, antipad every plane layer past its joined span: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#fast-vias-stubs-and-branches)
- Ground, not a supply plane, under every accurate analog signal: [analog/accurate-analog.md](../analog/accurate-analog.md#accurate-analog-signals)
- Late power fixes must not disturb other nets' copper: [power/power.md](../power/power.md#decoupling-and-rail-impedance)
- A fine board's DRC still uses each net's class: [kicad/kicad.md](../kicad/kicad.md#drc-connectivity-and-net-classes)
- Never leave an RF filter's shunt arms to the autorouter: [rf/amplifiers-and-filters.md](../rf/amplifiers-and-filters.md#lumped-filter-design-and-layout)
- Turn each of the last board's bench findings into a gate on the routed copper, not a line in the notes: [verification/writing-checks.md](../verification/writing-checks.md#checks-that-can-fail)
- A mounting hole's foot is a keep-out for other nets' copper on both outer faces: [mechanical/mechanical.md](../mechanical/mechanical.md#board-outline-holes-and-cable-room)
- Match differential pairs in delay, not length, and keep both legs on one layer class: [fast-digital/fast-digital.md](../fast-digital/fast-digital.md#differential-pair-skew-and-twist)
- A net that carries a rail's current is a power net, whatever it's called: [power/power.md](../power/power.md#current-in-copper-vias-and-connectors)
- High voltage beside a hand-soldered pin needs far more room than the board maker's least distance: [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#through-hole-and-hand-soldered-parts)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [cleanup-and-checks.md](cleanup-and-checks.md) | Tidy passes and checks on routed copper | 39 | 26 KB (~7k tokens) | 2026-12-31 |
| [planned-copper.md](planned-copper.md) | Planned copper | 62 | 34 KB (~9k tokens) | 2026-12-30 |
| [router-and-closure.md](router-and-closure.md) | The maze router and closure campaigns | 52 | 39 KB (~10k tokens) | 2026-12-31 |
| [stackup-pours-and-fanout.md](stackup-pours-and-fanout.md) | Stack-up, pours, fan-out and tracks | 69 | 47 KB (~12k tokens) | 2026-12-30 |
| [trials-and-diagnosis.md](trials-and-diagnosis.md) | Trials, reworks and diagnosis | 20 | 11 KB (~3k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [Tidy passes and checks on routed copper](cleanup-and-checks.md)

**[Tidy passes after routing](cleanup-and-checks.md#tidy-passes-after-routing)** (27 rules, newest 2026-12-31)

- A radius-0 cell query on a line laid at pad coordinates finds no cell at all
- Join a track that ends inside its own via, off the via's centre, to the centre
- A pass that deletes copper counts each net's pieces before and after, and puts back what parted a net
- Ask KiCad which pads nothing reaches, and join them
- A near-miss join is bounded by its own length, not by its target's box, and is tested for clearance
- A rail routed wider than its fan-out stub leaves a sliver the tidy re-makes
- Settings and deletions are fixed on the routed board, not by routing again
- Solve each supply's copper as a net of resistors: one slow track can cut a pour nearly in two, and every rule check passes
- Run DRC on the project file that you hand over, with `--schematic-parity`, and once with no finding ignored
- A planned track must begin and end on a pad, or the clean-up takes it for a loose end
- Lay pad joins at the widest width that clears, not at the line's width
- A clean-up that removes "dangling" stubs must check that nothing comes apart
- Measure the copper across a joint with everything in it, not from the tracks alone
- Finish every routed board with KiCad's own connectivity, not the router's grid
- Merging duplicates by a key of their position removes BOTH of two items at one point
- A router can leave two vias of one net with their holes overlapping
- A cleanup pass must not reshape frozen copper
- After a late change keep every old track that still fits, above all inside a window that was solved for fields
- Check every copy of a repeated block after routing, not one of each kind
- A power lane is closed by a row of vias, each of which was allowed,
- Read DRC's "unconnected" between two zones of one net as a pad joined to nothing, and find the pad
- A clean-up pass must judge copper by its full width, as the router did
- A via KiCad calls dangling may be the one joint between two items on its layer
- Remove duplicate tracks in every round of a tidy, not once before it
- An island with a pad and no via passes the net check and fails DRC as zone against zone
- Try a step that comes after the router on an unrouted copy first
- After a small change to a finished board, compare the two order packages from the Gerbers, net by net

**[Net length and detour checks](cleanup-and-checks.md#net-length-and-detour-checks)** (4 rules, newest 2026-12-31)

- Never fence a block on both routing layers
- After every routed build, list each clock net's length and vias against the last revision
- And every RF net's length against the shortest path through its pads
- On a latency board, the fast path is placed and routed first, and measured pin to pin

**[Exact-geometry clearance tests](cleanup-and-checks.md#exact-geometry-clearance-tests)** (8 rules, newest 2026-12-30)

- The exact-geometry checks a generator places vias with must use each neighbour's class clearance
- Give a router of your own 4 um more than the rule
- When the track clearance goes under the hole clearance's reach, the via's keep-out is set by its drill
- Check a widened or moved track against holes, not only copper
- Judge "a pad ahead" by the pads' outlines, not their centres
- Widen at a tight clearance by exact geometry; the router's grid is half a cell pessimistic
- When a step refuses something, print which of its tests refused it before writing a fallback
- A clearance probe that measures to a pad's edges misses a point inside the pad

### [Planned copper](planned-copper.md)

**[Planned copper and the router](planned-copper.md#planned-copper-and-the-router)** (16 rules, newest 2026-12-30)

- A load switch's ON pin sits between VIN and VBIAS
- Plan the copper: On GPiBridge the maze router was left only the ground vias: every other connection, down to each decoupling capacitor's 1 mm stub,
- Freeze a trial route only in the state it will be laid in, rails included
- A pad walled in by planned copper: give it its via after the lanes, by the exact test
- A planned row can shut a rail's regulator in
- When the same nets fail whatever the router does, the wall was laid before the router ran
- Lay an RF chain's lines straight, pad to pad, before any search
- Tie a small chip's two same-net pins before any via is placed
- A late block can break the board somewhere else
- A step that removes "unused" copper needs a bound and a test of its own
- A finished router run on a nearly final netlist is the picture to route by hand from
- A walk through a trap must take the part in line
- A vendored router has inputs that are not in its signature
- Lay a frozen net while every other pin still holds its escape lane
- A net laid first can wall in its own sibling
- Check the list of "critical" nets against the schematic, net by net

**[Planned differential pairs](planned-copper.md#planned-differential-pairs)** (14 rules, newest 2026-12-30)

- Give a differential pair's second leg a corridor wide enough for its own via beside the first leg's,
- When a coupled pair can't be laid, rip the nearest coupled pair, lay the failed one, then relay the ripped one
- The two legs of a pair are laid together, and a gate measures them
- Lay the legs pair by pair, not all the first legs and then the second
- A bus that changes pitch on a diagonal: step each track after its neighbour
- A pair that turns a corner: the inside leg is shorter by about the sum of the two ends' pitches
- Lay every differential pair as planned copper, and plan the pairs as a set
- A pair's two legs come out equal when every corner has the same angle
- In a grid search with a minimum run between corners, make the turn and the run one move
- Grade a soft keep-out by depth, not at a flat cost
- Two planned pairs stacked on two inner layers make a wall no via crosses
- Lay the long pairs by plan before the BGA's fan-out tool runs, and keep their balls out of it
- A fly-by pair past chips whose P and N pins lie side by side needs a second layer
- Run the design-rule check on the planned copper alone, before the router

**[Supply trunks and supply-pin vias](planned-copper.md#supply-trunks-and-supply-pin-vias)** (12 rules, newest 2026-12-30)

- A grounded pin too narrow for a via gets a stub and a via of its own in the plan: the fill is no connection once other nets' pours surround the chip
- Measure what the rails cost the router
- A keep-out on one layer moves the copper to the next
- A via at every supply pad of a passive, planned
- Order the planned copper so that nothing laid "anywhere it fits" comes before the things that fit in one place only
- A chip in a tight column whose rail fails at the far end: look for supply pins with no via
- Give a long rail its trunk on the supply layer before the negotiated routing, and hold it
- A trunk's fan-out vias take the places other nets leave crowded pins by
- Lay a BGA's small analogue supplies by plan; the maze router cannot start from a via that already stands in a ball
- The ground vias on a grid come after the routes, and so do the ground vias beside a fast pair's change of layer
- Leave the capacitors of a supply pin a window of n x 0.30 + 0.15 mm for n escape tracks
- Lay a wide supply track by hand, locked, before the router runs

**[Keep-apart halos for sensitive nets](planned-copper.md#keep-apart-halos-for-sensitive-nets)** (7 rules, newest 2026-12-10)

- Size a via ban near an inner-layer RF line by what the via does to its reference plane
- Fast vias that get antipads need a wider ban
- Give a sensitive receive input a keep-out that the router obeys
- A fix for one coupling path can close another's corridor
- A keep-apart rule the router obeys, the via planner must obey too
- ...and it must cover the sensitive net's pads, in the router and in the check
- Give the sensitive net its place before anything that must keep off it is planned, and class the aggressors by what they do

**[Joins that KiCad recognises](planned-copper.md#joins-that-kicad-recognises)** (13 rules, newest 2026-12-30)

- A planned via and its join must stand or fall together
- Search for a ground pad's path to ground, not only for a via spot beside it
- A planned feed must join its pour or its via with real overlap, not edge to edge
- A via on a slot bridge may join nothing
- A planned row must end exactly on its via's centre
- A planned row is joined only at an anchor KiCad recognises
- A tie to a generator's via needs its own via
- A net can pass DRC whole and be held together by two shapes' edges
- A pour copied from a reference design needs that design's land patterns as well
- Copied regulator copper on a two-layer board says nothing about the inner layers of yours
- A new supply line on a plane's layer cuts the plane
- Keep every via that is not ground 0.5 mm from a land that is soldered by hand
- Bind a keep-out round an opened ground to signals and rails, not to ground vias

### [The maze router and closure campaigns](router-and-closure.md)

**[Maze router and rip-up](router-and-closure.md#maze-router-and-rip-up)** (23 rules, newest 2026-12-31)

- Use KiCadRoutingTools for what the plan leaves, before writing or extending a router of our own
- Router: The Java autorouter (Freerouting) made things worse
- A board at the router's limit fails one net at a time, and a different one each run
- Join a net's short connections before routing any net whole
- Two nets that wall each other in either order need negotiation, not a deeper rip-up
- Where a rip-up router keeps leaving a few nets open, let all nets bid for the places, and near the end lift little
- Paste-only windows aren't copper
- A "free room" check for a part or via must read the outline and its slots, holes, courtyards and keep-outs as well as copper
- Two grid cells a track, not three
- A planned track thinner than the grid's half diagonal can own no cell
- A pass that may use one layer only must be confined to its net's neighbourhood, and must take back what a failed try laid
- A grid router's test for "two nets share a cell" has to see every cell a track's centre runs through
- An exact search needs a greedy second try on a many-layer board
- A grid router's rule for a path's cells must cover the cell a via lands on, for the track's own width
- A rip-up pass looks at every pocket a net is shut in
- A rip-up pass can only take up what it knows how to lay again; check that this is every net
- "Walled in" after flooding the whole board means the goal is the enclosed end
- Finish a walled-in net with a one-net router on the routed board, and ask which layer refuses a via
- A one-net router's goal via is taken as standing: test it before laying it
- In a hand repair, route first the nets walled in at their pins, and the net with the big pocket last
- A router puts vias into pads unless told not to, and may then close a pad in
- When a router says only "no route", look at the pin and not at the log
- After a small change let the router keep every line that is still allowed, and lift only what the change touches

**[Closure campaigns](router-and-closure.md#closure-campaigns)** (29 rules, newest 2026-12-24)

- A chain of closure reworks can drift off the plan it started on, so check the plan of the closing board's copper before the finish
- A generated board's router is chaotic: build placement variants in parallel
- A new footprint changes the router's luck
- Every planned escape takes a via spot a neighbour was using
- Planned rows saturate: Folding the router's walled nets as planned rows took a campaign from 8 nets in pieces to 15-17
- A rework that rips a planned net must lay that net's planned route again
- A walled pad's pocket names what to rip
- When closure stalls, route the stuck nets on the plan alone before another campaign
- To free a pad walled by planned rows, cut the rows locally, plan the pad's sibling nets with it, and lay the rows that were planned after the rails before them
- Re-planning a net, keep the other nets' escapes where they are
- Sort a planned board's FAILs into "routing will fix it" and "only placement can" before any campaign
- A pad-escape gate must use the router's own bans
- Emulate the router's lay test on a plan's geometry before launching it
- Relaying a ripped net's planned rows can evict a fast pair
- When closure steps chase each other in one pocket, stop single-net reworks and trial the pocket's nets jointly
- Stale planned rows: measure what relaying them would displace, not how stale they are
- A planned net can be sealed at its row's end by a rail joined before it
- No planned row may depend on where an unplanned fan-out via lands
- Replan on a filled board
- Once rails start being planned one at a time, freeze all of them
- Dead copper can be load-bearing
- Run the layout tool's own DRC on planned copper before routing
- Before planning copper to close an open net, check which other nets' routed corridors it takes
- Pre-test the release run on a partly routed board of the new stack-up
- DRC the planned copper before anything is routed
- Check that pours aren't eating the routing layers
- Apply a routing fix only where the failure is
- Two more layers can beat a placement rework
- On a crowded board, let the open router lay the filtered supply branches last, then lift and relay only the nets still open, and let KiCad decide which run to keep

### [Stack-up, pours, fan-out and tracks](stackup-pours-and-fanout.md)

**[Stack-up, ground and layout basics](stackup-pours-and-fanout.md#stack-up-ground-and-layout-basics)** (12 rules, newest 2026-12-30)

- Ground: Keep an unbroken ground reference under every fast signal, and ground, never a supply plane, under every RF and accurate analog si
- Stack-up and layer assignment
- Layout order (Rosenberg): 1. pour the ground plane (and any power plane); 2
- Each ground pad gets its own via,
- No floating copper (Rosenberg): an island connected to nothing is a resonator at RF and an antenna everywhere
- Copper balance (Rosenberg): about the same copper on every layer, over the whole board
- Vias as large as the room allows
- Clean traces: No zig-zags, loops or detours around a part's own pins
- No vias in holes
- JLCPCB's 8-layer stack-ups can be read: search before calling something unavailable
- JLCPCB's stack-ups for any layer count and thickness can be read from the public query behind its impedance page
- One line width can serve two board makers, so that the maker is chosen after the layout

**[Pours and plane nets](stackup-pours-and-fanout.md#pours-and-plane-nets)** (21 rules, newest 2026-12-30)

- A pour's membership test must use its outline, not its bounding box
- Never route ground, or a rail with a plane or pour, "whole" as a net
- Count what an inner layer's supply pours leave for the signals
- Lands that share a pad number are joined only by copper: plan the web inside a fine-pitch part
- Tie a chip's ground pins in to its exposed pad, under the body
- A part with several pads of one number needs copper between them, and the router's own count may not see it
- A router that cannot see the plane splits will run a fast lane under a supply pour
- Back runs box the ground plane
- Rails as pours on an inner layer, one polygon per rail
- Choose the Pmod pins so the lines nest; do not route around a fixed pin order
- A chip under a motor routes on the back between the slots
- Holes cut inner-layer pours
- Leave the back's pour a way to a plug's ground pad
- A pour that is a net's only path is kept clear by rule, and its islands are listed
- Redraw the planes when the outline changes
- A post-route pour pass should cut out a stray piece, not drop the whole pour
- A post-route supply pour reaches the layer next to it, over the accurate analog lines there
- A field of vias makes one hole of the ground planes under it
- After routing, join every piece of the ground pour that no via or plated pad reaches,
- After routing, count the pieces of each supply pour, and keep the router off the supply layers
- No copper on any layer between a card edge and the tips of its contacts, and no contact that gets its net from there

**[Fine-pitch fan-out](stackup-pours-and-fanout.md#fine-pitch-fan-out)** (16 rules, newest 2026-12-30)

- Every chip's fan-out before any chip's local nets, and a planned line runs straight out of a fine pin for the fan band's depth before it turns
- Plan every fine-pitch chip's fan-out; never leave it to the router
- Plan a fine-pitch connector's escapes as one piece, pin by pin, before any of its nets' routes
- Route each net alone against the planned copper before blaming the router
- 5 mil (0.127 mm) clearance where the fab allows it
- Reserve the escape lanes before any searched line, and make a fine-pitch chip's lanes as long as its fan-out band
- A control pin next to an RF output pin: leave its pad's end at 45 degrees
- A 0.5 mm pitch QFN on a 0.2 mm board
- Plan a fine-pitch chip's lines to their far ends, not only to their fan-out vias
- A via beside every capacitor under a chip fences the chip in
- A pad and a via of the same net are invisible to DRC, and solder still drains into the via
- A fan-out pattern's own checks must be exact, and its spots must be reserved before anything else is placed
- Do not give a latency net's pin a fan-out via
- A fine-pitch chip is one by its pitch, not by its pin count
- A via in a pad of a 0.4 mm pitch row puts its hole 0.175 mm from the next pad
- An eMMC BGA-153 at 0.5 mm pitch needs via-in-pad at JLCPCB

**[Vias in pads and exposed paddles](stackup-pours-and-fanout.md#vias-in-pads-and-exposed-paddles)** (4 rules, newest 2026-12-30)

- A wire end dropped at a pad's edge is a via in the pad
- A via in a paddle is a through via too
- Count the vias in every exposed paddle on the placed board
- Check the small paddles against the maker's layout drawing too

**[Threading tracks between pads](stackup-pours-and-fanout.md#threading-tracks-between-pads)** (7 rules, newest 2026-10-25)

- A SOIC across a cell: the pin rows face the jacks and the board's edge, the gap between the rows is the only corridor (3 mm: three 0.35 mm wires), and the ends of the...
- A via with copper on one layer only is "dangling"
- A 2 x 6 Pmod plug's lower row is reachable only through the upper row's 0.74 mm gaps
- Inner-layer lines between through-hole pads need no vias
- Hop a low-impedance or slow net, never a high-impedance node
- Every back-layer polyline end is a via
- Read the jack legs' real pad radius before threading a trace between them

**[Pin order, swaps and crossings](stackup-pours-and-fanout.md#pin-order-swaps-and-crossings)** (9 rules, newest 2026-12-25)

- Check that a pair's pins face each other before laying it
- Slow lines out of a BGA to a connector: one inner-layer lane for each gap between the columns of vias, and the balls taken in the connector's order
- Let the ball follow the line: route from the far end to any free ball of the right bank
- Let the board choose the swappable pins: river routing with late assignment
- For an FPGA, start a river at each end and give out the balls where the two meet
- Order reversals need a layer change
- Two side-entry headers on one side of a board always meet in reverse pin order
- Choose a connector's free pins by routing trials, then draw the symbol to match
- Two or three nets the router leaves open round one chip are an order of pins, not a lack of room

### [Trials, reworks and diagnosis](trials-and-diagnosis.md)

**[Trials, reworks and diagnosis](trials-and-diagnosis.md#trials-reworks-and-diagnosis)** (20 rules, newest 2026-12-30)

- Record the router's obstacle grid whenever a search fails
- Test each wall fix alone, against the planned copper, with only the walled nets routed
- Measure before re-planning copper for a rule
- More layers isn't a free fix on an RF board
- When a custom router plateaus, get a second opinion before changing the stack
- Before growing a board, measure its cut-line capacity
- In a rework that keeps all other copper, the seed changes nothing
- Don't model an added block as a keep-out box for trials on the old board
- Before enforcing a layout constraint, compute what it protects
- Growing a board to free a corridor costs more than the area
- Find a systematic open-net list's cause by removing one copper class at a time
- State what a proxy limit protects
- Count a corridor's capacity in real tracks, not lattice paths
- Judge a local layout change by whole-board counts against its base, not by the rows it targets
- A router's search can leave hidden state behind: trial vias laid and ripped may keep their clearance bans
- A net "in pieces" is the end of a chain: follow it one link at a time, with a tool for each link
- Try the obvious layer rule before believing it
- Run DRC on the routed board while nets are still in pieces
- Make a long route resumable before the second one
- When a route is resumed onto a changed placement, anything kept from the file must be checked against the new planned copper, the buses too
<!-- index:end -->
