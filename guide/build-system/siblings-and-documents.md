# Sibling boards, scripted edits and generated documents

What changes when a second board or a second revision shares the code, and how documents are written from the same source.

## Sibling boards and revisions

- **A second board from the same pipeline** (GPiBridge Lite, 2026-10-06): one
  environment variable selects it, and one module holds every path that differs
  (project, checks, release folder, image names), so the two never overwrite each other.
  Refactor the shared code into functions first, and after each step check that the
  first board's schematic and board files come out **byte for byte** the same: with
  deterministic builds that is a free regression test, and it caught a refactor that
  had silently run a whole drawing section five times.
- **When one board's script reuses another's, assert which folder each shared module came from.** Both boards had a `circuit.py`; an import that put the other board's folder first in
  `sys.path` silently gave the wrong circuit. (DroneSAR-D, 2026-12-25)
- **Two boards that share a release script share its scratch files.** Both exported the part positions to one `build/pos.csv`; a run that read while another wrote saw no parts at all, one time in six. Give each run a temporary folder. (DroneSAR, 2026-12-26)
- **With both seeds set KiCad may still write the same items in another order** (two screw holes changed places: 16,594 lines of diff, a new hash, and a good release called old). Compare the files as sets of top-level items without
  their uuids; if they are equal, keep the old file. (DroneSAR-C, `tools/same_board.py`, 2026-12-26)
- **Board IDs.** To tell variants apart in one firmware image, look first for a
  resistor that both boards already have in the same place, and fit it with a different
  value or to the other rail (GPiBridge's DC pull-up, 10 k up, became the Lite's 1 k
  down). The spare pin first chosen for a strap turned out to be walled in by
  decoupling copper.
- **A board's placement record is not a shared file, even if its code is generic.** A placement script that holds the
  board's own base md5, outline and steps changes with every placement step, and making it "shared" between two boards'
  repos blocked the other board's parity gate at each step. Fork it, or keep the steps in a data file beside it. (DroneChirp, 2026-11-26)
- **The next revision's netlist beside the released one, from the same generator** (DroneChirp-TXR RC3, 2026-12-01).
  A switch (`--rc3 N`, a module constant the sheets test as `RC3 >= n`) draws revision N into a frozen set of its own;
  without it the generator writes the released board byte for byte, re-checked IDENTICAL after every edit.  Keep the
  new parts in a table of their own that is merged into the part table only for that build, and build the set's
  library beside it with the library script's own steps, then compare it with the released library: only added files
  may differ.  Otherwise an unused new symbol or footprint quietly changes the released board's library the next time
  anyone regenerates it.  Make each revision small, gate it fully (ERC, pin audit, a net walk per new circuit) and send
  the layout side the comparer's delta: refs, nets, footprints, and every package change before it is drawn.
- **Draw a part added late at the END of its sheet** (CostasLink, Prompt 31).  The generators number
  references in drawing order, and the board's hand anchors are by reference: a DNP pull-up drawn beside
  the TCXO renumbered R220-R227 and the anchors then placed the wrong parts (a 49.9 ohm into a jack's
  leg, a DRC fault).  The balun's DC blocks and the TCXO's pull-up are drawn last, after the sheet's
  other parts, and the build's netlist is diffed against the last commit's for the sheet's references.
- **Variants of one instrument keep one harness.** Generate a function-to-pin map (`build/harness.json`) from each
  board's netlist and compare them in a release gate ("Two boards built in parallel drift unless a check stops them", 2026-11-25). (DroneChirp, 2026-11-26)
- **A fix found on one board goes to every board that copies the part, the same day.** (motor-pid rev A, 2026-10-29)
  - The op-amp's review round 1 (2026-10-27) found its KF301 footprint had read the "3.60" of the front view as a depth, and turned the CPL 180 so the wire openings face the edge.
  - motor-pid, generated from the same code, kept the misreading for two more days. All three of its terminal blocks would have been fitted with the openings facing into the board.
  - AMOD-and-RFMOD's KF301 still had it (body -4.0 / +3.6, table 0) and was fixed in that board's pre-order checks the same day, 2026-10-29 (CPL +180, body 3.7 / 4.0, a wire-face check in `check_outputs.py`); the op-amp's own 3D model kept the old depths.
  - The same happened to the first-designator lookup in PLACEMENT_CHECKS. motor-pid's copy dropped the lines for J3, J6 and D3/D4 and had none at all for D5/D6.
  - After a lesson names a part or a function, grep every board for it, **on every branch**: `git grep -l -i <part> $(git for-each-ref --format="%(refname:short)" refs/heads)` in each repository.
    A search for files missed the one other copy of a faulty footprint: it was on a branch, checked out under `build/`. (ECP5-white-rabbit, 2026-12-26)
- **A new footprint goes into a folder of its own, not into the previous revision's.** KiCad reads a whole folder to
  load one footprint. Ten files added to rev A's folder gave every footprint of rev A's board another UUID, with not a
  line of rev A's design changed. (GPiBridge rev B, 2026-11-21)
- **After changing a generator that an older revision shares, rebuild the older revision in a copy and compare.**
  Schematic byte for byte; tracks, vias, and footprints with their UUIDs. It found the folder above, and two lines of
  the schematic's generator moved past each other: the order things are drawn in is the order of the file. Do it in a
  copy: a newer KiCad rewrites the old board's fills and file format, and the diff in place is all noise. (GPiBridge rev B, 2026-11-21)

**Two boards built in parallel drift unless a check stops them** (2026-11-25, DroneChirp-TXR and DroneChirp-ECP5)

When a design forks into two boards that must stay equivalent, copies drift within hours. Each agent edits its own copy,
and the coordinator improves the original. In the first scan, 18 shared files had drifted: the second board's filter and
pattern tools still had a superseded filter row. Its enclosure was still the first board's, byte for byte. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)

- **Classify every common file** in a manifest (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25):
  - shared: byte-identical;
  - forked: differs, with the reason written down;
  - home: one copy, which the other repo links to;
  - ignored: caches and generated files.
  New files in a shared directory are shared by default.
- **Add a check script to both boards' release gates.** It fails on a shared file that differs, a shared file present
  in one repo only, or differing drone-facing connector pinouts (each board writes build/harness.json by function, not
  by reference designator). It warns on unclassified files. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Number every cross-board change** as a parity item, keep each board's status in its own file, and send the change to
  both agents in the same turn. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Where code must differ only in numbers,** split it into shared logic plus a per-board config, rather than copying
  and editing. (DroneChirp-TXR and DroneChirp-ECP5, 2026-11-25)
- **Make every shared step say which board it tested.** A second board built by the first one's scripts reported "every check
  passed" while its FPGA timing step had placed the FIRST board's receiver on the FIRST board's pins: the script took its
  files from the folder of the code, not of the board. Pass the board's folder to every step, print the board's name and
  one fact only it has, and look for each step's input files by path before believing the first green build. (a private radar receiver board, 2026-12-23)

## Scripted edits and renames

- **Never replace a string you have not proved non-empty.**  A scripted edit computed `old` as a slice that came out
  empty, and `s.replace("", new)` inserted `new` between every character of a 50 kB board module.  It was recovered
  by striding the corrupt text (`s[L::L+1]` with `L = len(new)`), but every scripted edit now asserts `old` is non-empty
  and occurs exactly once, and a scratchpad copy is taken before each one. (AMOD-2 and RF-MOD-2, 2026-10-25)
- **Rename with a tokenizer, not a regular expression.**  The same two characters were tile names, USB-C pin names
  ("A4": "VBUS"), local net names ("N1", "P1"), a 4046's R1 and C1, a paper size (an A1 sheet), a PBM header ("P1\n")
  and the reel suffix of part numbers (ADL5350ACPZ-R7).  Change a whole-string token only where the code makes it a tile
  (the tile constructor's first argument, the silk number, the keys of the per-tile dicts), change prose by word with a
  list of protected phrases, then grep the diff for a changed token glued to a hyphen or a part number.  Net names built
  on the tile name ("/X3_V33") hide from a word-boundary search: search for the name followed by an underscore too. (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **A document can hold two numberings.**  The tutorial's appendix kept the plan's tile numbers beside the as-built
  ones; renaming the whole file would have pointed the plan's "Y9, an H-bridge" at the built board's noise source.
  Rename only the as-built sections and mark the plan's names as its own. (renaming the AMOD and RF-MOD boards' tiles, 2026-10-28)
- **Rename the file with its references.**  An appendix's text was changed to new board names and its images kept the
  old file names: three broken pictures, found a day later.  After any rename, loop over every referenced file and
  check it exists. (AMOD-C, AMOD-M and AMOD-B, 2026-10-28)
  A change of design has references too. Mounting two boards upright and no longer crossed changed fifteen pages, four tools, the order list and every
  picture. Count the words to search for before the first edit ("crossed", "slant", "45 degrees", the old names) and again after the last: nothing
  else shows that it is finished. (a private radio project, 2026-12-30)
- **After a scripted edit of a generator, list its definitions.** A cut "from marker A to marker B" took five
  functions that lay between; another script checked everything and wrote at the end, so one failed assertion lost
  all of it. Small edits, each written when made; then `grep -n "^def "`. (GPiBridge rev B, 2026-11-21)

## Generated documents

- **Generated documents.** From the source of truth, generate:
  - the pinout (ASCII art), a bring-up handbook and the end-user guide (GPSDO P29);
  - PDFs and PNGs of every sheet, layer plots cropped to the board outline (Lorenz P2),
    and 3D renders from several sides.
- **Look at the output.** Export the schematic to PDF/PNG, render the board, and look,
  as Jason will. Most of his corrections were visible in one glance at a render.
  - **To look at one corner as the fab prints it**, use
    `GPSDO-PYNQ-Z2/pcb/silk_region.sh BOARD X0 Y0 W H out.png`.
  - It plots F.SilkS, F.Mask and Edge.Cuts one at a time
    (`kicad-cli pcb export svg --mode-single --page-size-mode 0`). It crops
    each by rewriting the SVG's `viewBox` in board millimetres, recolours it
    and stacks the three.
  - One plot of all the top layers buries the silkscreen under copper fill
    and Fab text (GPSDO r45).
- **Every page fits what is on it: sized to it, centred, filling it** (Jason, 2026-10-29: "The
  board in ./mfg/release/CostasLink-PYNQ-Z2_assembly_top.pdf should take up the entire page (with
  a reasonable margin). Right now, if I were to print it, I couldn't read it. In general, the
  schematics, PCBs, and PDFs should be sized and centered properly. I've seen many examples of
  things hanging off of the page or the page being far too big for the thing on it.").
  - Schematic sheets, board plots, assembly drawings, block diagrams, renders and figures. The
    drawing spans the paper less a margin of about half an inch (12.7 mm, past any printer's
    unprintable edge), in whichever orientation suits its shape, with its centre at the page's.
    Nothing hangs off an edge; nothing sits in a corner of a page several times its size.
  - **The exporters do not do this.** kicad-cli plots a board 1:1 where it lies on its sheet. The
    CostasLink assembly drawing put the 120 x 100 mm board in the top-left corner of an A4 page,
    using 41 % of its width. Its `--scale 0` (autoscale) stayed on A4, at 77 % of the height and
    66 % of the width, 10 pt off centre (KiCad 10.0.7).
  - **Fit it after export:** CostasLink's `tools/fit_pdf.py fit IN OUT --caption "... scale
    {scale}:1"`.
    - It measures each page's drawn box with Ghostscript's bbox device, scales it onto Letter and
      centres it, all in vectors.
    - It prints the scale in the bottom margin, because a fitted drawing is no longer 1:1.
    - `make_release.py` runs it on both assembly drawings and refuses one that fails `check`.
  - **Plot drawings meant for paper in black** (`--black-and-white`). KiCad's pale yellow
    F.Silkscreen and pink B.Silkscreen hardly show on a printed page.
  - **A schematic's sheet size is chosen for its content.** The content fills the frame the
    same way the frame fills the page; a block that overflows gets a bigger sheet, or goes on
    a sheet of its own.
  - **Check it in code and by eye.** `fit_pdf.py check` prints each page's fill and its
    offset from centre. It cannot see a drawing clipped at the edge, or a circuit lost in one
    corner of a frame that fills the page. Render each page with `pdftoppm` and look at it whole.
  - **A board that hangs off its sheet at 1:1 must be plotted at another scale first** (the
    op-amp, 2026-10-29).  Its board sits at the sheet's origin, so at scale 1 its left jacks
    were off the A4 page, where the bbox device cannot see them.  At any scale but 1 kicad-cli
    centres the board (measured: `--scale 1.5` put the outline 150.1 mm wide, 1 pt off
    centre), so plot at 1.5 and fit from there; the op-amp's copy of `fit_pdf.py` takes
    `--from-scale 1.5`, so the caption's scale is against the board, not the plot.
  - **Make the fitted PDF the same every build:** Ghostscript's pdfwrite writes a date, a
    document ID and an XMP packet; `-dOmitInfoDate -dOmitID -dOmitXMP` drop them (gs 10.06),
    and two rebuilds then match byte for byte.
  - **Check that no text crosses the frame.**  The op-amp's title block (110 mm) holds about
    60 characters of title and 79 of each line under it; a 113-character company line and a
    98-character comment ran off the A2 page, and the schematic's overlap check, which reads
    the generator's boxes, passed them.  `pdftotext -bbox-layout` gives every printed line's
    box: fail any outside the frame, the frame's own ruler (one or two characters) excepted
    (op-amp `scripts/check_outputs.py`, `check_prints`).
- **Bound every scripted edit of a hand-written document by the thing it replaces.** A
  table copied from a generated file ends at its last row, not at the next `##` heading.
  Keep a scratch copy of the document before the edit and diff after it. CostasLink's
  PLAN.md lost 70 lines of prose after a refreshed table (Response 10). The project had
  never been committed, and the text came back only from the session transcript.
- **A document-claims check must collapse whitespace before matching** (op-amp board,
  `scripts/gen_docs.py`). Prose wraps at 80 columns, so a regex written for "open-loop gain of about
  139" never matches "open-loop gain of\nabout 139" and reports every claim stale. Normalise the file
  with `re.sub(r"\s+", " ", text)` first; write the patterns against the normalised text.
- **Block diagrams are generated, annotated and pedagogical** (CostasLink, 2026-10-09, Jason's request).
  Once the design is settled, draw it as block diagrams whose block titles read at a glance and whose
  EVERY arrow carries a box with the signal's level (dBm and mV), centre frequency, bandwidth and DC
  offset, plus a thumbnail of the signal in time or frequency, and a "how to read this" paragraph for
  the students.  Make them from the budget's JSON (docs/blockdiagram.py -> docs/images/block_*.svg, text
  kept as text so it zooms) so the numbers cannot drift from the design; a PNG for the README.  A
  stray `%` in a formatted matplotlib string is the usual crash.
- **Give each tile its own picture in its handbook entry.**  Render the board's top at about 25 px/mm, find the board
  in the image by its solder-mask green (columns and rows where G > R + 12 and G < 110), and crop each tile's frame
  with 0.9 mm round it.  A table with the picture in the first column and the description beside it means the reader
  never scrolls back to the board.  Save as JPEG: a render compresses badly as PNG. (AMOD and RF-MOD, 2026-10-28)
- **Generate the README's tables and the handbooks from one source.**  A per-tile record (what it does, the chip and
  its maker's page, specs, limits, experiments, how to cable it, what to buy) feeds both, so they cannot disagree. (AMOD and RF-MOD, 2026-10-28)
  Make it a step of the build: a threshold, its budget and the text changed together an hour before the end. (a private radio project, 2026-12-30)
- **An assembly drawing is plotted from Fab, silkscreen and outline, without the drawing sheet.** (AMOD and RF-MOD boards' pre-order checks, 2026-10-29)
  - `--include-border-title` puts the board 1:1 in the corner of an A4 frame. F.Cu plotted black buries the silk under the
    pours.
  - Plot F.Fab, F.Silkscreen and Edge.Cuts (B.Fab, B.Silkscreen mirrored), then fit to Letter with the scale in a caption
    (CostasLink's `fit_pdf.py`).
  - On a page with slack, put the caption half a margin under the drawing. At the paper's foot it widens the drawn box
    that `fit_pdf.py check` measures, and a centred drawing fails as off centre.
- **Numbers written into prose get a script that computes each one and looks for its words in the page.** One list of (what, computed value, the words as the
  page has them) fails both when the design moves and when the page is edited. DroneSAR's tutorial quotes 36 numbers that way (`tutorial/check_numbers.py`, 1 s);
  its README had gone on saying a panel was "not designed yet" after it was. (DroneSAR, 2026-12-25)
  **When a number improves, look for the pages that still quote the old one; when advice changes, look for the ink.** Three shared pages still quoted a first
  estimate (VSWR 9.4), and a silkscreen still carried advice that a later solve had disproved. No rule check finds either. (a private radio project, 2026-12-30; found on a
  render)
  **A sentence about another author's number is made from the same row as the number.** Notes in three tools and six pages said "3 dB because the
  antennas stand slanted", typed. When the antennas were changed the number followed by itself and the words did not; the tool that reads the row now
  writes the phrase too. A number that its owner is about to compute again is not quoted at all: give its size in words, and let a test hold the words
  to the value. (a private radio project, 2026-12-30)
  **A table computed from another work's file is written by a script the first time.** One typed with a calculator was right, and nothing would have
  said so after the first change of its source. The script cost a quarter of an hour. (a private radio project, 2026-12-30)
  Two band borders typed into a page were wrong on the day they were written. (a private radio project, 2026-12-30)
  **When a number has a cautious published form and a raw one, let one function choose, and take every print from it.** A board's own sheet had the
  raw one, 3 dB better than the published. (a private radio project, 2026-12-30)
- **A corrected dimension also lives in the parts list: let the last step of the build search every written file for retired numbers.** After a review
  the stem of a copper slug went from 3.7 x 5.5 to 3.6 x 5.4 mm in the drawing, the outline file and the notes. The parts list still ordered the old
  size, typed in the script that writes it: 0.01 mm of play a side in a slot that may end at 3.72 x 5.52. Write the text from the one place that holds
  the size. The search found six more places on its first run over 113 files. (a private radio project, 2026-12-31; found by a third reader)
- **Check each connector's sentence in the documents against the model.** The notes, the README and the label said
  the 1 pps input was 50 ohm; the model had the termination unfitted (rightly: a 3.3 V source of 50 ohm would be
  1.65 V into 50 ohm, under the threshold). (CostasLink-FMC, 2026-11-26)
