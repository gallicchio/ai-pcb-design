#!/usr/bin/env python3
"""pmod_rework_options.py: can the as-built, non-standard Pmod parts be made standard without new boards?

    python3 pmod_rework_options.py          # writes the table to stdout (kept as pmod_rework_options.out)

Jason (2026-11-16): "If I were to solder the PMOD 90 degree header on the bottom side rather than the top side, would
that work with standard PMODs? ... Is there a way to solder these on the bottom of both the ECP5 board and the PMOD
boards? Or to solder some Frankenstein chain of long double-row pins and double-row sockets to turn the as-built PMOD
PCBs and as-built ECP5 board into a standard PMOD configuration?"

The model, from positions only:
* A contact is (s, z):
  * s is its place along the edge, 0..5 from north to south;
  * z is its height above the board it is soldered to: +2 for the row farther from the board, +1 for the row
    nearer it.
  * A right-angle part's far row has its legs in the hole column farther from the edge, whichever side the part is
    soldered on. So moving a through-hole part to the bottom side keeps every contact's s and net and negates z.
* The host is ECP5-2ADC-2DAC rev A's J303, read from the board file. Its pads' nets are Pmod pin k on pad 2k-1 and
  pin k+6 on pad 2k (REVB 14). Its far (upper) row is the odd column.
* The spec module is the Pmod spec's figure 2: far row pins 1..6 from north to south, near row 7..12. It mates a
  figure-5 host upright.
* The AMOD/RF-MOD rev A plugs mate J303 pin for pin, both upright (connector check, 2026-11-16). So their contact
  functions are J303's.
* Turning a part over, about the insertion axis, maps (s, z) to (5 - s, -z). The two boards then sit at whatever
  height makes the rows meet.
* A straight-through extender (long double-row pins, a socket on pins, a pin-for-pin cable) carries (s, z) to (s, z).
  Upright, it is invisible. Turned over, it acts exactly like turning the part after it.
* A crossed adapter carries (s, row) to (5 - s, row).
"""
import math
import os
import re

PCB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 
                   'ECP5-2ADC-2DAC', 'ECP5-2ADC-2DAC.kicad_pcb')
FUNC = {1: 'IO1', 2: 'IO2', 3: 'IO3', 4: 'IO4', 5: 'GND', 6: 'VCC', 7: 'IO5', 8: 'IO6', 9: 'IO7', 10: 'IO8', 11: 'GND', 12: 'VCC'}


def j303():
    """{(s, z): Pmod function} of J303 soldered on the top, from the placed pads."""
    t = open(PCB).read()
    for m in re.finditer(r'\n\t\(footprint "([^"]+)"', t):
        st = m.start(); en = t.find('\n\t(footprint ', st + 5); seg = t[st:en]
        if '"Reference" "J303"' not in seg:
            continue
        at = re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', seg)
        x0, y0, rot = float(at.group(1)), float(at.group(2)), float(at.group(3) or 0)
        a = math.radians(-rot)
        pads = []
        for p in re.finditer(r'\(pad "(\d+)" \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+)', seg):
            px, py = float(p.group(2)), float(p.group(3))
            pads.append((int(p.group(1)), x0 + px * math.cos(a) - py * math.sin(a), y0 + px * math.sin(a) + py * math.cos(a)))
        # the opening is toward the body: local -x in KiCad's horizontal socket (F.Fab x from -12.57 to 0)
        ox = -math.cos(a)                          # global x component of the opening direction
        assert abs(abs(ox) - 1) < 1e-6, 'J303 is not facing east or west'
        cols = sorted({round(x, 2) for _, x, _ in pads})
        far_col = min(cols, key=lambda c: c * ox)    # the column farther from the opening
        ys = sorted({round(y, 2) for _, _, y in pads})
        out = {}
        for n, x, y in pads:
            s = ys.index(round(y, 2))               # 0 = north (KiCad y grows south)
            far = round(x, 2) == far_col
            pin = (n + 1) // 2 if n % 2 else n // 2 + 6      # the netlist: pin k on pad 2k-1, k+6 on pad 2k
            out[(s, 2 if far else 1)] = FUNC[pin]
        return out, rot, 'east' if ox > 0 else 'west'
    raise SystemExit('J303 not found')


def spec_module():
    return {(s, 2): FUNC[s + 1] for s in range(6)} | {(s, 1): FUNC[s + 7] for s in range(6)}


def bottom(part):
    return {(s, -z): f for (s, z), f in part.items()}


def turned(part):
    return {(5 - s, -z): f for (s, z), f in part.items()}


def crossed(part):
    return {(5 - s, z): f for (s, z), f in part.items()}


def mate(host, plug):
    """Slide the plug's board up or down until its two rows meet the host's two rows; list who meets whom."""
    hz, pz = sorted({z for _, z in host}), sorted({z for _, z in plug})
    dz = hz[0] - pz[0]
    assert [z + dz for z in pz] == hz
    return [(host[(s, z)], plug[(s, z - dz)]) for (s, z) in sorted(host)]


def verdict(pairs):
    bad = [(h, p) for h, p in pairs if h != p]
    power = [(h, p) for h, p in bad if h in ('VCC', 'GND') or p in ('VCC', 'GND')]
    if not bad:
        return 'pin for pin'
    if not power:
        swap = all(int(h[2]) == (int(p[2]) + 3) % 8 + 1 for h, p in bad)
        return 'power right; IO1-4 meet IO5-8 (swap pmod[0..3] with pmod[4..7] in the .lpf)' if swap else 'power right; IOs permuted'
    return 'WRONG: %d of 12 contacts, %s' % (len(bad), ', '.join('host %s meets module %s' % hp for hp in power[:4]) + ('...' if len(power) > 4 else ''))


def main():
    host_top, rot, face = j303()
    print('J303 as placed: rotation %g, opening %s; far (upper) row north to south: %s; near row: %s' % (
        rot, face, ' '.join(host_top[(s, 2)] for s in range(6)), ' '.join(host_top[(s, 1)] for s in range(6))))
    spec_host = {(s, 2): FUNC[s + 1] for s in range(6)} | {(s, 1): FUNC[s + 7] for s in range(6)}   # figure 5
    assert mate(spec_host, spec_module()) == [(f, f) for _, f in sorted(spec_host.items())]           # the model's own check
    amod_top = dict(host_top)                         # mates J303 pin for pin, both upright
    hosts = [('ECP5 rev A, socket on top (as built)', host_top), ('ECP5 rev A, socket moved to the bottom', bottom(host_top)),
             ('a standard host (figure 5)', spec_host)]
    plugs = [('standard Pmod module', spec_module()), ('AMOD/RF-MOD rev A plug on top (as built)', amod_top),
             ('AMOD/RF-MOD rev A plug moved to the bottom', bottom(amod_top))]
    print('\n%-42s %-42s %-12s %s' % ('host', 'plug', 'plug is', 'result'))
    for hn, h in hosts:
        for pn, p in plugs:
            for on, o in (('upright', p), ('turned over', turned(p))):
                print('%-42s %-42s %-12s %s' % (hn, pn, on, verdict(mate(h, o))))
    print('\nThrough adapters, ECP5 rev A as built (socket on top), standard module upright after the adapter:')
    for an, fn in (('straight extender, upright', lambda m: m), ('straight extender, turned over', turned),
                   ('crossed adapter (s -> 5 - s, rows kept)', crossed)):
        print('  %-44s %s' % (an, verdict(mate(host_top, fn(spec_module())))))
    print('  (any chain of straight-through parts is one of the first two: each part upright or turned over, and two turns cancel)')
    print('\nThrough the crossed adapter, a standard host and an AMOD rev A plug upright: %s' % verdict(mate(crossed(spec_host), amod_top)))


if __name__ == '__main__':
    main()
