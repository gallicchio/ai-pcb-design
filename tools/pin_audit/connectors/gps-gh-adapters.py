#!/usr/bin/env python3
"""Check 3 (connectors against their drawings) for gps-gh-adapters rev A: GPS_10to8 and GPS_AnyToAny.

    python3 gps-gh-adapters.py > gps-gh-adapters.out

Neither board carries a GPS module: each is JST-GH side-entry headers (and, on the AnyToAny, a 2x10 header), so the
check is each header against JST's GH drawing, the JUSHUO second source against its own drawing, and the silkscreen
names against the pads.  Per header:
  * circuit 1's place: JST's GH side-entry layout (eGH p. 2, right-hand pattern: contacts above the solder tabs,
    seen from the component side) has circuit 1 at the LEFT, which is also the front view's (eGH p. 3: looking into
    the opening, board below, "No. 1 circuit" at the left).  Computed from the placed pads: contact row vs tabs.
  * the opening: from the contact row toward the tabs (JST's layout: the tabs are at the opening), and the board
    edge it meets;
  * the pin names: the Pixhawk standard DS-009 pinouts (10-pin: 1 +5V, 2 TX, 3 RX, 4 SCL, 5 SDA, 6 SAFETY SW,
    7 SAFETY LED, 8 3V3, 9 BUZZER-, 10 GND; 6-pin: 1-5 the same, 6 GND) and the Cube carrier's GPS1 (8-pin: 1-7 the
    same, 8 GND), read off each pad's net;
  * the silkscreen: the front's short name and the back's "k NAME" sit on pad k's line.
Sources: gps-gh-adapters/datasheets/JST_GH_eGH_p2_land_pattern_zoom.png, JST_GH_eGH_p3_header_pin1_crop.png,
JST_GH_eGH_p3_housing_pin1_crop.png; JUSHUO_GH125-S08DCA-00_C2886771.pdf p. 9 (drawn; no contact numbers anywhere in
it); PZ254V-12-20P_C492427.pdf; DS-009_Pixhawk_Connector_Standard.pdf (txt lines 124-172).
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _pcbs7_lib as L

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'gps-gh-adapters', 'hardware')
P10 = {1: '+5V', 2: 'TX_FC_TO_GPS', 3: 'RX_GPS_TO_FC', 4: 'I2C_SCL', 5: 'I2C_SDA', 6: 'SAFETY_SW', 7: 'SAFETY_LED',
       8: 'VDD_3V3', 9: 'BUZZER', 10: 'GND'}
P8 = {1: '+5V', 2: 'TX_FC_TO_GPS', 3: 'RX_GPS_TO_FC', 4: 'I2C_SCL', 5: 'I2C_SDA', 6: 'SAFETY_SW', 7: 'SAFETY_LED',
      8: 'GND'}
P6 = {1: '+5V', 2: 'TX_FC_TO_GPS', 3: 'RX_GPS_TO_FC', 4: 'I2C_SCL', 5: 'I2C_SDA', 6: 'GND'}
FRONT = {'+5V': '5V', 'TX_FC_TO_GPS': 'FC TX', 'RX_GPS_TO_FC': 'FC RX', 'I2C_SCL': 'SCL', 'I2C_SDA': 'SDA',
         'SAFETY_SW': 'SW', 'SAFETY_LED': 'LED', 'VDD_3V3': '3V3', 'BUZZER': 'BZ-', 'GND': 'GND'}


def net_ok(net, want):
    n = (net or '')
    if want == 'BUZZER':
        return 'BUZZER' in n
    return n == want or n.endswith('/' + want)


def gh(rep, b, T, ref, table):
    f = b.fp(ref)
    rep.say(L.describe(f))
    rep.say('   part: %s %s' % (f.props.get('MPN'), f.props.get('LCSC')))
    sig = [p for p in f.pads if p.num.isdigit()]
    mp = [p for p in f.pads if p.num == 'MP']
    cs, cm = L.centroid(sig), L.centroid(mp)
    up = L.unit((cs[0] - cm[0], cs[1] - cm[1]))          # toward the contact row: the back of the header
    r = L.right_of(up)
    order = [p.num for p in sorted(sig, key=lambda p: (p.xy[0] - cs[0]) * r[0] + (p.xy[1] - cs[1]) * r[1])]
    rep.say('   JST\'s layout view (contacts above the tabs, component side): left to right %s' % ' '.join(order))
    rep.check(order[0] == '1', '%s circuit 1 at the left, as JST\'s GH side-entry layout and front view' % ref,
              'leftmost %s' % order[0])
    mouth = (-up[0], -up[1])
    line, e, fr = L.opening_report(b, f, cs, mouth)
    rep.say('   ' + line)
    rep.check(e is not None and fr is not None and fr >= e - 1.0,
              '%s opening faces a board edge and the housing reaches it' % ref)
    bad = [k for k, w in table.items() if not net_ok(f.pad(k).net, w)]
    rep.check(not bad, '%s pin k carries the standard\'s signal k' % ref,
              ', '.join('%d %s (want %s)' % (k, f.pad(k).net, table[k]) for k in bad) if bad else
              ' '.join('%d %s' % (k, table[k]) for k in sorted(table)))
    # silkscreen on pad k's line
    axis = r
    def along(x, y):
        return (x - cs[0]) * axis[0] + (y - cs[1]) * axis[1]
    badl = []
    for k, w in table.items():
        p = f.pad(k)
        a = along(*p.xy)
        fr_lab = [t for t in T if t[3] == 'F.SilkS' and abs(along(t[1], t[2]) - a) < 0.3 and
                  math.hypot(t[1] - p.xy[0], t[2] - p.xy[1]) < 6 and t[0].strip() == FRONT[w]]
        bk_lab = [t for t in T if t[3] == 'B.SilkS' and abs(along(t[1], t[2]) - a) < 0.3 and
                  math.hypot(t[1] - p.xy[0], t[2] - p.xy[1]) < 6 and re.match(r'^%d ' % k, t[0])]
        if not fr_lab or not bk_lab:
            badl.append('%d (front %s, back %s)' % (k, bool(fr_lab), bool(bk_lab)))
    rep.check(not badl, '%s silkscreen: front name and back "k NAME" on each pad\'s line' % ref,
              ', '.join(badl) if badl else 'all %d pins' % len(table))


def header_2x10(rep, b, T, ref):
    f = b.fp(ref)
    rep.say(L.describe(f))
    odd = [p for p in f.pads if int(p.num) % 2 == 1]
    even = [p for p in f.pads if int(p.num) % 2 == 0]
    rep.check(all(p.net == 'GND' for p in odd) and f.pad('20').net == 'GND', '%s every odd pin and pin 20 GND' % ref)
    want = {2: '5V', 4: 'TX', 6: 'RX', 8: 'SCL', 10: 'SDA', 12: 'SW', 14: 'LED', 16: '3V3', 18: 'BZ-', 20: 'GND'}
    netw = {2: '+5V', 4: 'TX_FC_TO_GPS', 6: 'RX_GPS_TO_FC', 8: 'I2C_SCL', 10: 'I2C_SDA', 12: 'SAFETY_SW',
            14: 'SAFETY_LED', 16: 'VDD_3V3', 18: 'BUZZER', 20: 'GND'}
    bad = []
    for k, lab in want.items():
        p = f.pad(k)
        if not net_ok(p.net, netw[k]):
            bad.append('pin %d net %s' % (k, p.net))
        near = [t for t in T if t[3] == 'F.SilkS' and t[0].strip() == lab and abs(t[1] - p.xy[0]) < 0.3
                and 0 < p.xy[1] - t[2] < 3.0]
        if not near:
            bad.append('pin %d label %s not over it' % (k, lab))
    gl = [t for t in T if t[3] == 'F.SilkS' and t[0] == 'GND' and any(abs(t[1] - p.xy[0]) < 0.3 and 0 < t[2] - p.xy[1]
                                                                    < 3.0 for p in odd)]
    rep.check(not bad and len(gl) == 10, '%s silkscreen: each even pin\'s name above it, GND under each odd pin' % ref,
              '; '.join(bad) if bad else '%d GND labels under the odd row' % len(gl))
    rep.say('   (a vertical 2.54 mm header: what plugs on is loose jumpers or a USB-serial lead, by these names; '
            'no keyed cable is specified)')


def main():
    total = 0
    for name, ports in (('GPS_10to8', {'J1': P10, 'J2': P8}),
                        ('GPS_AnyToAny', {'J1': P10, 'J4': P10, 'J2': P8, 'J5': P8, 'J3': P6, 'J6': P6})):
        path = os.path.join(ROOT, name, name + '.kicad_pcb')
        b = L.Board(path)
        T = L.texts(b)
        rep = L.Report('%s (%s)' % (name, path))
        rep.say('board outline %s' % (b.edge_bbox(),))
        L.selfcheck_line(rep, b, name)
        for ref, table in ports.items():
            rep.say('\n-- %s' % ref)
            gh(rep, b, T, ref, table)
        if name == 'GPS_AnyToAny':
            rep.say('\n-- J7')
            header_2x10(rep, b, T, 'J7')
        others = [f.ref for f in b.fps if f.ref[0] in 'JP' and f.ref not in ports and f.ref != 'J7']
        rep.check(not others, '%s: no other connector' % name, ', '.join(others))
        total += rep.done()
    print('\nTOTAL FAIL %d' % total)


if __name__ == '__main__':
    main()
