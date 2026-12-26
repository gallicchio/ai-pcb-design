# Has anything compared this footprint with its part?

`check_lands.py` asks it of every footprint on a board or in a library, and fails for each one that nothing has compared, by name. The rule is in
[guide/verification](../../guide/verification/gates.md#checks-no-board-ships-without), check 4. It lives here because every board needs the same one.

```sh
python3 check_lands.py hardware/BOARD.kicad_pcb gen/lands.json --report mfg/release/FOOTPRINT_CHECK.txt    # exit 1 and a FAIL line for each fault
python3 check_lands.py hardware/lib/BOARD.pretty/NEW.kicad_mod gen/lands.json    # the moment a footprint is drawn or copied
python3 check_lands.py hardware/BOARD.kicad_pcb gen/lands.json --report ... --todo    # empty rows for what nothing has compared
python3 check_lands.py --self-test                                  # planted faults must be found
```

**Why it exists.** `footprint_check.py` lays JLCPCB's land pattern of each ordered code on the pads. For a part that JLCPCB does not list (sent in, hand-fitted, a code without a drawing) it
has nothing to lay, and it printed a "?" and passed. Such a part, the Si549, stood on two boards with its pads turned by 90 degrees.

**What a board does.** Copy the file into its `tools/`, keep the table with the other sources, and stop the build and the release on exit 1. In the table each remaining footprint gets one row:

```json
{"Si549_7.0x5.0mm": {"source": "206617A figure 6.1, table 6.1", "terminals": [["1", -1.815, -2.54, 1.17, 1.40], ["7", 0, -2.75, 0.60, 1.10]]},
 "TestPoint*":      {"nothing_soldered": "bare pads for a probe"},
 "SFP_Plug":        {"excused": "a card edge, not a part; drawn from SFF-8432's figure"}}
```

(The Si549's row is cut to two of its eight terminals.)

- **Take the terminals from the outline drawing, not from the land pattern** the footprint was drawn from: a misreading of that drawing would stand in both and agree with itself.
- The frame is the footprint's: from above, x to the right, y down, mm, centre and size. If the outline is drawn the other way up, turn the whole table, centres and sizes together.
- **A ball grid:** many outline drawings show the balls from below. Look where the body view beside it has ball A1's corner, and turn the rows or the columns over, not both. Enter
  a ball as the square inside it, 0.7 x its diameter: its full box covers only 79 % of a round pad of the same size, and a right footprint fails (BenchPower, TI's YFP0012, 2026-12-26).
- **A footprint for two sizes of part** (an 0805 or a 1206 LED) takes both parts' contacts in one row, each number twice (HertzToHeart).
- `"pin"` as a sixth entry is a pin that goes through a hole; its corners must lie inside the drill, before plating.
- **A contact is asked on the face where the part stands; `"B"` as a sixth entry asks for the other face.** Give an edge-launch jack's lower legs and a card edge's far contacts that way.
  Until 2026-12-26 11:25 copper on either face would do, and a jack without its lower pads passed (found by BenchRF with a planted fault): take the newer copy.
- **A part that is not fitted, or is sent in, may still have JLCPCB's drawing.** `footprint_check.py` asks only for the order's list, so a memory, an FPGA and an amplifier were
  "compared by nothing" while the drawing was there to fetch. It is a good second witness beside the outline (DroneChirp-ECP5, 2026-12-26).

**What it does not see:** a footprint numbered unlike its symbol, a body that meets its neighbour, a pad much larger than its terminal, the nets, whether an edge connector stands at the edge, or a wrong number in the table.

**Tried on (2026-12-26):** ECP5-white-rabbit before and after the repair (it fails the first by both ways), and eight other boards without a table. There it named between 1 and 15 footprints a board:
test pads and printed stubs, but also end-launch jacks, shield frames, three ball grids and an LGA-32 that the board's report shows no comparison for.
