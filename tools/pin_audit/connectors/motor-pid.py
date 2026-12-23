#!/usr/bin/env python3
"""Check 3 (connectors against their drawings) for motor-pid rev A (the LAoE Lab 10L motorized-fader loop).

    python3 motor-pid.py > motor-pid.out

Connectors: three BNCs (SAMZO BNC-KYWE-295-W4-N) and three KEFA KF301-5.0-3P blocks: J6 the +-15 V supply,
J4 the fader's motor and shield, J5 the fader's track (+, wiper, -).  No barrel jack, JST, battery or header for a
module: the bought motorized fader (Bourns PSM/PSP) is wired to J4/J5's screws by hand.
Sources: motor-pid/datasheets/BNC-KYWE-295-W4-N_C41416668.pdf, KF301-5.0-3P_C474882.pdf.
Renders read: scratch conn_pcbs/views/sheet_motor.png.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _pcbs7_lib as L
PCB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'motor-pid', 'hardware', 'motorpid.kicad_pcb')
b = L.Board(PCB)
rep = L.Report('motor-pid (%s)' % PCB)
rep.say('board outline %s' % (b.edge_bbox(),))
L.selfcheck_line(rep, b, 'motorpid')
for ref, sig in (('J1', 'TARGET'), ('J2', 'J2-In'), ('J3', 'J3-In')):
    rep.say('\n-- %s BNC' % ref)
    L.bnc_kywe(rep, b, ref, sig)
rep.say('\n-- terminal blocks')
L.kf301(rep, b, 'J6', {'1': '+15V', '2': 'GND', '3': '-15V'}, [('+15', '1'), ('-15', '3')])
L.kf301(rep, b, 'J4', {'1': 'DRIVE', '2': 'GND', '3': 'GND'}, [('MOTOR', '1'), ('GND', '2'), ('shield', '3')])
L.kf301(rep, b, 'J5', {'1': 'POT+', '2': 'POSITION', '3': 'POT-'}, [('+', '1'), ('wiper', '2'), ('-', '3')])
rep.say('\n-- also: the slide switches (not connectors, but their pins are placement-sensitive)')
L.msk12c02(rep, b, [f.ref for f in b.fps if 'MSK12C02' in f.lib])
others = [f.ref for f in b.fps if f.ref[0] in 'JP' and f.ref not in ('J1', 'J2', 'J3', 'J4', 'J5', 'J6')]
rep.check(not others, 'no other connector', ', '.join(others))
print('\nTOTAL FAIL %d' % rep.done())
