# KiCad 10

Version-bound facts about KiCad (10.0.x unless a rule says otherwise): files, pcbnew's Python, kicad-cli, DRC and ERC, zones, libraries.

## Running KiCad and its Python

- **KiCad's Python has no numpy.** Code that runs inside it (a generator's placement, a fix-up) must be plain Python.
  Filter obstacles to a window first and a grid search stays fast.
- **Running KiCad.** On the owner's workstation the AppImage is `~/.local/bin/kicad-10.0.6-x86_64.AppImage`
  (`kicad-cli` is a subcommand). An extracted copy is at `~/.local/kicad10/AppDir`. Run
  its Python as `AppDir/AppRun python3.11 script.py`: calling `usr/bin/python3.11`
  directly with `LD_LIBRARY_PATH` set segfaults on `import pcbnew` (10.0.6).
- **Two KiCad AppImages started together in one `TMPDIR` mount over each other, and one waits forever.** The mount's name is the same every time
  (`.mount_kicadremp...`), so a script that reads the program's output never sees its end. Use the unpacked copy's `usr/bin/kicad-cli` in scripts, or give each
  run its own `TMPDIR`. (KiCad 10.0.7, a private radar receiver board, 2026-12-23)
  - **One call alone is slow too, when a script reads its output:** the mount's helper keeps the pipe open for about 6 s after KiCad has ended
    (6.9 s a call against 0.1 s). A build makes dozens of calls. Mount it once for the whole build
    (`APPIMAGE_TARGET_DIR=<own folder> kicad....AppImage --appimage-mount &`), call `<own folder>/AppRun kicad-cli ...`, and stop that one
    process at the end. A build that had hung for a minute then ran straight through. (ECP5-2ADC-2DAC rev B, 2026-12-25)
- **The GUI under Wayland** (no middle-drag, layers not repainting until a zoom): it is
  the native Wayland canvas, not the file. Open boards with a `kicad-gui.sh` that sets
  `GDK_BACKEND=x11`.
- **Let an explicit tool path win, and check the version of one found on PATH.**  Two
  reviewers' machines had KiCad 9's `kicad-cli` in /usr/bin; it beat KICAD_APPIMAGE and
  /usr/share/kicad's KiCad 9 libraries beat the AppImage's. (PID motor board)
- **The AppImage does not ship every 3D model its footprints name** (MSK12C02, RK09K, the
  1812 fuse).  Generate a stand-in body and let `gen_pcb.py` swap it in when the named file
  is not on disk, or the model check fails and the render shows bare pads. (PID motor board) `pcb render` says nothing about it:
  KiCad 10's own footprints named four bodies it does not have (TQFN-24, VQFN-16, HVSSOP-8, a 3.2 x 2.5 oscillator), so both
  mixers and all four amplifiers were bare pads in a README's picture for a day. (DroneSAR-C, 2026-12-24)

## pcbnew from a script

- **pcbnew's Flip() onto the back mirrors y, whatever its enum says** (CostasLink, 2026-10-09: measured
  with FLIP_DIRECTION_LEFT_RIGHT in KiCad 10.0.6, the socket's even row went from +2.54 to -2.54 and
  its odd row stayed).  Never model a flip; put the HOST's measured connector pins into the generator
  (the PYNQ-Z2's header, from GPSDO-PYNQ-Z2/pcb/geom.py) and have the board generator read pcbnew's
  own pad positions back and refuse to lay copper until pins 1, 2, 3, 39 and 40 sit on them.  The same
  check holds the RF pads on their chain lines, which is how each chip's rotation was settled.
  Qualified on CostasLink-FMC rev B (2026-12-01): `Flip(LEFT_RIGHT)` followed by
  `SetOrientationDegrees(rot)` mirrors x and then turns, which is a mirror in y only at 90 and 270
  degrees ("A placer's model of the back must be KiCad's", `guide/placement/placement.md`).
- **The page.** The board sits in the middle of its page with a margin (25 mm) and the
  title block clear below it; a board at the page's 0,0 overlaps the border and the
  title block (ECP5 P26). Keep the design's own frame (origin at the board's corner)
  for every computation and shift only the written file, so gerbers, drill and CPL
  come out in one frame.
- **In KiCad 10's Python, take an item off a board with `board.Delete(item)`, not `board.Remove(item)`**
  (CostasLink-FMC, 2026-11-26). After `Remove`, once Python garbage-collects the item's wrapper (when the list it
  came from goes out of scope), the board is corrupt: the next `GetFootprints()` segfaults, with no Python
  traceback. `Delete` takes the item off and frees it. A footprint's child is the
  exception: `board.Delete` segfaults on it, so use the footprint's own `Delete` ("KiCad 10's Python: delete a
  footprint's child with the footprint's own `Delete`"). Run scripts with `-X faulthandler -u` to see where such a
  crash happens; buffered prints are lost with the process.
- **pcbnew from a script** (GPiBridge, 2026-10-06):
  - `board.Save()` also rewrites the `.kicad_pro` with default net classes and rules.
    Write the project file again after saving.
  - A `LoadBoard()` in a process that has already saved a board built in memory reuses
    KiCad's in-memory default project: its zone fill ignores the project's net classes and
    custom rules, and its save writes the defaults over the `.kicad_pro` (CostasLink build
    18: Default clearance 0.2 mm, 479 DRC errors).  Fill by the project's rules in a fresh
    process (`AppRun python3.11 board.py --refill`), then write the project file again.
  - **Fill in memory with the project's clearances, and check that a second fill changes nothing** (BenchPower, 2026-12-23).
    A board built from `CreateEmptyBoard()` has the default class at 0.2 mm: give it the project's with
    `GetDesignSettings().m_NetSettings.GetDefaultNetclass().SetClearance()`. Then load the saved file, fill it, and compare
    each pour's area and pieces. 79 of 137 differed here, and a tool that refilled saw a lane whole that was in two pieces in
    the file, which is what the gerbers are made from.
  - **A custom clearance rule holds for pours too.** `A.intersectsCourtyard('U*') && B.intersectsCourtyard('U*')`, meant for
    fine-pitch leads, let every pour come within 0.1 mm of the vias near a chip. Add `&& A.Type != 'Zone' && B.Type !=
    'Zone'`. (BenchPower, 2026-12-23)
  - `pcbnew.WriteDRCReport()` segfaults in a bare Python (it needs KiCad's program object).
    Run `kicad-cli pcb drc` on the saved file instead.
  - **KiCad's DRC and its connectivity API disagree about a track end that lands on the
    middle of another track of its net:** `TestTrackEndpointDangling()` calls it joined, and
    the DRC calls it `track_dangling` (CostasLink build 18: a fan-out stub whose via never
    fit, ending on the router's own line).  After the last fill, take the DRC's list from
    kicad-cli and remove each such track whose removal leaves the unconnected count where it
    was (`gen/board.drop_dangling_by_drc`).  One such pass a process: after a zone fill,
    KiCad's SWIG hands back `GetConnectivity()` as a bare object without its methods.
  - **A clean-up pass that adds copper must be idempotent.**  CostasLink's `snap_to_vias`
    added its joining segment again every time the tidy ran: build 17 carried 90 duplicate
    segments, and a second tidy after the refill made 786.  Key what a pass adds by (net,
    layer, both ends) and skip what is there; drop exact duplicates at the end
    (`gen/tidy.dedupe`).  Count the tracks before and after a pass: a count that doubles is
    the symptom.
  - A board built in memory has no connectivity until `board.BuildConnectivity()`.
    Without it, `ZONE_FILLER` judges islands unconnected and silently drops pours (the
    ground under a USB-C vanished).
  - **A script that makes a board fills its pours without the rules in `.kicad_dru`; whoever opens the board fills them with the rules.** Make
    the last fill from the saved file, in a process of its own: loaded again in the same process, the same file was filled otherwise (9 of 82 fills).
    `board.Save()` also writes the `.kicad_pro` again with all of KiCad's defaults: put your own back. A check that fills a copy and compares areas finds all this.
    (ECP5-white-rabbit, 2026-12-24)
  - **The board's one "hole clearance" serves vias and bare holes alike, and the bare ones want more:** JLCPCB asks 0.2 mm from a hole without plating to
    copper. With vias at 0.17 the pours came to 0.170 mm of ten such holes, DRC clean. Cure: a rule with
    `(constraint hole_clearance (min 0.2mm))` and `(condition "A.Pad_Type == 'NPTH, mechanical'")`. (ECP5-white-rabbit, 2026-12-24)
    A looser rule for a socket's pads: add `(layer outer)`, or planes obey it. (ECP5-2ADC-2DAC, 2026-12-26)
  - `FOOTPRINT.SetField()` with a new name (LCSC, MPN) creates a **visible field on
    F.SilkS**. Hide it and move it to F.Fab, or 400 silkscreen DRC errors appear.
  - `SetBold(False)` resets a text's stroke to size/8. Call it before
    `SetTextThickness()`.
  - KiCad's stroke font is wide: capitals advance about 0.9 x the size. Measure a
    text's real extent with `GetEffectiveTextShape().BBox()`; `GetBoundingBox()` adds
    margins.
  - **Deterministic boards.** Every item gets a random UUID, so each rebuild of an
    unchanged board diffs by about 20 000 lines. Call `pcbnew.KIID.SeedGenerator(n)`
    before creating anything, and run the script with `PYTHONHASHSEED=0` so set
    iteration (creation order) repeats: the file then comes out byte for byte the same.
    Seed once and a change to one footprint (more graphics, say) shifts every later
    UUID and reorders the file; reseed before each footprint (from a hash of its
    reference) and before each later stage, so a change shows up only where it is.
- **Layer names in pcbnew.** KiCad 10's `board.GetLayerID()` knows only the long names
  (`F.Silkscreen`); `"F.SilkS"` gives an undefined layer, the item is saved there, and
  `kicad-cli` then refuses to load the board ("items on undefined layers"). Map layer
  names to the `pcbnew.F_SilkS` constants yourself.
- **`BOX2I.Merge()` returns a non-owning view of the box it was called on.**  `bb = bb.Merge(b) or bb`
  keeps the view and drops the owner, the box is freed under it, and KiCad aborts later with
  "malloc(): unaligned tcache chunk detected", sometimes (CostasLink, 2026-10-09: two 25-minute
  builds lost at their last stage).  Merge in place and keep the owner: `bb.Merge(b)` on its own line.
- **`SHAPE_POLY_SET.Outline(i)` is a view into the set.** On a temporary
  (`make_set(...).Outline(0)`) it reads freed memory: Edge.Cuts segments to -1000 mm.
  Keep the set in a name while its outline is read.
- **pcbnew hands back a fresh Python wrapper on every call, so `is` never matches.** `t is item`
  over `board.GetTracks()` is always false; compare `item.m_Uuid.AsString()`. CostasLink's first
  cleanup pass found every track touching itself and fixed nothing until it compared IDs.
- **KiCad 10's SWIG loses VECTOR2I after a Remove/Add and a connectivity rebuild** (CostasLink,
  Prompt 31): `track.GetStart()` comes back as an opaque SwigPyObject with no `.x` on the next item.
  One removal a process, then a fresh process (gen/board.py `drop_dangling_by_drc`), as the fills
  already do.  And the library's sexp round trip keeps one of two identical pad keys: to change a
  vendored pad's `remove_unused_layers`, replace its line, do not add one.
- **pcbnew 10.0.7 from Python** (op-amp board, 2026-10-24):
  - `pcbnew.STROKE_PARAMS` is not exposed to SWIG, so a dashed line cannot be set by stroke style: draw
    the dashes as individual segments (and clip each around pads and wire crossings yourself).
  - A fiducial can be a filled `PCB_SHAPE` circle on F.Cu (r 0.5) and one on F.Mask (r 1.0); DRC accepts it. Not beside
    drawn copper that has a net (`guide/placement/`, "Fiducials").
  - `kicad-cli pcb drc --severity-all` lists warnings in the same `[rule]:` form as errors; a build that
    counts lines starting with "[" stops on `silk_over_copper` warnings too, which is the right call on a
    board whose silkscreen is the point.
  - `kicad-cli pcb export pdf --mode-single` of F.Cu + F.SilkS + Edge.Cuts, rasterised with `pdftoppm`
    and cropped to the outline's ink, is the quickest "look at the board" image; crop regions of it by
    board millimetres (px = (mm + pad) x dpi / 25.4) when chasing one label.
- **Don't fork a Python process that holds a loaded pcbnew board.** KiCad's thread pool doesn't survive `fork()`. The
  forked copy hangs on a futex in the zone fill or the board save. That happened three times on the ECP5's router
  trials. To branch a routing state, dump the copper (JSON or a saved board) and rebuild it in a fresh process. (KiCad 10, DroneChirp, 2026-11-26)
- **pcbnew's `Save()` and kicad-cli write project files beside the board** (.kicad_pro, .kicad_prl). When the project
  may be open in KiCad, work on a scratch copy and copy back only the .kicad_pcb.
  `pcbnew.SaveBoard(path, board, True)` writes the board alone. (KiCad 10, DroneChirp-TXR, 2026-12-01)
- KiCad 10's Python: delete a footprint's child with the footprint's own `Delete` (`board.Delete` segfaults on it;
  `Remove` corrupts the board once the wrapper is collected). A fiducial's mask opening is wider than its pad:
  take the pad's mask expansion, or text lands in the opening. (CostasLink-FMC, 2026-11-27)
- **In KiCad's Python, never use the value a BOX2I method returns as a reference** (CostasLink-FMC rev B,
  2026-12-09). `t.GetBoundingBox().Inflate(d)` hands back a reference to a temporary, and it reads as garbage:
  corners such as (-994, 0.02) to (-1416, 3.4) mm. Call the method on a variable you hold (`box = t.GetBoundingBox();
  box.Inflate(d)`). The heavy-current widener used the chained form, so its neighbour list was always empty and every
  track it touched was widened blind. That made shorts between supply rails on the power layer, which were at first
  put down to the router. A tool that checks for room should be tested once on a case that must find no room.

## Moving a routed board

The pod was routed at (25, 25) on A4 landscape with an empty title block, and its sister ran off its sheet. Moving
the finished board (RC2.1) to its place changed no copper, but it touched every tool that held a coordinate. (KiCad 10, DroneChirp-TXR, 2026-12-01)

- **Move a routed board with pcbnew's `BOARD.Move()`, then move the drill/place origin and the grid origin by hand.**
  Fills, rule areas and footprints move with the board, and nothing is refilled. `Move()` leaves the two origins behind. (KiCad 10, DroneChirp-TXR, 2026-12-01)
  - pcbnew's Python has no PAGE_INFO, so set `(paper ...)` on the saved text. The title block has an API.
  - Fab files exported from the drill/place origin come out the same to the line (13 Gerbers, 2 drill files, the
    placement list; only the date and revision headers differ). In page coordinates every point moves by the vector.
- **Prove the move token by token, not with a line diff.** KiCad re-wraps a point list when its numbers change length,
  so the files differ in line count. `tools/translate_board.py --verify A B` checks that every page position moved by
  exactly the vector and nothing else changed. (KiCad 10, DroneChirp-TXR, 2026-12-01)
  - A rule area drawn inside a footprint is stored in page coordinates. Everything else in a footprint is relative.
- **Don't move a loaded board in memory and then refill it.** pcbnew builds its connectivity at load. After an
  in-memory `Move()`, a refill joined vias to other layers' fills than a fresh load of the moved file does (1864
  lines of the saved board differed). Save the moved copy, load it fresh, and work on that. (KiCad 10, DroneChirp-TXR, 2026-12-01)

## Zone fills and rule areas

- **The filler joins a via to a fill only if the via's centre lies outside every no-fill rule area.** (KiCad 10, DroneChirp, 2026-11-26)
  - Measured: with a hole 0.05 mm short of a ground via's centre, the fill joins it solidly.
  - With the hole 0.05 mm past the centre, the via's ring is dropped and the fill stays about 0.35 mm away, despite
    0.18 mm of pad overlap.
  - So a fast via's ground via must stand further out than the antipad radius (0.95 mm for a 0.9 mm hole). Where it
    can't, shrink the hole to the distance less 0.05 mm.
  - Check joins by sampling the filled copper.
- **Antipads can be added as no-fill rule areas at refill time,** one per via per layer and named for the net
  ("ANTIPAD:<net>"). No re-route is needed. (KiCad 10, DroneChirp, 2026-11-26)
- **With remove-unused-layer pads on, a signal via's knockout in an inner fill is its drill radius plus the
  clearance,** not its pad radius plus the clearance. Size via bans from that (`guide/routing/`). (KiCad 10, DroneChirp, 2026-11-26)
- **A no-fill rule area empties every zone under it, the protected net's own included** (CostasLink-FMC,
  2026-11-26).
  - The end launches' clearance area, meant to keep the ground pour off the pad and taper, also kept the taper's
    own zone empty: a filled area of exactly zero.
  - Both antenna jacks were open on two routed boards. The 3D solve and the cascade both used the intended taper
    geometry, so neither simulation noticed; only DRC's unconnected list did.
  - Draw copper inside a keep-out as a filled `PCB_SHAPE` polygon with the net set, not as a zone. Rule areas
    govern zones, not shapes.
  - Read DRC's unconnected list net by net on the RF nets before trusting any RF result.
  - **When a track also joins the pads, nothing reports the empty zone at all.** 24 heat-spreading pours on Hertz to
    Heart's tokens lay under their coil footprint's own no-fill area: DRC 0 items, and the plan and a commit both said the
    copper was there. Fail the build on any zone with next to no fill (`GetFilledPolysList(layer).Area()`), as
    `tools/board_check.py` there does. (KiCad 10.0.7, 2026-12-24)
- **Same-net vias whose pads touch keep their pads on every layer** (KiCad 10, DroneChirp-TXR RC3, 2026-12-10).
  - With "remove unconnected layers" set, KiCad flashes a via on an inner layer only if something connects it there.
  - Two same-net through vias whose pads overlap count as connected to each other on every layer. So both keep their
    pads on every plane, and each plane clears pad radius + clearance around them (0.5 mm for a 0.6 mm via) instead of
    the hole's clearance.
  - The finish's second-via step had placed pairs 0.55 mm apart: 84 such pairs on the rehearsal board. One +5V pair cut
    the In3 ground reference under an In2 50-ohm line (launch_check --in2 failed).
  - Keep a second via's pad at least the two radii plus 0.05 mm from the first. `PCB_VIA.FlashLayer(layer)` and
    `GetZoneLayerOverride` show what KiCad decided.
- **KiCad removes a pour's islands only on a fill made after the connectivity knows the zone's fill** (same day). A
  pass that adds zones and fills them once keeps pieces that hold none of the net's vias, pads or track ends; the
  next refill (DRC's, any tool that loads the board and refills) takes them. Bands cut across rail pours left such
  pieces: a pour pass saved 213 mm2 of 3P3VAUX along the board's edge, a refill left 2 mm2, and its EEPROM read
  820 mOhm. Filling twice with BuildConnectivity() between, and an anchor test of my own, still disagreed with a
  refill of the saved board. Test any change to a pour pass by refilling a copy of its output, and measure that. (CostasLink-FMC rev B, 2026-12-09)

## DRC, connectivity and net classes

- **KiCad renames copper that touches another net's, and then its DRC finds no short.** A track laid by hand crossed a 5 V via on an inner layer.
  `BuildConnectivity()` (a zone fill calls it too) gave the via the track's net, the fill after it drew the 5 V pours back from the via, and all that DRC
  said was "via dangling", a warning. So the saved file had no short either: it had lost a 5 V via, one of fifteen there, and would have lost a sole
  link as quietly. **No check of the finished file can see it.** In a script that lays copper, keep every track and via with the net it was laid for and
  compare just before saving. Which of the two nets wins varies from run to run, so a planted fault may come back as either.
  (BenchPower `gen/board.py` `renamed`, `planted_short`, 2026-12-23)
- **A ground-piece search must not walk through a zone object** (DroneChirp-TXR RC3, 2026-12-09). KiCad's
  `GetConnectedItems(pad)` returns the pad's whole cluster, with each fill island counted separately. But
  `GetConnectedItems(zone)` returns every item touching any of that zone's islands. A flood fill that expanded from the
  top-layer ground zone merged an LED's ground pad, sitting alone on its own fill island with no via, into the main
  ground. The island tool reported "0 pieces apart" on every board of two campaigns while KiCad's DRC kept one ground
  link open. Build pieces from pads, tracks and vias only, and take the main piece as the largest. Then check the tool
  against KiCad's own unconnected count on a board where they disagree. Run the pad-to-ground check on the planned
  board too: there, this pad was boxed in by planned copper on every side, and only a plan row could join it.
  Search that row's via spot with the router's own clearance test, not KiCad's pad shapes: the first spot cleared a
  rounded pad corner by KiCad's test, but the router treats pads as their bounding boxes and refused the via while
  laying its join, a dangling stub. Lay the via first.
- **A 'silk clipped by solder mask' warning names the nearest pad, not the cause.**  It
  pointed at the tab while the leg's corner touched it 1.6 mm away from the bar it seemed to
  blame.  Delete the symbol's pieces one at a time in a scratch build until the warning
  moves: five minutes, where reasoning about the geometry took an hour. (PID motor board, 2026-10-24/26)
- **A pour can fill in pieces that every connectivity check calls whole** (DroneChirp-TXR RC3 revision 10,
  2026-12-13). KiCad's GetConnectedItems, and every island and unconnected-items count built on it, treats a zone as
  one item. So two filled pieces of one zone join "through" the zone. (The same
  behaviour, met first in "A ground-piece search must not walk through a zone object".)
  - Revision 10's heater copper crossed the +2V5_CML In2 stem across its full width. The feed sat in one piece and
    all 69 loads in the other, and every check said whole.
  - The gate: list each zone's filled polygons (GetFilledPolysList, after a refill with the project's own
    .kicad_pro/.kicad_dru beside the board). Every piece holding a pad or via of the net must reach the rest of the
    net without passing through another piece of the same zone.
  - A refill without the project rules shows false pieces.
- **A zone fill's narrow necks.** KiCad's `connection_width` warning on a zone names the
  zone and its anchor, nothing else. Find the neck by reading the zone's
  `filled_polygon`s and shrinking each (shapely `buffer(-w/2)`) until one splits: the
  piece that splits is the crumb, and its bounding box says where (ECP5 build 30: two
  ground vias 0.7 mm apart in the gap between two In4 planes, their annuli joined by
  0.03 and 0.06 mm webs of fill -- harmless, but it took a script to say so). The fill's
  own `min_thickness` does not remove such webs: the deflate-inflate pass re-merges two
  lobes whose cores were separate.
- **DRC findings that a script's own checks miss:**
  - `connection_width`: a track that ends exactly on a pad's corner (end the track at
    least half its width inside the pad); and two same-net vias whose pads touch on a
    layer neither uses (remove unconnected inner pads, or bridge them on the outer
    layer).
  - `track_dangling` points at a track's *start*, even when its other end is the
    loose one.
  - A track that ends inside a via's pad but outside its drill does not connect it
    on a layer whose unused pads are removed: end tracks at the via's centre.
- **DRC rule trap.** A custom `silk_clearance` rule on text makes KiCad 10 report every
  designator against Fab text and courtyards as `silk_overlap`.
- **KiCad netclass patterns match the whole net name, as a wildcard, or as a regex only when written `^...$`.** The
  `/.../` form silently resolves to Default. On the pod every power class did, so its widths and clearances were
  never checked. (KiCad 10, DroneChirp, 2026-11-26)
  - To probe which class DRC resolves, add one scratch rule per class (`A.NetName == 'N' && A.NetClass == 'C'` with an
    impossible minimum) and run one DRC per net.
  - A class's track width is the router's preferred width in DRC, not a minimum.
  - Check that every class named in the .kicad_dru has nets: a pair rule bound to an empty class checks nothing.
- **`kicad-cli pcb drc --schematic-parity` checks parity only against a schematic beside the board** (same base
  name, same directory). A staged board in a build directory with no schematic next to it reports 0 parity errors
  without checking anything. Copy the current schematic beside the board first, or use a script that does. (KiCad 10, DroneChirp, 2026-11-26)
- **KiCad's "minimum connection width" (min_connection) defaults to 0, so DRC never checks how wide a same-net join
  is.** A track end that stops off its target's centreline can join through a sliver far narrower than the minimum
  track: a likely open at the fab. Set min_connection to the minimum track width in every project. Router or
  script ties should end on the target's centreline or pad centre. (KiCad 10, DroneChirp RC3)
  It is a floor and not a neck check: it cannot be limited by net and stops at 199 findings. At 0.25 mm the webs between neighbouring vias filled the list, and the one neck that mattered (0.14 mm)
  read 0.21. (DroneSAR-D, 2026-12-25)
- **An open-ended line is not a dangling track.**  Draw a stub as copper graphics on its net (KiCad joins them to the
  line they start on), or DRC calls its open end dangling. (AMOD-P2, PhMOD and the placement audit, 2026-10-28)
- **A fine board's DRC still uses each net's class.**  A 0.4 mm pitch QFN's stubs pass at 0.2 mm wide only (the
  Default class's 0.2 mm clearance applies between nets of that class); an LGA's unconnected pins, 0.15 mm apart, are
  each a Default net.  Put a fine tile's nets in the Fine class, and its unconnected pins too with a netclass pattern
  (`unconnected-(U601-*`). (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
- **Write DRC exclusions from the generator, with their reasons, and list them apart.** KiCad's CLI honours the
  project file's `drc_exclusions` (`kind|x|y|uuid|uuid`, x and y in nm, with a comment) and reports those items
  with `"excluded": true`. Generated from a table of (kind, part, pad, other part, why), each names one item, survives
  rebuilds, and cannot hide a new finding of the same kind. (GPiBridge rev B, 2026-11-21)
- **KiCad's `edge_clearance (min 0mm)` still reports a pad that ends on the edge.** For a footprint whose pad meets
  the edge by design, the rule takes `(severity ignore)`, and another check measures the pad in the gerbers. (CostasLink-FMC, 2026-11-27)
- **KiCad's solder-mask bridge check finds only openings that overlap** (same day, against DroneChirp's mask-dam
  lesson, "Measure the mask dam between an RF pad and a ground land on the plotted gerbers" in
  `guide/manufacturing/fab-package-and-order.md`). With the board's solder_mask_min_width at 0, a 0.06 mm dam
  between an RF pad and ground passes DRC. Measure
  the dams yourself: for each pair of pads of different nets on a face, the copper shapes' distance less both mask
  expansions (a binary search on SHAPE.Collide's clearance); fail under 0.10 mm (green) or 0.13 (other colours).
  CostasLink-FMC's narrowest was 0.150 mm, on 0.5 mm-pitch QFNs. (CostasLink-FMC rev B, 2026-12-09)
- **DRC slows with the square of the pieces on Edge.Cuts.** A panel of curved outlines drawn as 6,000 short lines
  took it minutes; the same outlines thinned to a few hundredths of a millimetre of error take 13 s. (KiCad 10.0.7, Hertz to
  Heart, 2026-12-23)
- **DRC cannot see copper that shorts a net-tie coil to itself.** A winding drawn as one footprint whose two pads are a
  net tie may be touched anywhere by either net, so a pour or track across its turns breaks no rule. Collide every other
  piece of copper with the winding away from its ends, in a script (`tools/board_check.py` in Hertz to Heart,
  2026-12-23). Tell the autorouter too: give it the winding's copper as an obstacle, links and leads included, or it
  shorts a track into them and DRC stays silent. And check the winding against itself, each turn against the next and
  each spiral against its own via (EGGdy Currents, 2026-12-23: `gen/stator.py`, `gen/routes.py`).
  **Measure "away from its ends" along the winding, not across the board.** Hertz to Heart's check left out 3 mm round each terminal, where the next turn
  passes too: a planted via that joined two turns there went unnoticed. It now lets only the first and last 10 mm of the line touch anything, the
  coil's own vias included, and names the place. Plant a short beside a terminal to try yours. (After a note from Happy B-Field Day, 2026-12-26.)
- **Run KiCad's own rule check on the parts alone, before any track.** Footprints from KiCad's library bring thermal vias
  that go through the board, and on a board with parts on both sides they can land on a pad of the part underneath.
  A courtyard check on each side alone cannot see it. (RabbitEars, 2026-12-23.)
  Such holes are pads, not vias, so an order note that counts vias, and a fill-and-cap request, miss them too. Take them out of the footprint and lay ordinary vias; the release
  stops at any plated hole in a footprint that should have none (`mfg/make_release.py`). (RabbitEars, 2026-12-24.)
  KiCad's Mini-Circuits FV1206 filters carry them in their small ground lands, where the paste is, too. (a private radar receiver board, 2026-12-26.)
- **Schematic parity reports every unconnected pin of a part drawn in units.** The netlist export names the net
  `unconnected-(U100J-PL23A-PadA2)`, the comparison expects `unconnected-(U100-...)`. Take the unit's letter out when
  the board is made (97 of 97 differences on an FPGA). (ECP5-white-rabbit, KiCad 10, 2026-12-24)
- **"Copper sliver" has no position in the JSON, and two pours of one net that touch make one at each end of the
  seam.** Look for vertices under 20 degrees in the filled polygons, and allow a counted number, not the kind.
  (ECP5-white-rabbit, KiCad 10, 2026-12-24)

## Schematic, symbols and ERC

- **KiCad symbol coordinates have y up.**  The SW_SPDT's pin 1 at (5.08, 2.54) is the
  *upper* right pin on the sheet; `mirror x` puts pole 3 on top.  Check a pin's sheet
  position before deciding which pole is "upper". (PID motor board, 2026-10-24/26)
- **Schematic quirks:**
  - A field's justification is mirrored when the symbol's rotation plus the field's
    angle is 180.
  - A footprint field's angle is **absolute**.
  - Pins that touch a wire's interior do not connect.
  - Text bounding boxes are about 2.0x the text size high, not 1.6x.
  - A field's glyphs sit in a measured band about the anchor (reference: -0.76 to
    +0.23 x size; value: +0.38 to +1.37 x size), and the anchor snaps to 1.27 mm.
  - Power symbols need numbers: seventy all referenced "#PWR" make `kicad-cli sch
    export netlist` warn "schematic has annotation errors". Number them `#PWR0001`...
    across the sheets of one run.
  - **Bus aliases live in the project file.** KiCad 10 keeps them in `.kicad_pro` as
    `schematic.bus_aliases: {"NAME": ["A[12..0]", "B", ...]}` (an object of member
    lists; a `{"members": [...]}` shape is ignored), and `kicad-cli sch upgrade` drops
    any `(bus_alias ...)` from a sheet wherever it is placed. A generator that writes
    the alias only into the sheet passes ERC until the first upgrade, then every wire
    into the `{NAME}` bus is "not a member" (ECP5 build 28: 26 warnings, found by the
    build, not by the manual ERC that ran before the upgrade). Write aliases into the
    project file; the inline form `{A[12..0] B C}` needs no alias but is 90 mm of text.
- **Pin names with spaces come out with underscores** in KiCad 10's symbols: "FC TX ->
  GPS RX" printed "FC_TX_->_GPS_RX". Use hyphens.
- **Local labels name a net with the sheet's path** ("/TX_FC_TO_GPS"); power symbols do
  not. A local label and a power symbol of the same name join under the power symbol's
  name. A board generator that looks nets up by name must try both.
- **kisch mirrored the field justification both ways for a mirrored symbol**, so a
  connector mirrored to face right had its value drawn inside its own box. A mirror about the
  vertical axis swaps left and right only (fixed in the GPS adapters' copy of `kisch.py`).
- **`extends` chains.** A KiCad 10 stock symbol may extend a parent that extends another
  (`OPA2189xDGK` → `OPA2196xDGK` → …); flattening one level yields a symbol with no pins. Resolve
  the chain recursively, and rename every `NAME_u_s` sub-symbol whatever its prefix.
- **ERC's JSON positions are in 100 mm units** (`"x": 2.9972` is 299.72 mm).
- **KiCad's ERC takes a pin named VSS for a ground pin** (ground_pin_not_ground). A negative supply pin needs another
  name in the symbol (VNEG), with the data sheet's name kept in its description. (DroneChirp-TXR, 2026-11-22)
- **`kicad-cli` reads a project's own library tables only if a `.kicad_pro` file is beside the schematic.** Without
  it every symbol of the project library is "not in the current configuration". (CostasLink-FMC, 2026-11-25)
- **Two power outputs on one net is an ERC error; a rail behind a ferrite or an inductor is "not driven".** Mark one
  pin of a regulator as the source and its twin as passive; give a filtered node, a converter's output and a bus fed
  by two parts a power flag each. (CostasLink-FMC, 2026-11-25)
- **KiCad snaps a field's anchor to the 1.27 mm grid**, so a reference at y - 0.3 and its value at y + 0.3 share one
  anchor (one "bottom", one "top" justified: they stack, they do not overlap, but every check that assumed 0.6 mm
  between them was measuring something KiCad does not draw). (CostasLink-FMC rev B, 2026-12-01)
- **ERC's "power pin not driven" is a list of the nets made through something KiCad cannot see a source in**: an
  eFuse's output, an inductor's far end, a ferrite's, a gain block's RF-out-and-supply pin behind its choke. Compute
  that list from the model (pins of power kind on nets with no regulator output) and put one PWR_FLAG on each, at its
  power symbol or the end of one of its wires: then ERC holds only what is meant. (CostasLink-FMC rev B, 2026-12-01)

## Footprints, net ties and 3D models

- **Renders of parts with no 3D model** (CostasLink-FMC, 2026-11-26): about 70 of its parts had none. For the render
  only, give each a plain body:
  - write the body as VRML, sized from its pads in the footprint's frame, on a copy of the board;
  - KiCad reads VRML in 0.1 inch units, with y up;
  - it draws `Box` but no `Cylinder`, so draw a barrel as a 20-sided prism (`IndexedFaceSet`) wound outward
    (wound inward, it renders black), its end caps as triangles round a centre point (a 28-sided face came out with spikes);
  - use KiCad's own model where one of the same shape exists (Amphenol 132134 for a 4-post vertical SMA). Never use
    one of another size: the library's only FMC model is the 10-row HPC, not the 4-row LPC;
  - render with a transparent background and crop to the alpha channel;
  - say in the README that the plain bodies are plain bodies.
- **For a README's pictures let KiCad export the scene and Blender light it** (DroneSAR-C, 2026-12-24; its `tools/render.py`
  and `tools/render_scene.py`). `kicad-cli pcb export glb --include-tracks --include-pads --include-zones --include-silkscreen
  --include-soldermask --fill-all-vias` takes 12 s and 41 MB for a 100 by 58 mm board and says which model it could not add.
  Blender 5.0's Cycles on the processor does the rest. What went wrong on the way, each seen by looking at the picture:
  - KiCad gives each colour one flat material and calls plastic, ceramic and ink metal: choose the material by its colour, in a table;
  - letters had gaps: the export cuts every via's hole out of the ink, where the board has ink on a covered via. Take the print
    from a second export of a copy without vias (3 s). More samples had changed nothing; the plotted silkscreen was whole;
  - turned parts look faceted or streaked: delete the export's own normals, merge the vertices, smooth by angle;
  - the back came out dark though it was lit: metal shows what it reflects, so turn the sky over as well as the lamps.
  For a scene that shows the board at work, and Blender without a denoiser, see [README as a showcase](../working/with-the-owner.md#readme-as-a-showcase).
- **For several boards in one picture, save each once as a `.blend` and append it** (DroneSAR, 2026-12-24; its `tools/render_stack.py`, `tools/stack_scene.py`). The import of one KiCad GLB took a minute
  and was done again for each picture; five rough pictures of three boards and a hundred bolts went from 6 minutes to 36 s. Read STLs with numpy: the import operator looks at the whole scene again for
  each, 1:45 for ninety. Copy the scene's folder first if another job may write it meanwhile.
  - A board appended by script has an identity matrix until `view_layer.update()`: turned over before that, it lost its scale of 1000 and was missing from the picture without an error.
  - A transparent picture is judged on the page's own white and dark, composited; a viewer that ignores alpha shows a faint beam as a solid block.
- **On a large board, give Blender the parts as solids and the copper as pictures** (ECP5-white-rabbit, 2026-12-24; its `tools/render_board.py` and `render_blender.py`). With copper as solids, a
  board of 159 x 158 mm with 820 parts was 158 MB and two minutes to export. Copper, mask openings and lettering plot in 3 s; laid on a slab with the real outline and holes, the shader makes gold, green and white of them,
  and letters come out whole.
  - EasyEDA has a model for most JLCPCB codes, cages and jacks included. It gives **the middle of the body and the height of its lowest point**, not where the file's zero goes. Taken for the zero, thirteen SMA
    jacks stood 4.25 mm too far out and the fibre cages under the board. Move each model by its own bounding box, then look whether every jack covers its holes.
  - It answered a dozen requests and refused the next with 403: fetch once and do not press on. The models are not ours to publish: keep them out of git.
  - 3D exports run at the same time need an output folder each: `kicad-cli` writes one `$tempfile$` beside `-o` (seen, 10.0.7), whatever `TMPDIR` says, and two spoil each other, with an error or without.
  - For Blender without a denoiser: `pip install oidn` in an environment of its own cleans the finished picture, and 44 samples are enough.
  - Look at the picture as a check of the board too: it showed lettering 0.1 mm apart that no rule had named.
  - **Where no model exists, build the connector from its data sheet's drawing** in FreeCAD (`freecadcmd`, one STL a material): an XT60, a terminal, a barrel jack and nine chips took 170 lines and one second, and
    are ours to publish. A hollow cone of solder under each pin makes the back look assembled. (BenchPower, 2026-12-24; its `tools/render_3d.py` and `render3d/`)
  - The straight view, with its scale known, carries other figures: connectors named at the board's edge, a simulation's temperatures laid over the parts (`tools/readme_figures.py` there).
- **easyeda2kicad footprints** are in the old format (run `kicad-cli fp upgrade`), and
  their courtyards exclude the pads.
- **PCB coils as net-tie footprints** (the footprint's own copper is the spiral, joining
  pad 1 to pad 2; OWLternating Current's `gen/coils.py`):
  - the footprint's copper may overlap its own pads without a DRC error, but pads with
    no net (the layer-change vias) are still held to hole clearance against it;
  - DRC never checks a net tie's copper against its own pads, so the generator must
    check that geometry itself;
  - DRC does not compare copper of no net in one footprint with copper of no net in
    another, so the courtyard must enclose all of a coil's copper: it is the only check
    that keeps two spirals apart.
- **A stock 3D model's axes are the stock footprint's.**  A footprint drawn in another frame
  (CostasLink's underside socket: rows along -x, the even row at -y) shows KiCad's socket
  model turned 90 degrees.  Give the model a `rotate` in the footprint (gen/footprints.MODEL_ROT)
  and LOOK at `kicad-cli pcb render --side bottom`: Jason saw it in the 3D view (Prompt 35).
- **A PCB coupler or other copper-only element is a net-tie part**, not a label: a symbol with the
  line's two pins and the coupled line's two, a footprint whose own copper joins each pair
  (`net_tie_pad_groups`), `in_bom` off. Then ERC, the netlist walk and the board all know it.
- **The pour runs straight over copper drawn inside a net-tie footprint, and the DRC says nothing.** An `fp_poly` has
  no net, so the filler does not keep away from it, and a net tie is exempt from the check that would complain. Two
  printed quarter-wave stubs were shorted to ground that way 0.4 mm from their lines, 4.4 dB at 9.4 GHz, past the DRC
  and two design reviews; the field solve of the *filled* board found it. Draw a keep-out (copper pour only) round such
  copper, and check the filled board: intersect every drawn shape with every fill (`pcbnew`, `SHAPE_POLY_SET`). (a private radar receiver board, 2026-12-23)
- **Footprint items keep the library's uuids in every copy** (GPSDO rev B, 2026-10-09).
  A generator that copies a `.kicad_mod`'s text into the board gives every instance's
  pads, graphics and keep-outs the same uuids: 97 of them on 1491 items. KiCad 10's
  solder-mask check keys apertures by uuid, and it reported a U.FL's mask rectangle as
  bridging a track of another U.FL's net 125 mm away, in one build and not the next.
  Give each instance's items their own uuid, derived from the reference and the library
  uuid so rebuilds stay identical (GPSDO `pcb/build_pcb.py`, `footprint()`).
- **KiCad's share ships no STEP file for some library footprints** (the WSON-8 DSG0008A, the HRO
  USB-C, the 1812 fuse).  The release check that every model resolves is right to fail; point
  those footprints at a stand-in body of the same name in the project's own 3dshapes. (AMOD-P and AMOD-A, 2026-10-25)
- **A stand-in VRML body is drawn in mm and VRML's unit is 2.54 mm:** substitute it with a scale of 1/2.54.  And
  copy a SWIG vector's numbers before the list that owns it goes away: `m.m_Scale` kept as a proxy wrote a scale of
  1486236861 into the board file. (RF-MOD and the Icepi Pmod adapter, 2026-10-25)
- **Render one tile at a time while laying it out.**  `kicad-cli pcb export svg` of F.Cu, F.Silkscreen and
  F.Courtyard, cropped to the cell with Inkscape's `--export-area`, shows a tile at 35 px/mm in seconds; most
  mistakes are visible before DRC runs. (AMOD-P and AMOD-A, 2026-10-25)
- **Number an exposed pad as the footprint does.** A definition's "EP" matches no pad of a KiCad QFN (its paddle
  is "33" on a 32-pin part): resolve it from the footprint file when the definition is loaded, so the symbol, the
  netlist and the board agree. The FMC footprint's pads are "C01", not "C1": the same. (CostasLink-FMC, 2026-11-25)
- **Render from a copy and `${KIPRJMOD}` points at the copy's folder** (2026-12-10). The README's renders were
  made from a copy of the board in `build/render/`, so every model in the project's own library resolved to
  nothing there: the four edge SMA jacks (the RF connectors), the FMC connector and three small parts were missing
  from every render. The model gate passed, because it resolved paths against `hardware/`. Write absolute paths into
  a render's copy and fail if a `${KIPRJMOD}` is left. Then look at the render for the parts that matter most. In
  KiCad's Python, `fp.Models()` hands out copies: clear the list and add the models again. (CostasLink-FMC, 2026-12-10)
- **A 3D model for a part the library lacks: start from the nearest library model and change it to the drawing**
  (same day). KiCad's library has four edge-mount SMAs and one right-angle through-hole SMA. gmsh's OpenCASCADE
  kernel (pip's gmsh) imports a STEP, cuts the barrel out with a box, scales and moves it, and adds the body, legs
  and pin drawn as boxes and cylinders. Measure a thread on the meshed surface: OpenCASCADE's bounding box of a
  B-spline was 0.3 mm loose. Write a coloured `.wrl` for the footprint and a `.step` of the same name for KiCad's
  STEP export. Models converted from EasyEDA stay out of a public repository; KiCad's are CC-BY-SA 4.0, so a
  derived model carries that licence and says where it came from. (CostasLink-FMC, 2026-12-10)

## Text, fonts and barcodes

- **KiCad's stroke font is about as wide as it is tall**: measured with `PCB_TEXT.GetBoundingBox()`
  on the op-amp board at 0.15 mm stroke, capitals advance 0.95-1.05 x the size per character
  ("PUSH-PULL" at 0.8 mm = 7.45 mm, "OUTPUT CURRENT" = 10.8 mm, "FOLLOWER x1" = 8.4 mm), lowercase and
  digits 0.8-0.9 x ("1: X to IN- (x11)" at 0.8 mm = 11.3 mm), and a lone letter 1.2 x. The earlier
  "0.76 x size" in this guide was a lowercase average and put four titles through box edges (no
  rule here gives that width any more; the "0.76 x size" in "Schematic quirks" and in "Nothing overlaps
  anything", `guide/schematic/drawing-and-netlist.md`, is where a schematic field's glyphs sit about
  its anchor). Measure a
  string before giving it a slot: load the board in pcbnew and ask for the bounding box. The board's
  DRC rules (silk text 0.8 mm minimum, silk-to-silk clearance 0.15 mm, warnings counted) then catch
  every overlap, so design to them rather than to the eye: lines of lowercase text 0.8 mm high need a
  pitch of 1.3-1.5 mm (descenders and commas), capitals 1.2 mm. A dashed stage box's title must
  dodge the wires that enter the box from above: a vertical feed to a transistor's collector cuts the
  title strip in two, and a transistor's symbol circle (r 4 mm) blocks the rows beside it.
- **The schematic's own characters**: KiCad's stroke font has ± (U+00B1); write "±13 V", not "+/-13 V",
  on the board and on the sheet.
- **Text strokes are clamped to a quarter of the character width.** 0.58 mm wide letters
  came out with 0.145 mm strokes and failed DRC's 0.15 mm `text_thickness`. Keep letters at
  least 0.6 mm wide for 0.15 mm strokes, and assert it where texts are made (GPS adapters).
- **0.8 mm text is up to 1.1 mm tall** once it has parentheses, commas or descenders.
  Lines of notes need a pitch of about 1.36 mm, or leave the parentheses out.
- **QR codes are a board item in KiCad 10** (`pcbnew.PCB_BARCODE`, `BARCODE_T_QR_CODE`).
  - Make it a knockout (`SetIsKnockout(True)`): a white square with the modules left
    dark. Silkscreen modules on a dark mask read inverted, which many phone cameras will
    not decode.
  - KiCad pads the knockout by at least a tenth of the code's size (9 mm -> 10.8 mm), and
    DRC wants 1 mm of "barcode visual separation" from the board edge and from vias.
  - Make it on the front and `Flip()` it to the back, so it reads right from the back.
  - Give the search for its place the mounting holes too: they are often added outside the parts list. And excuse
    DRC's "barcode visual separation" for vias alone, never as a kind: BenchPower's script excused them all, and the
    code stood on the centre hole until a render showed it (2026-12-23).
  - Measure its extent with `GetBoundingBox()`, not from the size you asked for.
- **KiCad's text bounding box includes the font cell**, about 0.3-0.4 mm above the
  capitals. A containment check on KiCad's boxes needs that much tolerance, or a heading
  standing on its own box's edge reads as "in" the box.
