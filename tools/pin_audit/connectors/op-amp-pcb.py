#!/usr/bin/env python3
"""Check 3 (connectors against their drawings) for op-amp-pcb rev A (the LAoE Lab 5L discrete op-amp).

    python3 op-amp-pcb.py > op-amp-pcb.out

Connectors: three BNCs (SAMZO BNC-KYWE-295-W4-N) and four KEFA KF301-5.0 terminal blocks.  No barrel jack, JST,
battery or header for a bought module: power comes from a bench supply on J6's screws.  Per part: the pins against
the drawing, which edge the opening faces, the nets, and the silkscreen word beside each screw (this board's
silkscreen is its schematic, so some names belong to a pad by a drawn line rather than by position).
Sources: op-amp-pcb/datasheets/BNC-KYWE-295-W4.pdf, KF301-5.0-2P_C474881.pdf, KF301-5.0-3P_C474882.pdf.
Renders read: scratch conn_pcbs/views/sheet_opamp.png.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _pcbs7_lib as L
PCB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'op-amp-pcb', 'hardware', 'opamp.kicad_pcb')
b = L.Board(PCB)
rep = L.Report('op-amp-pcb (%s)' % PCB)
rep.say('board outline %s' % (b.edge_bbox(),))
L.selfcheck_line(rep, b, 'opamp')
for ref, sig in (('J1', 'IN-'), ('J2', 'IN+'), ('J3', 'OUT')):
    rep.say('\n-- %s BNC' % ref)
    L.bnc_kywe(rep, b, ref, sig)
rep.say('\n-- terminal blocks')
L.kf301(rep, b, 'J6', {'1': '+15V', '2': 'GND', '3': '-15V'}, [('+15V', '1'), ('GND', '2', 'line'), ('-15V', '3')])
L.kf301(rep, b, 'J7', {'1': 'OUT', '2': 'GND'}, [('OUT', '1')])
L.kf301(rep, b, 'J4', {'1': 'IN-', '2': 'GND'}, [('IN-', '1'), ('GND', '2')])
L.kf301(rep, b, 'J5', {'1': 'IN+', '2': 'GND'}, [('IN+', '1'), ('GND', '2')])
others = [f.ref for f in b.fps if f.ref[0] in 'JP' and f.ref not in ('J1', 'J2', 'J3', 'J4', 'J5', 'J6', 'J7')]
rep.check(not others, 'no other connector', ', '.join(others))
print('\nTOTAL FAIL %d' % rep.done())
