"""Pin audit config: gps-gh-adapters, GPS ANY-TO-ANY (GPS_AnyToAny) rev A, gps-gh-adapters.

Netlist: hardware/GPS_AnyToAny/checks/netlist.net, exported 2026-10-09T14:45:59, after GPS_AnyToAny.kicad_sch
(14:45:58); both committed in 7f5dd26, tagged revA, unchanged since.  The ordered revision.

Same regulator, rails and port pinouts as GPS_10to8 (loaded from gps-gh-adapters_GPS_10to8.py).  Six GH headers on
one set of bus lines: J1/J4 10-pin (DS-009 GPS + safety), J2/J5 8-pin (Cube GPS1), J3/J6 6-pin (DS-009 basic GPS port,
DS-009_Pixhawk_Connector_Standard.txt:155-172: 1 VCC +5V, 2 TX (OUT), 3 RX (IN), 4 SCL, 5 SDA, 6 GND), and J7, a 2x10
2.54 mm header whose pinout is the project's own (docs/PINOUTS.md; README line 138: every signal over a ground pin):
2 +5V, 4 TX, 6 RX, 8 SCL, 10 SDA, 12 SAFETY_SW, 14 SAFETY_LED, 16 VDD_3V3, 18 BUZZER, odd pins and 20 GND.
"""
import os

_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'gps-gh-adapters_GPS_10to8.py')).read())
NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'gps-gh-adapters', 'hardware', 'GPS_AnyToAny', 'checks', 'netlist.net')

# signal: (pin on a 10-pin, pin on an 8-pin or None, pin on a 6-pin or None, pin on J7)
_SIG = {'TX': (2, 2, 2, 4), 'RX': (3, 3, 3, 6), 'SCL': (4, 4, 4, 8), 'SDA': (5, 5, 5, 10),
        'SAFETY_SW': (6, 6, None, 12), 'SAFETY_LED': (7, 7, None, 14), 'VDD_3V3': (8, None, None, 16),
        'BUZZER': (9, None, None, 18)}
_TARGET = {'J4': 0, 'J2': 1, 'J5': 1, 'J3': 2, 'J6': 2, 'J7': 3}   # which column of _SIG each header uses
PAIRS = []
for name, pins in _SIG.items():
    for tgt, col in _TARGET.items():
        p = pins[col]
        if p is None:
            continue
        PAIRS.append(('%s: J1.%d -> %s.%d' % (name, pins[0], tgt, p), ('J1', str(pins[0])), (tgt, r'_%d$' % p),
                      (tgt, r'_(?!%d$)\d+$' % p)))
# (first run: the forbid regex was _(?!N$)\w+$, which matched inside "VDD_3V3_8" and failed two good lines: fixed to
# match only the trailing pin number.)
# and the lines that must NOT reach the 8- and 6-pin ports, where those pins are GND or absent: VDD_3V3 (10-pin 8)
# must not reach the 8-pin's pin 8 (GND); BUZZER (10-pin 9) has nowhere to go on the 8 or 6-pin.
for tgt in ('J2', 'J5', 'J3', 'J6'):
    PAIRS.append(('VDD_3V3 J1.8 reaches nothing on %s' % tgt, ('J1', '8'), ('J7', r'_16$'), (tgt, r'.')))
    PAIRS.append(('BUZZER J1.9 reaches nothing on %s' % tgt, ('J1', '9'), ('J7', r'_18$'), (tgt, r'.')))
