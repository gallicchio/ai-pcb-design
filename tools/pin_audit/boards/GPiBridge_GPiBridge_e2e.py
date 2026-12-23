"""Pin audit config: GPiBridge rev A, bus lines traced contact to GPIO THROUGH the transceivers.

Same netlist, rails and PARTS as GPiBridge_GPiBridge.py (loaded from it); only PASSTHRU and PAIRS differ.  The
SN75160B's and SN75161B's internal pairing (bus pin <-> terminal pin of the same channel) is put in PASSTHRU from their
pin figures, so each IEEE-488 contact is walked to the RP2354A pin it finally reaches; it must be the GPIO the firmware
uses for that line (gen/pins.py), and no other GPIO.
"""
import os

_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'GPiBridge_GPiBridge.py')).read())

PASSTHRU = {
    # sn75160b.txt:11-37, DW pin figure: channel c is Bc = pin c+1 and Dc = pin 20-c ("B1 2 19 D1" ... "B8 9 12 D8")
    'SN75160B': {str(c + 1): str(20 - c) for c in range(1, 9)} | {str(20 - c): str(c + 1) for c in range(1, 9)},
    # sn75161b.txt:9-27: REN 2/19, IFC 3/18, NDAC 4/17, NRFD 5/16, DAV 6/15, EOI 7/14, ATN 8/13, SRQ 9/12
    'SN75161B': {'2': '19', '3': '18', '4': '17', '5': '16', '6': '15', '7': '14', '8': '13', '9': '12',
                 '19': '2', '18': '3', '17': '4', '16': '5', '15': '6', '14': '7', '13': '8', '12': '9'},
}

_LINES = {  # line: (IEEE-488 contact, GPIO the firmware uses, gen/pins.py)
    'DIO1': (1, 4), 'DIO2': (2, 5), 'DIO3': (3, 6), 'DIO4': (4, 7), 'DIO5': (13, 0), 'DIO6': (14, 1),
    'DIO7': (15, 2), 'DIO8': (16, 3), 'EOI': (5, 8), 'DAV': (6, 9), 'NRFD': (7, 10), 'NDAC': (8, 11),
    'IFC': (9, 12), 'REN': (17, 13), 'ATN': (11, 14), 'SRQ': (10, 15),
}
PAIRS = [p for p in PAIRS if p[0].startswith('USB')]
for line, (contact, gp) in _LINES.items():
    PAIRS.append(('%s contact %d -> GPIO%d' % (line, contact, gp), ('J2', str(contact)),
                  ('U1', r'^GPIO%d_%d$' % (gp, _RP_PIN[gp])), ('U1', r'^(?!GPIO%d_)' % gp)))
