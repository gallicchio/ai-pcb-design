# Pin audit config: op-amp-pcb, the discrete op-amp (rev A, built and working: README photos, 2026-11-10).
#
# No ICs: six SOT-23 transistors (2N3904 = MMBT3904 C20526, 2N3906 = MMBT3906LT1G C53444), four diodes, two LEDs.
# The power check therefore has nothing to table (no IC supply pins); the discrete pinouts are checked by reading
# in PIN_AUDIT.md, and this config walks the signal pairs.
#
# Netlist: the project's own out/opamp.net (2026-10-29 21:39).  Checked current on 2026-11-16: re-exported from the
# committed hardware/opamp.kicad_sch (last changed in 86d8314, 2026-10-29, the pre-order commit; the working tree's
# uncommitted changes are BRINGUP.md, bringup/, docs and the README only) with KiCad 10.0.7 into the scratch area;
# parts, values, footprints, net names and connectivity are identical.
import os

NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'op-amp-pcb', 'out', 'opamp.net')

# ---- rails: a bench supply at +/-15 V (docs/HANDBOOK.md:110 "+/-15 V in (the rails are 0.17 V lower, after the
# Schottkys)"); D3/D4 B5819W in series, VF 0.6 V max at 1 A (datasheets/B5819W_SL_C8598.pdf:57), 0.15-0.3 V at the
# board's few mA -> 14.7 .. 14.85 V.  (No IC pin sits on them; listed so the walk stops at the rails.)
RAILS = {
    'GND': (0.0, 0.0),
    '/+15V_IN': (14.0, 15.0),
    '/-15V_IN': (-15.0, -14.0),
    '+15V': (13.7, 14.85),
    '-15V': (-14.85, -13.7),
}

PARTS = {}
NOT_IC = set()

# ---- pairs: the differential input, connector to transistor base, and the chain's stage-to-stage links.  The
# function regex matches the netlist's pin names (B_1, E_2, C_3 for SOT-23: base 1, emitter 2, collector 3).
PAIRS = [
    ('IN+ BNC J2 -> Q2 base',          ('J2', '1'), ('Q2', r'^B'), ('Q1', r'^B')),
    ('IN+ terminal J5.1 -> Q2 base',   ('J5', '1'), ('Q2', r'^B'), ('Q1', r'^B')),
    ('IN- BNC J1 -> Q1 base',          ('J1', '1'), ('Q1', r'^B'), ('Q2', r'^B')),
    ('IN- terminal J4.1 -> Q1 base',   ('J4', '1'), ('Q1', r'^B'), ('Q2', r'^B')),
    ('Q2 collector -> Q3 base',        ('Q2', '3'), ('Q3', r'^B'), ('Q3', r'^[EC]')),
    ('Q3 collector -> Q4 base',        ('Q3', '3'), ('Q4', r'^B'), ('Q4', r'^[EC]')),
    ('Q3 collector -> Q5 base',        ('Q3', '3'), ('Q5', r'^B'), ('Q5', r'^[EC]')),
    ('Q4/Q5 emitters -> OUT BNC J3',   ('Q4', '2'), ('J3', r'^In'), None),
    ('Q4/Q5 emitters -> OUT term. J7', ('Q4', '2'), ('J7', r'^Pin_1'), None),
]
