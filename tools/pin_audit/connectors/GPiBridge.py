#!/usr/bin/env python3
"""Check 3 (connectors against their drawings) for GPiBridge and GPiBridge Lite, rev A, from the placed pads.

    python3 GPiBridge.py > GPiBridge.out

What it checks, per board:
  * the pad transform itself (track ends inside rotated and bottom-side pads);
  * J2, the IEEE-488 plug on the back: the contact grid against NorComp's drawing, the D on the silkscreen, and
    contact 1's place as seen looking at the plug's mating face (from below the board), against the receptacle
    figure (contact 1 at the upper right with the D's wide side up), mirrored for the mating face; each contact's
    net against IEEE 488.1's contact assignment; and the same four contacts against UsbGpib V2, a board built in
    quantity (its .kicad_pcb fetched from GitHub into the scratch area);
  * J1, the USB-C receptacle: its pads' order against HRO's recommended layout (component side, opening down), the
    D+/D- and CC pins, and which edge its opening faces;
  * J3/J4, the Raspberry Pi 3-pin debug connectors (JST SH BM03B-SRSS-TB): circuit 1's place against JST's layout
    (circuit 1 at the right with the contacts above the tabs, seen from the component side) and the pinout against
    the Raspberry Pi debug connector specification (1 SC/RX, 2 GND, 3 SD/TX);
  * that no 40-pin Raspberry Pi header is on either board.
Sources (all rendered and read for this check):
  GPiBridge/datasheets/drawings/norcomp_111_male_dip-1.png (NorComp 111-YYY-113L001, sheet 1)
  GPiBridge/datasheets/drawings/hro_typec-1.png (HRO TYPE-C-31-M-12, "RECOMMEND P.C.B LAYOUT(COMPONENT SIDE)")
  GPiBridge/datasheets/debug-connector-specification.pdf p. 1 (pinout table), p. 2 (straight-through cable)
  scratch conn_pcbs/dl/eSH_rapid.pdf p. 3 and GPiBridge/datasheets/BM03B-SRSS-TB_C160389.pdf p. 1 (JST SH)
  scratch conn_pcbs/dl/ls335/m.pdf (Lake Shore Model 335 manual, p. 138, Figure 8-7: the IEEE-488 receptacle "as
    viewed from the Model 335 rear panel": D wide side up, 12 ... 1 left to right on top, 24 ... 13 below)
  scratch conn_pcbs/dl/ieee448.svg (Wikimedia Commons File:IEEE-448.svg, "Female IEEE 488 connector": the same)
  scratch conn_pcbs/dl/gpib140b.pdf p. 25 (NI GPIB-140B User Manual, Figure 13, contact assignments)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _pcbs7_lib as L

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'GPiBridge', 'hardware')
# Files fetched for the comparison (not kept in any repository): set PIN_AUDIT_SCRATCH to where they are.
SCRATCH = os.environ.get('PIN_AUDIT_SCRATCH', 'scratch/conn_pcbs')
USBGPIB = os.path.join(SCRATCH, 'dl/usbgpib/xyp-gpib.kicad_pcb')

# IEEE 488.1 contact assignment (NI GPIB-140B manual, Figure 13; Wikipedia's table agrees)
IEEE488 = {1: 'DIO1', 2: 'DIO2', 3: 'DIO3', 4: 'DIO4', 5: 'EOI', 6: 'DAV', 7: 'NRFD', 8: 'NDAC', 9: 'IFC',
           10: 'SRQ', 11: 'ATN', 12: 'SHIELD', 13: 'DIO5', 14: 'DIO6', 15: 'DIO7', 16: 'DIO8', 17: 'REN',
           18: 'GND', 19: 'GND', 20: 'GND', 21: 'GND', 22: 'GND', 23: 'GND', 24: 'GND'}
# HRO TYPE-C-31-M-12 recommended layout, component side, opening toward the bottom of the page, left to right
HRO_ORDER = [('A1', 'B12'), ('A4', 'B9'), ('B8',), ('A5',), ('B7',), ('A6',), ('A7',), ('B6',), ('A8',), ('B5',),
             ('A9', 'B4'), ('A12', 'B1')]
RPI_DEBUG = {'SWD': {'1': 'SWCLK', '2': 'GND', '3': 'SWDIO'}, 'UART': {'1': 'RX', '2': 'GND', '3': 'TX'}}


def net_is(net, name):
    n = (net or '').upper()
    if name in ('GND', 'SHIELD'):
        return n == 'GND' or n.endswith('/GND')
    return n.endswith('-' + name + ')') or n.endswith('/' + name) or n == name


def gpib_plug(rep, b, name):
    f = b.fp('J2')
    rep.say(L.describe(f))
    rep.check(f.layer == 'B.Cu', '%s J2 is on the back, so its mating face points down, away from the board' % name)
    P = {int(p.num): p for p in f.pads if p.num.isdigit()}
    rep.check(sorted(P) == list(range(1, 25)), '%s J2 has contacts 1-24' % name)
    # the grid: NorComp's recommended layout, 2.16 mm pitch, rows 4.29 mm apart
    pitch = [math.hypot(P[k + 1].xy[0] - P[k].xy[0], P[k + 1].xy[1] - P[k].xy[1]) for k in list(range(1, 12)) +
             list(range(13, 24))]
    rows = [math.hypot(P[k + 12].xy[0] - P[k].xy[0], P[k + 12].xy[1] - P[k].xy[1]) for k in range(1, 13)]
    rep.check(all(abs(x - 2.16) < 0.005 for x in pitch), '%s J2 pitch 2.16 mm (NorComp sheet 1)' % name,
              '%.3f-%.3f' % (min(pitch), max(pitch)))
    rep.check(all(abs(x - 4.29) < 0.005 for x in rows), '%s J2 rows 4.29 mm apart, contact k over k+12' % name,
              '%.3f-%.3f' % (min(rows), max(rows)))
    # rows: along the board's x, the row of 1-12 at smaller y?
    row1 = L.centroid([P[k] for k in range(1, 13)]); row2 = L.centroid([P[k] for k in range(13, 25)])
    up = L.unit((row1[0] - row2[0], row1[1] - row2[1]))       # from the 13-24 row toward the 1-12 row
    rep.say('  row 1-12 lies %s of row 13-24 (top view)' % L.compass(*up))
    # the D on the back silkscreen: which row is its wide side on?
    sil = f.graphics.get('B.SilkS', [])
    proj = [((q[0] - row2[0]) * up[0] + (q[1] - row2[1]) * up[1], q) for q in sil]
    across = (-up[1], up[0])
    lo, hi = min(p for p, q in proj), max(p for p, q in proj)
    def width(at):
        xs = [(q[0] * across[0] + q[1] * across[1]) for p, q in proj if abs(p - at) < 0.6]
        return max(xs) - min(xs) if xs else 0
    w_up, w_dn = width(hi), width(lo)
    rep.check(w_up > w_dn + 1.0, '%s J2 silkscreen D: its wide side is on the 1-12 row' % name,
              'D width %.2f mm at the 1-12 side, %.2f mm at the 13-24 side' % (w_up, w_dn))
    # the mating face, seen from below the board (the view of a person looking at the plug's face), D wide side up:
    # seen from below, the board's x is mirrored.  Place 'up' = toward row 1-12.
    def face(p):
        # top-view vector from the grid centre, then mirror for the view from below
        c = L.centroid(list(P.values()))
        v = (p.xy[0] - c[0], p.xy[1] - c[1])
        # in the view from below, keep 'up' as up; the right-hand direction of a top view flips sign
        r_top = L.right_of(up)                     # viewer's right, seen from the top with row 1-12 up
        r_below = (-r_top[0], -r_top[1])
        return (v[0] * r_below[0] + v[1] * r_below[1], v[0] * up[0] + v[1] * up[1])
    corners = {k: face(P[k]) for k in (1, 12, 13, 24)}
    where = {k: ('upper' if corners[k][1] > 0 else 'lower') + ' ' + ('right' if corners[k][0] > 0 else 'left')
             for k in corners}
    rep.say('  mating face, seen from below with the D wide side up: ' +
            ', '.join('contact %d %s' % (k, where[k]) for k in (1, 12, 13, 24)))
    # the receptacle (Lake Shore 335 Figure 8-7, seen from the rear panel; Wikipedia's female figure agrees):
    # 1 upper right, 12 upper left, 13 lower right, 24 lower left, wide side up.  The plug's own face is its mirror
    # image, since the two faces meet face to face.
    want = {1: 'upper left', 12: 'upper right', 13: 'lower left', 24: 'lower right'}
    rep.check(where == want, '%s J2 mating face: contact 1 upper left, wide side up (mirror of the receptacle figure: '
              'contact 1 upper right)' % name, str(where))
    bad = [k for k in range(1, 25) if not net_is(P[k].net, IEEE488[k])]
    rep.check(not bad, '%s J2 every contact carries its IEEE 488.1 signal' % name,
              'mismatches: ' + ', '.join('%d %s (want %s)' % (k, P[k].net, IEEE488[k]) for k in bad) if bad else
              '1-4 DIO1-4, 5 EOI, 6 DAV, 7 NRFD, 8 NDAC, 9 IFC, 10 SRQ, 11 ATN, 12 shield GND, 13-16 DIO5-8, 17 REN, '
              '18-24 GND')
    return P


def usbgpib_compare(rep, P, name):
    if not os.path.exists(USBGPIB):
        rep.say('  (UsbGpib V2 board not in the scratch area: comparison skipped)')
        return
    u = L.Board(USBGPIB)
    g = u.fp('GPIB1')
    def find(sig):
        return [p for p in g.pads if (p.net or '').endswith('/' + sig)][0].xy
    ref = {s: find(s) for s in ('DIO1', 'ATN', 'DIO5', 'REN')}
    ours = {'DIO1': P[1].xy, 'ATN': P[11].xy, 'DIO5': P[13].xy, 'REN': P[17].xy}
    ok = True
    for s in ('ATN', 'DIO5', 'REN'):
        d1 = (ours[s][0] - ours['DIO1'][0], ours[s][1] - ours['DIO1'][1])
        d2 = (ref[s][0] - ref['DIO1'][0], ref[s][1] - ref['DIO1'][1])
        rep.say('  %-5s from DIO1: ours (%.3f, %.3f), UsbGpib V2 (%.3f, %.3f)' % (s, d1[0], d1[1], d2[0], d2[1]))
        ok &= abs(d1[0] - d2[0]) < 0.01 and abs(d1[1] - d2[1]) < 0.01
    rep.check(ok and g.layer == 'B.Cu', '%s J2 matches UsbGpib V2 (plug on the back there too, %s rot %g), '
              'contact for contact' % (name, g.layer, g.at[2]))


def usb_c(rep, b, name, ref='J1'):
    f = b.fp(ref)
    rep.say(L.describe(f))
    sig = [p for p in f.pads if p.kind == 'smd']
    rear = L.centroid(sig)
    X, Y, _ = f.at
    mouth = L.unit((X - rear[0], Y - rear[1]))       # HRO: the contact row is at the back, the opening in front
    # order across, seen from the component side with the opening toward the bottom of the page: left to right is
    # the viewer's left/right when the opening points at them, i.e. the right-hand side of a viewer facing -mouth...
    # In the layout drawing the opening is down the page, so 'right' on the page is right_of(up) with up = -mouth.
    up = (-mouth[0], -mouth[1])
    r = L.right_of(up)
    order = sorted(sig, key=lambda p: (p.xy[0] - X) * r[0] + (p.xy[1] - Y) * r[1])
    groups = []
    for p in order:
        if groups and abs(((p.xy[0] - groups[-1][0].xy[0]) * r[0] + (p.xy[1] - groups[-1][0].xy[1]) * r[1])) < 0.05:
            groups[-1].append(p)
        else:
            groups.append([p])
    got = [tuple(sorted(q.num for q in g)) for g in groups]
    want = [tuple(sorted(g)) for g in HRO_ORDER]
    rep.check(got == want, '%s %s USB-C pads in HRO\'s layout order, left to right with the opening down' % (name, ref),
              ' '.join('/'.join(g) for g in got))
    line, e, fr = L.opening_report(b, f, (X, Y), mouth)
    rep.say('  ' + line)
    rep.check(e is not None and e < 6.0, '%s %s opening faces the nearest board edge' % (name, ref))
    nets = {p.num: p.net for p in f.pads}
    rep.check(nets.get('A6') == nets.get('B6') and nets.get('A7') == nets.get('B7') and nets.get('A6') != nets.get('A7'),
              '%s %s D+ on A6 and B6, D- on A7 and B7 (either plug orientation)' % (name, ref),
              'A6/B6 %s, A7/B7 %s' % (nets.get('A6'), nets.get('A7')))
    rep.check(nets.get('A5') != nets.get('B5'), '%s %s CC1 and CC2 are separate nets (each its own Rd)' % (name, ref),
              '%s, %s' % (nets.get('A5'), nets.get('B5')))


def jst_sh_vertical(rep, b, name, ref, kind):
    f = b.fp(ref)
    rep.say(L.describe(f))
    sig = [p for p in f.pads if p.num.isdigit()]
    mp = [p for p in f.pads if p.num == 'MP']
    up = L.unit((L.centroid(sig)[0] - L.centroid(mp)[0], L.centroid(sig)[1] - L.centroid(mp)[1]))
    r = L.right_of(up)
    c = L.centroid(sig)
    order = [p.num for p in sorted(sig, key=lambda p: (p.xy[0] - c[0]) * r[0] + (p.xy[1] - c[1]) * r[1])]
    rep.say('  JST\'s view (component side, contacts above the solder tabs): left to right %s' % ' '.join(order))
    rep.check(order[-1] == '1', '%s %s circuit 1 at the right, as JST\'s SH top-entry layout' % (name, ref),
              'rightmost %s' % order[-1])
    spec = RPI_DEBUG[kind]
    bad = []
    for p in sig:
        w = spec[p.num]
        if not (w == 'GND' and p.net == 'GND') and not (p.net or '').upper().endswith('-' + w + ')'):
            bad.append('%s=%s (want %s)' % (p.num, p.net, w))
    rep.check(not bad, '%s %s %s pinout per the Raspberry Pi debug connector specification' % (name, ref, kind),
              ', '.join(bad) if bad else ' '.join('%s %s' % (k, v) for k, v in sorted(spec.items())))


def main():
    total = 0
    for name in ('GPiBridge', 'GPiBridgeLite'):
        b = L.Board(os.path.join(ROOT, name + '.kicad_pcb'))
        rep = L.Report('%s (%s)' % (name, os.path.join(ROOT, name + '.kicad_pcb')))
        rep.say('board outline %s' % (b.edge_bbox(),))
        L.selfcheck_line(rep, b, name)
        rep.say('\n-- J2, IEEE-488 plug')
        P = gpib_plug(rep, b, name)
        usbgpib_compare(rep, P, name)
        rep.say('\n-- J1, USB-C')
        usb_c(rep, b, name)
        rep.say('\n-- J3, J4: Raspberry Pi debug connectors')
        jst_sh_vertical(rep, b, name, 'J3', 'SWD')
        jst_sh_vertical(rep, b, name, 'J4', 'UART')
        rep.say('\n-- anything else')
        big = [f for f in b.fps if f.ref[0] in 'JP' and (len([p for p in f.pads if p.num]) >= 40
               or 'PinHeader_2x20' in f.lib or 'PinSocket_2x20' in f.lib)]
        rep.check(not big, '%s carries no 40-pin Raspberry Pi header or socket (nothing to mate with a Pi)' % name,
                  ', '.join(f.ref + ' ' + f.lib for f in big) if big else 'none: the board meets the host by USB-C only')
        for h in ('H1', 'H2'):
            f = b.fp(h)
            rep.say('  %s %s at (%.2f, %.2f), drill %.2f: the housing\'s screw, no standard to meet' % (
                h, f.value, f.at[0], f.at[1], f.pads[0].drill))
        total += rep.done()
    print('\nTOTAL FAIL %d' % total)


if __name__ == '__main__':
    main()
