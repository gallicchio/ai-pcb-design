"""Pin audit config: GPiBridge Lite rev A (no transceivers: RP2354A pins on the bus through 100 ohm), GPiBridge.

Netlist: hardware/checks/lite/netlist.net, exported 2026-10-06T21:42:31, after GPiBridgeLite.kicad_sch (21:42:29);
both committed in e9c8bba (rev A ordered) and unchanged since.  So it is the ordered revision.

Rails and the RP2354A / XC6206 tables are the full board's (GPiBridge_GPiBridge.py, loaded below): the same
regulator, core regulator and USB-C input.  The Lite has no +5V_GPIB and no SN7516x.
"""
import os

_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'GPiBridge_GPiBridge.py')).read())

NETLIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'GPiBridge', 'hardware', 'checks', 'lite', 'netlist.net')
RAILS = {k: v for k, v in RAILS.items() if k != '+5V_GPIB'}
PARTS = {k: v for k, v in PARTS.items() if k in ('RP2354A', 'XC6206 3.3V')}
PASSTHRU = {}

_LINES = {  # line: (IEEE-488 contact, GPIO the firmware uses, gen/pins.py)
    'DIO1': (1, 4), 'DIO2': (2, 5), 'DIO3': (3, 6), 'DIO4': (4, 7), 'DIO5': (13, 0), 'DIO6': (14, 1),
    'DIO7': (15, 2), 'DIO8': (16, 3), 'EOI': (5, 8), 'DAV': (6, 9), 'NRFD': (7, 10), 'NDAC': (8, 11),
    'IFC': (9, 12), 'REN': (17, 13), 'ATN': (11, 14), 'SRQ': (10, 15),
}
PAIRS = [p for p in PAIRS if p[0].startswith(('USB', 'SWD', 'UART', 'crystal'))]
for line, (contact, gp) in _LINES.items():
    PAIRS.append(('%s contact %d -> 100R -> GPIO%d' % (line, contact, gp), ('J2', str(contact)),
                  ('U1', r'^GPIO%d_%d$' % (gp, _RP_PIN[gp])), ('U1', r'^(?!GPIO%d_)' % gp)))
