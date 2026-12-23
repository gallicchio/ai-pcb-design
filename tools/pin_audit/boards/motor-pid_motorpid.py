# Pin audit config: motor-pid, the motor PID board (rev A, built and working: README's video, 2026-11-10).
#
# Netlist: the project's own out/motorpid.net (2026-10-29 22:08).  Checked current on 2026-11-16: re-exported from
# the committed hardware/motorpid.kicad_sch (last changed in 33fce3c, 2026-10-29, the pre-order commit) with KiCad
# 10.0.7 into the scratch area; parts, values, footprints, net names and connectivity are identical.
#
# Sources: the project's datasheets/ PDFs read with `pdftotext -layout <pdf> <txt>`; "file:line" is the line of that
# text.  The LM321's SOT-23-5 drawing is a picture: read off page 1 of the PDF rendered (pdftoppm -f 1 -l 1).
import os

DS = 'motor-pid/datasheets/'
NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'motor-pid', 'out', 'motorpid.net')
LM = DS + 'LM321MFX_NOPB_C9405.pdf'

# ---- rails -------------------------------------------------------------------------------------------------------
# /+15V_IN, /-15V_IN: a bench supply at +/-15 V (docs/HANDBOOK.md:28 "+15 V, ground, -15 V into the POWER terminal";
#   :215 "POWER: ±15 V ... ±12 V works") -> 12.0 .. 15.0 V each.
# +15V / -15V: through D1 / D2, SS34 Schottkys in series.  SS34 VF 0.55 V max at 3 A (SS34_C8678.pdf:74); at the
#   board's 4 mA (HANDBOOK.md:30) to 0.35 A (F1) it is 0.15 .. 0.55 V -> 11.45 .. 14.85 V.  HANDBOOK.md:41 expects
#   +/-14.8 V.
RAILS = {
    'GND': (0.0, 0.0),
    '/+15V_IN': (12.0, 15.0),
    '/-15V_IN': (-15.0, -12.0),
    '+15V': (11.45, 14.85),
    '-15V': (-14.85, -11.45),
    # Virtual grounds (each op-amp's + input is on GND: U2.1, U3.1, U4.1, U5.1), listed only so the pair walk stops
    # at a summing junction instead of flooding through every resistor of the loop; no supply pin sits on them.
    'Net-(U2--)': (0.0, 0.0),
    'Net-(U3--)': (0.0, 0.0),
    'Net-(SW3-A)': (0.0, 0.0),
    'Net-(SW4-A)': (0.0, 0.0),
}

PARTS = {
    'LM321': {   # TI LM321MF/NOPB, SOT-23-5 (DBV): 1 +IN, 2 V-, 3 -IN, 4 OUTPUT, 5 V+ (page 1 "Connection Diagram")
        # The operating rating is on the total, V+ - V- = 3 .. 30 V (LM:101 "Supply Voltage 3V to 30V"; abs max
        # :71 "Supply Voltage (V+ - V−) 32V").  Both rails come from one +/-15 V supply, so each pin gets half of it:
        # V+ 1.5 .. 15 V, V- -15 .. -1.5 V.  On the derived rails the total is at most 29.7 V.
        '5': ('V+', 1.5, 15.0, LM + ':101 "Supply Voltage 3V to 30V" (half each side); pin: page 1 "5 V+"'),
        '2': ('V-', -15.0, -1.5, LM + ':101 "Supply Voltage 3V to 30V" (half each side); pin: page 1 "2 V−"'),
    },
}

# ---- pairs: no digital or differential-signal pairs.  The loop's signs are checked at the error amplifier's two
# inputs, the driver's two inputs and the position follower.
PAIRS = [
    ('TARGET -> U1 +IN',              ('SW1', '2'), ('U1', r'^\+'), ('U1', r'^-')),
    ('LOOP (POSITION) -> U1 -IN',     ('SW2', '2'), ('U1', r'^-'), ('U1', r'^\+')),
    ('POT wiper (J5.2) -> U7 +IN',    ('J5', '2'), ('U7', r'^\+'), ('U7', r'^-')),
    ('SUM (U3 out) -> U6 +IN',        ('U3', '4'), ('U6', r'^\+'), ('U6', r'^-')),
    ('DRIVE (J4.1) -> U6 -IN (R18)',  ('J4', '1'), ('U6', r'^-'), ('U6', r'^\+')),
]
# The P, I and D stages end at the virtual grounds above (R11, R12, R13 into U3's -IN), so their signs are traced
# by hand in PIN_AUDIT.md.
