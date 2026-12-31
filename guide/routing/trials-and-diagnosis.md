# Trials, reworks and diagnosis

What to try, measure and look at when a board does not close, and how a change to a routed board is judged.

## Trials, reworks and diagnosis

- **Record the router's obstacle grid whenever a search fails** ("postage stamps": `gen/stamps.py`,
  `tools/route_stamps.py`). (DroneChirp, 2026-11-26)
  - A rendered stamp shows what walled the net in: which pad, via or track, and on which layer.
  - Tabulated across seeds:
    - a net that always fails against the same wall has a placement or rule cause;
    - one that fails against different walls is suffering from routing order.
- **Test each wall fix alone, against the planned copper, with only the walled nets routed.** Keep each fix that clears
  its own wall, and revert any that walls a neighbour. A 0.2 mm pin leg made one net whole and split two others. (DroneChirp, 2026-11-26)
- **Measure before re-planning copper for a rule.** Moving ten test pads onto their lines meant 4-6 hours of reworking
  tuned flip-flop and sampler copper. Model each as-planned branch first, and re-plan only those that fail (`guide/rf/`). (DroneChirp, 2026-11-26)
- **More layers isn't a free fix on an RF board.** An 8-layer trial routed 27 % better on the same placement, but
  JLCPCB's default 8-layer stack puts 0.116 mm of 2116 under the top copper, against the 6-layer stack's 0.21 mm of
  7628. Every RF width, launch and EM model would have to be redone on that default; the JLC08161H-7628 template keeps
  the 0.2104 mm (found later the same day: `guide/routing/stackup-pours-and-fanout.md`, "JLCPCB's 8-layer stack-ups can be read"). JLCPCB's public pages
  have no 8-layer tables, and one community copy was inconsistent (six coppers, 1.16 mm); the one named there sums
  right. Check the fab's real stack before planning a layer change, and try
  the router first: a negotiated rip-up with history costs before more copper layers. Where the top dielectric
  stays the same, see "Two more layers can beat a placement rework". (DroneChirp, 2026-11-26)
- **When a custom router plateaus, get a second opinion before changing the stack.** On the ECP5, Freerouting got only
  the leftover nets on top of our locked copper, with every keep-out and via ban in its DSN. It completed 3 of 47 (1
  legal), so the board was full, not the router. (DroneChirp, 2026-11-26)
  - Give it two extra free layers as a bound: the nets that then route are layer-limited, and the ones that still
    don't are placement limits.
  - DSN traps:
    - planes can hang the load;
    - with planes removed, it routes on the plane layers unless they get whole-board wire keep-outs;
    - KiCad's DSN export carries only a few net classes, so rebuild them;
    - turn off its analytics.
- **Before growing a board, measure its cut-line capacity.** On the ECP5 board, every full-width cut line had 55 mm or
  more free on its routing layers, so growing it by 8-16 mm would have recovered only 6-14 of 54 failing nets. The
  failures were local (DroneChirp, 2026-11-26):
  - nets walled in at their own pins;
  - a few contested pockets;
  - long nets that ran out of search budget.
  Fix those where they are (pin escapes, pocket re-placement, routing the long nets first with more budget) before
  adding area or layers.
- **In a rework that keeps all other copper, the seed changes nothing.** Two seeds gave identical boards on both
  lines. To get a different result, vary the route order or a setting. (DroneChirp-TXR RC3, 2026-12-12)
- **Don't model an added block as a keep-out box for trials on the old board** (same board, 2026-12-13). The box
  also covered the corridor beside the block. Two nets found no path in the box trials, yet routed fine on the block's
  real copper. Trial on the build that has the block. (DroneChirp-TXR RC3)
- **Before enforcing a layout constraint, compute what it protects** (same board, 2026-12-13). A thermistor pair was
  held to "route together", and no two-track lane existed. The circuit decides it (DroneChirp-TXR RC3):
  - a 10 k NTC, ratiometric, into a delta-sigma ADC, with 10 nF at the pins;
  - heaters that are linear loops, set through a 10 Hz filter.
  That makes split-loop pickup nanovolts, against 40 µV per 10 mK. The real rules were fast-net clearance for each
  leg and no PWM nearby.
- **Growing a board to free a corridor costs more than the area** (same board, 2026-12-12). A 4 mm bulge (DroneChirp-TXR RC3):
  - widened the router grid, which changed cell indices and so the router's iteration order, like a new seed;
  - shifted the edge stitching vias, placed by arc length along the outline, by 0.2-0.4 mm;
  - meant redoing the cover, the vibration check and the heater gains;
  - refused 85 planned rows, against 30 for replanning.
  Measure the corridor's capacity (max flow of tracks across it) first. Moving one feed out of the corridor freed as
  much.
- **Find a systematic open-net list's cause by removing one copper class at a time** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - Two seeds left the same 20 nets open. Each gap was tested on the router's first-pass board with one class removed:
    box rails, rails of record, planned signals, router signals, router ground.
  - The test showed the GNSS halo and free leads decided nothing, the frozen rails closed 8 gaps, and 9 nets had never
    been planned.
- **State what a proxy limit protects** (same board). (DroneChirp-TXR RC3, 2026-12-15)
  - "In2 hop ≤ 5 mm" stood for "the pour stays whole and its feed vias keep their rings".
  - The shortest legal hop was 10.6 mm, the measured checks passed, and the hop was accepted.
- **Count a corridor's capacity in real tracks, not lattice paths** (same board, 2026-12-15/16). (DroneChirp-TXR RC3)
  - A max-flow on a 0.3 mm lattice gave 13-24 crossings through a congested band. Real routes cost 2-4 lattice paths
    each, because a via blocks every layer around it and a route cuts the lattice's corners.
  - Count by laying real rows one at a time: track width and pitch, real vias with their keep-out on all four layers,
    several lay orders. It gave 6, and the binding cut was the corridor's mouth, not its narrowest stretch.
  - Lay a full band as one designed bus, with slots assigned by pin order at each end, and design its fan-out zones
    as a whole. Linking nets one at a time failed on order every time.
- **Judge a local layout change by whole-board counts against its base, not by the rows it targets.** On DroneChirp
  RC3 a via fix at one clock chip read "0 refused, lane laid". The whole run log showed 28 other rows refused, and a
  neighbouring PLL lane re-planned 10 mm shorter around the new vias. Every report quotes the total refusals, the
  lane-by-lane diff and the nets-in-pieces count, each against the base.
- **A router's search can leave hidden state behind: trial vias laid and ripped may keep their clearance bans.**
  Later stages (fan-out, planned rows) then depend on the search's history, not just its result. A change that
  finds the same route faster can move unrelated copper. When a stage "moves for no reason", dump the grid's
  banned cells before and after each stage and compare. (DroneChirp RC3)

A 2.5-hour route left 17 nets in pieces. Starting another would have been the wrong move: every one of its eleven
causes was found in minutes by asking the board (how: "A net 'in pieces' is the end of a chain: follow it one link
at a time, with a tool for each link"), and five of them were faults that had nothing to do with those 17 nets. (CostasLink-FMC, 2026-11-27)

- **A net "in pieces" is the end of a chain: follow it one link at a time, with a tool for each link.** (CostasLink-FMC, 2026-11-27)
  - *What stands round the pin* (`tools/pin_walls.py`: every other net's copper within a millimetre, by bearing).
    Every walled-in pin turned out to have no via of its own.
  - *Why it has no via*: make the fan-out print, for each pin it gives up on, what stood at each place it tried.
    "3V8_SW:track on In2" at eight pins, "RXDET_IN:track" in front of chips 40 mm from that net, another chip's pad at
    forty: three different faults, each named in one line.
  - *Which nets can never be routed*: the planned copper, the frozen nets, then every other net routed alone and
    taken out, with the nets that bound each failure's pocket. Ten minutes; run it until it is clean before spending
    hours on the route.
- **Try the obvious layer rule before believing it.** "Keep the long lines on one inner layer so the other is free
  to cross them" made the pairs four times worse here, because one layer could not take them side by side. Twenty
  minutes of diagnostic showed it; the full route would have taken three hours to. (CostasLink-FMC, 2026-11-27)
- **Run DRC on the routed board while nets are still in pieces.** With one net left, DRC found a short, four
  clearance errors, a pair of overlapping drills and three unjoined ground islands, none to do with that net. (CostasLink-FMC, 2026-11-27)
- **Make a long route resumable before the second one.** With the saved board read back (planned copper laid
  again, every other net's routes taken from the file), trying a change to the rip-up pass on the one net left took
  six minutes instead of two hours. (CostasLink-FMC, 2026-11-27)
  - It is for the same placement. I also resumed onto a placement with 57 parts moved: the fan-out's vias moved
    with them, 126 nets had to be routed again on a full board, and the result had 22 shorts. A changed placement
    gets a full route; for a resume onto one made all the same, see "When a route is resumed onto a changed
    placement, anything kept from the file must be checked against the new planned copper, the buses too".
  - Take from the file every net the first run could have moved. I kept the buses as the planned stage lays them;
    the first run's rip-up had moved one, and the resumed board had 85 shorts. DRC on the resumed board, unchanged,
    is the test that the resume is faithful: run it before trusting anything built on it.
- **When a route is resumed onto a changed placement, anything kept from the file must be checked against the new
  planned copper, the buses too.** A bus put back where a moved part's pad had been ran across eight new ground
  vias. And each resume re-added trimmed copies of planned stubs until the copies were recognised as copies.
  ("Make a long route resumable before the second one" gives a changed placement a full route; this is for a
  resume made anyway.) (CostasLink-FMC, 2026-11-27)
  The same after a change of a footprint or of planned copper: route the nets round it again before looking for other causes. (a private radio project, 2026-12-30)
  Let the routes' file carry a hash of all copper that was laid before them, and the board script stop when it differs. A shared module changed while
  a router ran, four ground vias moved by a millimetre, and one stood on a finished track. (a private radio project, 2026-12-30)
