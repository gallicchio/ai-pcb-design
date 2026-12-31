# KiCad and other software

Read before scripting KiCad or trusting what its DRC, ERC or zone fill reports. The facts here are bound to a version (KiCad 10.0.x unless a rule says otherwise). `footprints-and-3d-models.md` is for footprints, 3D models and pictures made with Blender; `other-software.md` holds the quirks of tools that are neither KiCad nor a simulator.

## Start with these

The rules of this topic that have cost a board, an order or a week when missed.

- [pcbnew's Flip() onto the back mirrors y, whatever its enum says](kicad.md#pcbnew-from-a-script)
- [A pour can fill in pieces that every connectivity check calls whole](kicad.md#drc-connectivity-and-net-classes)
- [KiCad netclass patterns match the whole net name, as a wildcard, or as a regex only when written `^...$`](kicad.md#drc-connectivity-and-net-classes)
- [`kicad-cli pcb drc --schematic-parity` checks parity only against a schematic beside the board](kicad.md#drc-connectivity-and-net-classes)
- [A no-fill rule area empties every zone under it, the protected net's own included](kicad.md#zone-fills-and-rule-areas)
- [KiCad's "minimum connection width" (min_connection) defaults to 0, so DRC never checks how wide a same-net join is](kicad.md#drc-connectivity-and-net-classes)

## Rules filed elsewhere

Rules a reader of this topic needs that are filed under another one.

- A fetched footprint can carry the board edge: [parts/sourcing-and-choosing.md](../parts/sourcing-and-choosing.md#codes-ratings-packages-and-footprints)
- Redrawing a generated schematic with wires, the circuit unchanged: [schematic/drawing-and-netlist.md](../schematic/drawing-and-netlist.md#flow-sheets-and-wires)
- When a custom router plateaus, get a second opinion before changing the stack: [routing/trials-and-diagnosis.md](../routing/trials-and-diagnosis.md#trials-reworks-and-diagnosis)
- 3D models: Every part has one; missing ones were noticed every time (Lorenz P2, ECP5 P2, Icepi P39): [mechanical/mechanical.md](../mechanical/mechanical.md#board-outline-holes-and-cable-room)
- A planned row is joined only at an anchor KiCad recognises: [routing/planned-copper.md](../routing/planned-copper.md#joins-that-kicad-recognises)
- KiCad gives new items random UUIDs, so a script that picks among items by UUID (e.g. the first DRC marker's item) is not repeatable: a rerun of the same step on the sa...: [build-system/generators-and-build.md](../build-system/generators-and-build.md#determinism)
- Trace every "Unused primitive" warning to its primitive: [simulation/field-solves.md](../simulation/field-solves.md#running-a-believable-3d-solve)
- 2 oz copper changes the rules: [power/power.md](../power/power.md#current-in-copper-vias-and-connectors)
- A new footprint goes into a folder of its own, not into the previous revision's: [build-system/siblings-and-documents.md](../build-system/siblings-and-documents.md#sibling-boards-and-revisions)
- A vendored router has inputs that are not in its signature: [routing/planned-copper.md](../routing/planned-copper.md#planned-copper-and-the-router)
- A placer's model of the back must be KiCad's: [placement/placement.md](../placement/placement.md#reversed-parts-on-the-back)
- An island with a pad and no via passes the net check and fails DRC as zone against zone: [routing/cleanup-and-checks.md](../routing/cleanup-and-checks.md#tidy-passes-after-routing)
- Strips of solder mask over the holes of a heat pad: a footprint of your own instead of a stock `_ThermalVias` one: [manufacturing/order-form-and-release.md](../manufacturing/order-form-and-release.md#order-form-options)
- Design a picture for the width at which it is shown, and label its parts in words: [working/figures-and-documents.md](../working/figures-and-documents.md#figures-that-outlive-the-conversation)
- An exception in a distance rule needs a layer: [manufacturing/fab-package-and-order.md](../manufacturing/fab-package-and-order.md#through-hole-and-hand-soldered-parts)

<!-- index:begin -->
## Files in this topic

| file | covers | rules | size | newest lesson |
|---|---|---|---|---|
| [footprints-and-3d-models.md](footprints-and-3d-models.md) | KiCad's footprints and 3D models, and pictures made with Blender | 30 | 20 KB (~5k tokens) | 2026-12-31 |
| [kicad.md](kicad.md) | KiCad 10 | 75 | 44 KB (~11k tokens) | 2026-12-31 |
| [other-software.md](other-software.md) | Other software | 12 | 6 KB (~1k tokens) | 2026-12-30 |

## Every rule, by file and heading

Each line is a rule's own opening words. Open the file at the heading for the reason,
the evidence and how to check it.

### [KiCad's footprints and 3D models, and pictures made with Blender](footprints-and-3d-models.md)

**[Footprints, net ties and 3D models](footprints-and-3d-models.md#footprints-net-ties-and-3d-models)** (19 rules, newest 2026-12-31)

- Renders of parts with no 3D model
- For a README's pictures let KiCad export the scene and Blender light it
- For several boards in one picture, save each once as a `.blend` and append it
- On a large board, give Blender the parts as solids and the copper as pictures
- easyeda2kicad footprints are in the old format (run `kicad-cli fp upgrade`), and their courtyards exclude the pads
- PCB coils as net-tie footprints
- Across an isolation barrier, measure what a part's land leaves
- A stock 3D model's axes are the stock footprint's
- A PCB coupler or other copper-only element is a net-tie part
- The pour runs straight over copper drawn inside a net-tie footprint, and the DRC says nothing
- Footprint items keep the library's uuids in every copy
- KiCad's share ships no STEP file for some library footprints
- KiCad's 3D export draws parts that are not fitted unless told otherwise
- A stand-in VRML body is drawn in mm and VRML's unit is 2.54 mm
- Render one tile at a time while laying it out
- Number an exposed pad as the footprint does
- Render from a copy and `${KIPRJMOD}` points at the copy's folder
- A 3D model for a part the library lacks: start from the nearest library model and change it to the drawing
- A thin stray line in a render: render again at another size before looking for copper

**[Pictures of a system of several boards](footprints-and-3d-models.md#pictures-of-a-system-of-several-boards)** (11 rules, newest 2026-12-31)

- In Blender a KiCad GLB lies x right and y up as on the board, in metres; do not trust its origin
- In a KiCad GLB each part is a node named by its reference, so a part or a corner of a board can be taken out of the model
- A table that turns a model's colours into materials by the nearest colour is wrong without a word for any colour that it does not list
- Plan the picture in Python and let Blender only render it
- KiCad's shadows can be taken out of a finished render
- Let the script refuse a picture
- Make the solder mask half transparent for a view from a distance
- Look at an upright flat board well from the side, not along its plane
- Use parallel projection for a picture with a scale bar, and print the sizes as numbers too
- A grey band at a picture's lower edge can be an orthographic camera that stands below the floor
- After an import in headless Blender call `view_layer.update()` before reading a place

### [KiCad 10](kicad.md)

**[Running KiCad and its Python](kicad.md#running-kicad-and-its-python)** (6 rules, newest 2026-12-30)

- KiCad's Python has no numpy
- Running KiCad: On the owner's workstation the AppImage is the newest `~/.local/bin/kicad-10*.AppImage` (`kicad-cli` is a subcommand)
- Two KiCad AppImages started together in one `TMPDIR` mount over each other, and one waits forever
- The GUI under Wayland
- Let an explicit tool path win, and check the version of one found on PATH
- The AppImage does not ship every 3D model its footprints name

**[pcbnew from a script](kicad.md#pcbnew-from-a-script)** (14 rules, newest 2026-12-30)

- pcbnew's Flip() onto the back mirrors y, whatever its enum says
- The page: The board sits in the middle of its page with a margin (25 mm) and the title block clear below it; a board at the page's 0,0 overl
- In KiCad 10's Python, take an item off a board with `board.Delete(item)`, not `board.Remove(item)`
- pcbnew from a script
- Layer names in pcbnew
- `BOX2I.Merge()` returns a non-owning view of the box it was called on
- `SHAPE_POLY_SET.Outline(i)` is a view into the set
- pcbnew hands back a fresh Python wrapper on every call, so `is` never matches
- KiCad 10's SWIG loses VECTOR2I after a Remove/Add and a connectivity rebuild
- pcbnew 10.0.7 from Python
- Don't fork a Python process that holds a loaded pcbnew board
- pcbnew's `Save()` and kicad-cli write project files beside the board
- KiCad 10's Python: delete a footprint's child with the footprint's own Delete (board.Delete segfaults on it
- In KiCad's Python, never use the value a BOX2I method returns as a reference

**[Moving a routed board](kicad.md#moving-a-routed-board)** (3 rules, newest 2026-12-01)

- Move a routed board with pcbnew's `BOARD.Move()`, then move the drill/place origin and the grid origin by hand
- Prove the move token by token, not with a line diff
- Don't move a loaded board in memory and then refill it

**[Zone fills and rule areas](kicad.md#zone-fills-and-rule-areas)** (8 rules, newest 2026-12-30)

- The filler joins a via to a fill only if the via's centre lies outside every no-fill rule area
- Antipads can be added as no-fill rule areas at refill time,
- When a fill is slow, look at the thermal spokes, not at the arcs
- With remove-unused-layer pads on, a signal via's knockout in an inner fill is its drill radius plus the clearance,
- A no-fill rule area empties every zone under it, the protected net's own included
- Same-net vias whose pads touch keep their pads on every layer
- A block copied from another board fills with the host board's spoke width
- KiCad removes a pour's islands only on a fill made after the connectivity knows the zone's fill

**[DRC, connectivity and net classes](kicad.md#drc-connectivity-and-net-classes)** (25 rules, newest 2026-12-30)

- KiCad renames copper that touches another net's, and then its DRC finds no short
- A ground-piece search must not walk through a zone object
- A 'silk clipped by solder mask' warning names the nearest pad, not the cause
- A pour can fill in pieces that every connectivity check calls whole
- A zone fill's narrow necks
- DRC findings that a script's own checks miss
- DRC rule trap: A custom `silk_clearance` rule on text makes KiCad 10 report every designator against Fab text and courtyards as `silk_overlap`
- KiCad netclass patterns match the whole net name, as a wildcard, or as a regex only when written `^...$`
- `kicad-cli pcb drc --schematic-parity` checks parity only against a schematic beside the board
- KiCad's "minimum connection width" (min_connection) defaults to 0, so DRC never checks how wide a same-net join is
- An open-ended line is not a dangling track
- A fine board's DRC still uses each net's class
- Write DRC exclusions from the generator, with their reasons, and list them apart
- KiCad's `edge_clearance (min 0mm)` still reports a pad that ends on the edge
- KiCad's solder-mask bridge check finds only openings that overlap
- A distance of zero to a keep-out area passes KiCad's check
- DRC slows with the square of the pieces on Edge.Cuts
- DRC cannot see copper that shorts a net-tie coil to itself
- Run KiCad's own rule check on the parts alone, before any track
- Schematic parity reports every unconnected pin of a part drawn in units
- "Copper sliver" has no position in the JSON, and two pours of one net that touch make one at each end of the seam
- A design-rule check cannot see an open port: "unconnected" is a statement about pads
- Two boards that slot together need the short-circuit check across the gap as well
- KiCad 10.0.7's rules check does not measure a round hole against a slot
- A via of a net can stand 0.05 mm beside the pour of the same net, and KiCad says nothing

**[Schematic, symbols and ERC](kicad.md#schematic-symbols-and-erc)** (13 rules, newest 2026-12-31)

- KiCad symbol coordinates have y up
- Schematic quirks: A field's justification is mirrored when the symbol's rotation plus the field's angle is 180
- Pin names with spaces come out with underscores
- Local labels name a net with the sheet's path
- kisch mirrored the field justification both ways for a mirrored symbol
- `extends` chains: A KiCad 10 stock symbol may extend a parent that extends another (`OPA2189xDGK` → `OPA2196xDGK` → …); flattening one level yields
- ERC's JSON positions are in 100 mm units
- A netlist leaves the list `(pins)` out for a part without pins
- KiCad's ERC takes a pin named VSS for a ground pin
- `kicad-cli` reads a project's own library tables only if a `.kicad_pro` file is beside the schematic
- Two power outputs on one net is an ERC error; a rail behind a ferrite or an inductor is "not driven"
- KiCad snaps a field's anchor to the 1.27 mm grid
- ERC's "power pin not driven" is a list of the nets made through something KiCad cannot see a source in

**[Text, fonts and barcodes](kicad.md#text-fonts-and-barcodes)** (6 rules, newest 2026-12-30)

- KiCad's stroke font is about as wide as it is tall
- The schematic's own characters
- Text strokes are clamped to a quarter of the character width
- 0.8 mm text is up to 1.1 mm tall
- QR codes are a board item in KiCad 10
- KiCad's text bounding box includes the font cell

### [Other software](other-software.md)

**[Fetching from the web](other-software.md#fetching-from-the-web)** (3 rules, newest 2026-12-09)

- Datasheet fetching (2026-10-09): ADI's direct PDF links want a browser `User-Agent` (a bare `curl` times out); Skyworks' `/-/media/` links need the e
- Test a changed User-Agent against every host the tool talks to, before release day
- TDK's site refuses scripted downloads

**[PDF and image tools](other-software.md#pdf-and-image-tools)** (6 rules, newest 2026-12-30)

- Read a chart's curves from the PDF's vector paths
- Inkscape 1.x hangs with `DISPLAY`/`WAYLAND_DISPLAY` and a session bus
- Ghostscript's PDFs differ every run
- On Ubuntu, Ghostscript may write its temporary files only in `/tmp`, `/var/tmp` and `~/tmp`
- A PNG palette of 256 colours counts by area, so thin coloured lines turn grey
- When a matplotlib figure has a title over all its plots, take the title out of the automatic layout or do not also reserve room for it

**[FreeCAD](other-software.md#freecad)** (2 rules, newest 2026-12-29)

- `freecadcmd` returns 0 when the script it ran has crashed
- FreeCAD 1.1's `transformGeometry` fails on NorComp's STEP

**[Wine and serial ports](other-software.md#wine-and-serial-ports)** (1 rule, newest 2026-11-21)

- Wine maps every host serial device to a COM port by itself
<!-- index:end -->
