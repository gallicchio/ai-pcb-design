# The impedance table against the copper

`check_impedance_table.py` fails a release whose impedance table does not say what the board is: the width, the gap and the
stack-up's name. The rules are in [guide/fast-digital](../../guide/fast-digital/fast-digital.md) (choosing the line) and
[guide/manufacturing](../../guide/manufacturing/order-form-and-release.md#order-form-options) (ordering it). It lives here because every board with
controlled lines needs the same one.

```sh
python3 check_impedance_table.py BOARD.kicad_pcb GERBERS.zip      # the table is found in the zip, the order notes beside it; exit 1 and a FAIL for each fault
python3 check_impedance_table.py BOARD.kicad_pcb TABLE.txt FABRICATION_NOTES.txt --nets '0.3=_JACK$'
python3 check_impedance_table.py --self-test                      # planted faults must be found
```

What a board does: copy the file into its `tools/`, call `check(board_text, table_text, notes_text)` from `make_release.py` when the table and the
notes are written, and stop the release on any fault (`RabbitEars/mfg/make_release.py`).

- It looks sideways from every track of a row's width and takes the median distance to the filled pour, or to the pair's other line (found by its name).
- It reads the free-form tables of the eight boards that had one on 2026-12-25: a layer's KiCad name, then width and gap in mm, then ohms.
- Where supply tracks have the same width as the controlled lines, name the controlled nets with `--nets`; the FAIL line lists the nets that are off.
- **For a pair it checks the gap between the two lines, not a "ground beside" column.** ECP5-white-rabbit's table said 0.2 mm there and passed, while the median was 0.5 mm. To measure it, give the tool a row for the
  same width as a single line. That table now says "0.2 mm or more", which holds because the solver moves by less than 5 % from 0.2 mm to no ground at all. (2026-12-25)
- **It does not know the impedance.** That the drawn width and gap give 50 ohm is the solver's part, and the fab's own calculator's.

Tried on 2026-12-25: it finds RabbitEars' fault in the files that were ordered (0.25 mm in the table, 0.20 on the board). BenchPower, BenchRF, DroneChirp-TXR and
both DroneSAR boards pass.
