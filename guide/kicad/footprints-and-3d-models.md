# KiCad's footprints and 3D models, and pictures made with Blender

Footprints with copper of their own, 3D models that are missing or stand wrong, and renders of one board or several.
KiCad 10.0.x and Blender 5.0 unless a rule says otherwise.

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
  For a scene that shows the board at work, and Blender without a denoiser, see [README as a showcase](../working/figures-and-documents.md#readme-as-a-showcase).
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
    Another project met the file in the folder where the export was started, so give each export an empty working folder as well. Leave copper out where
    the picture allows: a 56 x 140 mm board is 50 MB with tracks and pads, 10 with parts, mask and print, 5 with parts alone. (a private radio project, 2026-12-30)
  - For Blender without a denoiser: `pip install oidn` in an environment of its own cleans the finished picture, and 44 samples are enough.
    Or render with EEVEE, which needs none: without a screen, on an integrated graphics chip, 2000 x 1400 at 96 samples came out clean. Its first
    start compiles shaders, some 15 s. (Blender 5.0.1 as Debian packs it; a private radio project, 2026-12-30)
  - Look at the picture as a check of the board too: it showed lettering 0.1 mm apart that no rule had named.
  - **Where no model exists, build the connector from its data sheet's drawing** in FreeCAD (`freecadcmd`, one STL a material): an XT60, a terminal, a barrel jack and nine chips took 170 lines and one second, and
    are ours to publish. A hollow cone of solder under each pin makes the back look assembled. (BenchPower, 2026-12-24; its `tools/render_3d.py` and `render3d/`)
  - **Or draw the bodies in Blender itself, one Python function a kind** (SMA, slide switch, USB-C, barrel jack, coil, transformer, fuse), and print the name of
    every part that fell back to a plain box, so that a new part cannot pass unseen. (AMOD-and-RFMOD, 2026-12-30; its `scripts/render_bodies.py`)
  - **A model reader must raise an error on a shape it does not know.** Ours read only the face sets of a VRML file and skipped its boxes without a word, so one
    chip was missing from a finished picture while the list of parts without a body was empty. (AMOD-and-RFMOD, 2026-12-30)
  - **A connector's total length is not its height above the board.** An SMA jack described as "13.5 mm tall" stands 9.5 mm above the board; the other 4 mm are its legs. The wrong figure
    was in the parts table, the footprint and the 3D model, and came to light only when the body was drawn for a picture. (AMOD-and-RFMOD, 2026-12-30)
  - **To know whether a picture is out of date, hash the board file without its uuids and its zone fills.** KiCad 10.0.7 filled the same unchanged board
    with different points from one build to the next (211 lines of difference), so a hash of the whole file always says "changed". (AMOD-and-RFMOD, 2026-12-30)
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
- **Across an isolation barrier, measure what a part's land leaves.** KiCad's 1812 land leaves 2.7 mm between its pads; one with short pads leaves
  3.2. (KiCad 10.0.7; a private radio project, 2026-12-30)
  **And see that both lands reach their copper.** One such capacitor stood so that a land missed its pour by 0.65 mm. The netlist was right, and no
  check can see it before the zones are poured: look at the picture. (a private radio project, 2026-12-31; as drawn)
- **A stock 3D model's axes are the stock footprint's.**  A footprint drawn in another frame
  (CostasLink's underside socket: rows along -x, the even row at -y) shows KiCad's socket
  model turned 90 degrees.  Give the model a `rotate` in the footprint (gen/footprints.MODEL_ROT)
  and LOOK at `kicad-cli pcb render --side bottom`: Jason saw it in the 3D view (Prompt 35).
  **Look at your own bodies from both ends as well.** A battery plug's mouth pointed into the board in the render; the land pattern was right and the
  body turned round. A reader would have trusted the picture. (a private radio project, 2026-12-30; seen in a render)
- **A PCB coupler or other copper-only element is a net-tie part**, not a label: a symbol with the
  line's two pins and the coupled line's two, a footprint whose own copper joins each pair
  (`net_tie_pad_groups`), `in_bom` off. Then ERC, the netlist walk and the board all know it.
  Custom pads that touch, in one footprint with `(net_tie_pad_groups "1, 2")`, pass KiCad's shorting check with parity on; no separate net-tie part is
  needed. (KiCad 10.0.7; a private radio project, 2026-12-30)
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
- **KiCad's 3D export draws parts that are not fitted unless told otherwise.** `kicad-cli pcb export glb` (and `step`) put a 20 W load on the board
  that the parts list leaves out; the option `--no-dnp` ends it. The pictures of `kicad-cli pcb render` leave such parts out by themselves, so the two
  disagreed. (KiCad 10.0.7; a private radio project, 2026-12-31; seen in a picture)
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
- **A thin stray line in a render: render again at another size before looking for copper.** KiCad 10.0.7's "high" quality drew a short line at one place on
  both faces at 1000 x 2400 pixels and none at 1400 x 3000; the gerbers had nothing there. (a private radio project, 2026-12-30)

## Pictures of a system of several boards

- **In Blender a KiCad GLB lies x right and y up as on the board, in metres; do not trust its origin.** Find the mesh whose name ends in `_PCB`, take
  its bounding box and set that on the outline file. It also shows when model and outline file differ in size. (Blender 5.0.1; a private radio
  project, 2026-12-30)
- **In a KiCad GLB each part is a node named by its reference, so a part or a corner of a board can be taken out of the model.** The board's own
  layers are meshes whose names end in `_PCB`, `_soldermask`, `_silkscreen`, `_copper`, `_pad` and `_via`. To cut a piece out, remove what lies
  outside, cut what crosses the edge with `bmesh.ops.bisect_plane`, and close the cut with four thin strips in the laminate's colour. List every part
  that the cut runs through: with the place wrong by 5 mm the list named seven, so it also checks that the piece stands where its file says. (KiCad
  10.0.7, Blender 5.0.1; a private radio project, 2026-12-31)
- **A table that turns a model's colours into materials by the nearest colour is wrong without a word for any colour that it does not list.** Steel
  shields were drawn as copper, and nobody saw it until a close-up of one board was made. List the colours of all models once, and compare them with
  the table. (a private radio project, 2026-12-31; seen in a picture)
- **Plan the picture in Python and let Blender only render it.** Python reads the boards' files, places everything, checks the fit and works out the
  camera; Blender computes the same points, and the script stops if the two differ by more than a pixel. Names, lines and all checks then need no
  Blender, and new names on an old render take a second instead of ten minutes. (a private radio project, 2026-12-30)
  Find the places for new names in the same way: a stand-in that draws only the outlines of things and cables, and then runs the real writer of names
  with its checks, answered for all pictures in 4 s. One render at the end is enough. (a private radio project, 2026-12-31)
  In KiCad's own render the places of the board's four corners do the same for a flat view: every part's position becomes a pixel, and a name stays
  right when its part moves. (KiCad 10.0.7; a private radio project, 2026-12-31)
  For its view in perspective a pinhole camera does it: 11 numbers, fitted once from the screw holes. A check that the holes' gold rings lie where
  they are expected says when the camera has moved. (a private radio project, 2026-12-31; KiCad 10.0.7)
- **KiCad's shadows can be taken out of a finished render.** `kicad-cli pcb render --quality high` with a transparent background draws the shadow as
  black with an alpha below 255, and in a flat view it looks like a second plate. The board stands at 255. Set every pixel that is both dark and not
  solid to nothing; no picture has to be rendered again. Where a script takes the opaque area for the board, see that the shadow does not count.
  (KiCad 10.0.7; a private radio project, 2026-12-31)
- **Let the script refuse a picture:** a name on a name, on a thing or on a cable, a line through a name, a name outside the picture, a target that is
  hidden (one ray from the camera). A hidden target is easy to miss by eye, because the line still ends on something. (a private radio project,
  2026-12-30)
  Arrows and measures must be known to that test too: a name lay on an arrow that was only paint to it. And a self-test that plans every picture
  renders none. On the first run with a board's real 3D model a capacitor hid the place that a name points at, and one chip was drawn twice, by the
  model and as the scene's own block. After a model is put in for the first time, render every picture in which the board stands, and look at each. (a
  private radio project, 2026-12-30)
  **Names written again on an old render are held against the old list of hidden targets.** A name that was added since stands on no such list, so
  nothing asks whether its target can be seen. Let the script stop at a name that the render did not know. (a private radio project, 2026-12-31; read
  in the script)
  And one that was hidden and has been moved clear is still reported. After any change of a name's place render that scene in full once. (a private
  radio project, 2026-12-31)
- **Make the solder mask half transparent for a view from a distance.** KiCad exports one that hides the copper. An alpha of about 0.6 and a darker
  laminate show traces and printed antennas. (a private radio project, 2026-12-30; seen in the pictures)
  Polished copper on a board that stands upright mirrors the horizon and turns as dark as the mask over it. More light makes it worse, because the
  mask gets brighter and the copper does not. Metallic 0, roughness 0.6 and a mask with an alpha of 0.5 bring it back. (a private radio project,
  2026-12-30; seen in the pictures)
- **Look at an upright flat board well from the side, not along its plane.** With the camera about 50 degrees off the direction in which the board
  points it reads as a board; at 28 degrees it is half as wide as it should look. (a private radio project, 2026-12-30; seen in the pictures)
- **Use parallel projection for a picture with a scale bar, and print the sizes as numbers too.** In perspective the bar holds at one depth only. In a
  parallel view from a slant it holds in one direction: for boards seen from 48 degrees above the table and turned by 14, a long side measured with
  the bar comes out 1 % short and a short side 24 %. (a private radio project, 2026-12-31)
- **A grey band at a picture's lower edge can be an orthographic camera that stands below the floor.** It happens when the camera looks down only a
  little. Move it back until every line of sight starts above the floor. (Blender 5.0.1; a private radio project, 2026-12-30)
- **After an import in headless Blender call `view_layer.update()` before reading a place:** until then every world matrix is still the identity. (a
  private radio project, 2026-12-30)
