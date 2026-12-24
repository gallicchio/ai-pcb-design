# The order notes against the order form

`check_order_notes.py` fails a release whose `FABRICATION_NOTES.txt` does not follow JLCPCB's order form line by line, or whose
remark does not fit the form's box. The rule is in
[guide/manufacturing](../../guide/manufacturing/fab-package-and-order.md#order-form-options). It lives here because every board needs the same one.

```sh
python3 check_order_notes.py mfg/release/FABRICATION_NOTES.txt    # exit 1 and a FAIL line for each fault
python3 check_order_notes.py --form                               # the form's fields, in order
python3 check_order_notes.py --self-test                          # planted faults must be found
```

What a board does: copy the file into its `tools/`, call `check(text, names_in_the_gerber_zip)` from `make_release.py` after the notes and the zip are written, and stop
the release on any fault. `wireless-white-rabbit/mfg/order_form.py` is a short example that passes (a panel with parts on both sides);
`DroneChirp-TXR/mfg/fab_notes.py` computes far more of the values from the board.

It fails on a field that is missing, empty, repeated or out of the form's order, on a field that another choice opens
(Gold Thickness, Layer Stackup, Beveling, Panel Format, "Single Piece / Complete File"), on impedance control of +-10% with no
impedance table in the zip, and on a remark over 200 characters or broken over lines. It does not know whether a value is right for the board.

The form is JLCPCB's of 2026-12-24. **When the form changes, change `FORM` here first,** then copy the file to the boards.
