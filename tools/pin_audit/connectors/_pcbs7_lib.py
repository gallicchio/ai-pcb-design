"""Helpers for check 3 (connectors against their drawings) on seven projects:
GPiBridge, gps-gh-adapters, OWLternatingCurrent, ai_unleashes_chaos, earth-nmr-pcb, motor-pid, op-amp-pcb.
Used only by connectors/<those projects>.py (not shared with the other agents' checkers).

What it does:
  * reads a KiCad 6+ .kicad_pcb (footprint ...) with the shared engine's s-expression reader;
  * places every pad on the board: board = at + rotate(local, -rot) in KiCad's y-down frame.  B.Cu footprints store
    already-mirrored local coordinates in KiCad 6+, so no extra mirror is applied;
  * self-checks that transform: every track end that lies on a pad of its own net must fall inside that pad, and
    on a B.Cu part too (selfcheck());
  * gives each footprint's body outline (F/B.Fab or courtyard) in board coordinates, so the opening of a
    right-angle part can be told from its body.
"""
import math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pin_audit import sexp  # noqa: E402


def _kids(node, key):
    return [x for x in node[1:] if isinstance(x, list) and x and x[0] == key]


def _kid(node, key):
    k = _kids(node, key)
    return k[0] if k else None


def xform(at, p):
    """footprint (X, Y, R) and a local point -> board point (KiCad: y down, R counter-clockwise on screen)."""
    X, Y, R = at
    c, s = math.cos(math.radians(R)), math.sin(math.radians(R))
    return (X + p[0] * c + p[1] * s, Y - p[0] * s + p[1] * c)


class Pad:
    def __init__(self, num, kind, shape, local, size, drill, net, layers, ang):
        self.num, self.kind, self.shape, self.local, self.size = num, kind, shape, local, size
        self.drill, self.net, self.layers, self.ang = drill, net, layers, ang
        self.xy = None

    def __repr__(self):
        return 'Pad(%s %s @%.3f,%.3f %s)' % (self.num, self.net, self.xy[0], self.xy[1], self.kind)


class Footprint:
    def __init__(self, node):
        self.lib = node[1]
        self.layer = field1(node, 'layer')
        at = _kid(node, 'at')
        self.at = (float(at[1]), float(at[2]), float(at[3]) if len(at) > 3 else 0.0)
        self.props = {x[1]: x[2] for x in _kids(node, 'property') if len(x) > 2}
        self.ref = self.props.get('Reference', '?')
        self.value = self.props.get('Value', '')
        self.descr = field1(node, 'descr') or ''
        self.pads = []
        for p in _kids(node, 'pad'):
            a = _kid(p, 'at')
            local = (float(a[1]), float(a[2]))
            ang = float(a[3]) if len(a) > 3 else 0.0
            sz = _kid(p, 'size')
            size = (float(sz[1]), float(sz[2])) if sz else (0, 0)
            dr = _kid(p, 'drill')
            drill = None
            if dr:
                nums = [v for v in dr[1:] if isinstance(v, str) and re.match(r'^-?[\d.]+$', v)]
                drill = float(nums[0]) if nums else None
            n = _kid(p, 'net')
            net = None
            if n:
                net = n[2] if len(n) > 2 else n[1]   # KiCad <= 9: (net 5 "name"); KiCad 10: (net "name")
            lay = _kid(p, 'layers')
            layers = lay[1:] if lay else []
            pad = Pad(p[1], p[2], p[3], local, size, drill, net, layers, ang)
            pad.xy = xform(self.at, local)
            self.pads.append(pad)
        # graphics, local -> board
        self.graphics = {}
        for kind in ('fp_line', 'fp_rect', 'fp_poly', 'fp_circle', 'fp_arc'):
            for g in _kids(node, kind):
                L = field1(g, 'layer')
                pts = []
                if kind in ('fp_line', 'fp_rect'):
                    s, e = _kid(g, 'start'), _kid(g, 'end')
                    s, e = (float(s[1]), float(s[2])), (float(e[1]), float(e[2]))
                    pts = [s, e] if kind == 'fp_line' else [s, (e[0], s[1]), e, (s[0], e[1])]
                elif kind == 'fp_poly':
                    pp = _kid(g, 'pts')
                    pts = [(float(x[1]), float(x[2])) for x in _kids(pp, 'xy')] if pp else []
                elif kind == 'fp_circle':
                    c, e = _kid(g, 'center'), _kid(g, 'end')
                    c, e = (float(c[1]), float(c[2])), (float(e[1]), float(e[2]))
                    r = math.hypot(e[0] - c[0], e[1] - c[1])
                    pts = [(c[0] + r * math.cos(t / 8 * 2 * math.pi), c[1] + r * math.sin(t / 8 * 2 * math.pi))
                           for t in range(8)]
                elif kind == 'fp_arc':
                    pts = [(float(x[1]), float(x[2])) for x in (_kid(g, 'start'), _kid(g, 'mid'), _kid(g, 'end')) if x]
                self.graphics.setdefault(L, []).extend(xform(self.at, p) for p in pts)

    def pad(self, num):
        ps = [p for p in self.pads if p.num == str(num)]
        return ps[0] if ps else None

    def padmap(self):
        """number -> list of pads (mounting tabs repeat numbers)"""
        d = {}
        for p in self.pads:
            d.setdefault(p.num, []).append(p)
        return d

    def bbox(self, layer_suffix):
        pts = []
        for L, v in self.graphics.items():
            if L and L.endswith(layer_suffix):
                pts += v
        if not pts:
            return None
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return (min(xs), min(ys), max(xs), max(ys))


def field1(node, key):
    k = _kid(node, key)
    return k[1] if k and len(k) > 1 else None


class Board:
    def __init__(self, path):
        self.path = path
        t = sexp(open(path, encoding='utf-8', errors='replace').read())
        self.tree = t
        self.fps = [Footprint(n) for n in _kids(t, 'footprint')]
        self.by_ref = {}
        for f in self.fps:
            self.by_ref.setdefault(f.ref, []).append(f)
        self.segments = []
        for s in _kids(t, 'segment'):
            st, en, nt, ly = _kid(s, 'start'), _kid(s, 'end'), _kid(s, 'net'), field1(s, 'layer')
            net = (nt[2] if len(nt) > 2 else nt[1]) if nt else None
            self.segments.append(((float(st[1]), float(st[2])), (float(en[1]), float(en[2])), net, ly))
        self.edges = []
        for kind in ('gr_line', 'gr_arc', 'gr_rect', 'gr_poly', 'gr_circle'):
            for g in _kids(t, kind):
                if field1(g, 'layer') != 'Edge.Cuts':
                    continue
                if kind in ('gr_line', 'gr_rect'):
                    s, e = _kid(g, 'start'), _kid(g, 'end')
                    s, e = (float(s[1]), float(s[2])), (float(e[1]), float(e[2]))
                    self.edges.append((s, e) if kind == 'gr_line' else [(s, (e[0], s[1])), ((e[0], s[1]), e),
                                                                        (e, (s[0], e[1])), ((s[0], e[1]), s)])
                elif kind == 'gr_arc':
                    pts = [(float(x[1]), float(x[2])) for x in (_kid(g, 'start'), _kid(g, 'mid'), _kid(g, 'end'))]
                    self.edges.append((pts[0], pts[1]))
                    self.edges.append((pts[1], pts[2]))
                elif kind == 'gr_poly':
                    pp = _kid(g, 'pts')
                    pts = [(float(x[1]), float(x[2])) for x in _kids(pp, 'xy')]
                    for a, b in zip(pts, pts[1:] + pts[:1]):
                        self.edges.append((a, b))
        # flatten rect lists
        fl = []
        for e in self.edges:
            if isinstance(e, list):
                fl += e
            else:
                fl.append(e)
        self.edges = fl

    def fp(self, ref, near=None):
        fs = self.by_ref.get(ref, [])
        if near is None or len(fs) <= 1:
            return fs[0] if fs else None
        return min(fs, key=lambda f: math.hypot(f.at[0] - near[0], f.at[1] - near[1]))

    def edge_bbox(self):
        xs = [p[0] for e in self.edges for p in e]
        ys = [p[1] for e in self.edges for p in e]
        return (min(xs), min(ys), max(xs), max(ys))

    def nearest_edge(self, pt):
        """distance from pt to the nearest Edge.Cuts segment, and that segment"""
        best = (1e9, None)
        for a, b in self.edges:
            d = _seg_dist(pt, a, b)
            if d < best[0]:
                best = (d, (a, b))
        return best


def _seg_dist(p, a, b):
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L))
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


def selfcheck(board, refs=None):
    """Every track end that touches a pad of its own net (within 3 mm) should lie inside that pad's extent.
    Returns (checked, bad, details).  A failure means the pad transform is wrong."""
    checked, bad, det = 0, 0, []
    for f in board.fps:
        if refs and f.ref not in refs:
            continue
        for p in f.pads:
            if not p.net:
                continue
            r = max(p.size) / 2 + 0.05
            ends = [e for s in board.segments if s[2] == p.net for e in (s[0], s[1])]
            near = [e for e in ends if math.hypot(e[0] - p.xy[0], e[1] - p.xy[1]) < 3.0]
            if not near:
                continue
            d = min(math.hypot(e[0] - p.xy[0], e[1] - p.xy[1]) for e in near)
            checked += 1
            if d > r:
                bad += 1
                det.append('%s.%s %s: nearest own-net track end %.3f mm from pad centre (pad r %.2f) layer %s'
                           % (f.ref, p.num, p.net, d, r, f.layer))
    return checked, bad, det


def side_name(f):
    return 'B (bottom)' if f.layer == 'B.Cu' else 'F (top)'


def compass(dx, dy):
    """direction of a board-frame vector (y down) as a compass word, seen from the top"""
    ang = math.degrees(math.atan2(-dy, dx)) % 360
    names = ['east', 'north-east', 'north', 'north-west', 'west', 'south-west', 'south', 'south-east']
    return names[int(((ang + 22.5) % 360) // 45)]


def describe(f, nets=True, pads=None):
    out = ['%s %s  [%s]  side %s  at (%.3f, %.3f) rot %g' % (f.ref, f.value, f.lib, side_name(f), *f.at)]
    for p in f.pads:
        if pads and p.num not in pads:
            continue
        out.append('    pad %-4s %-6s (%8.3f, %8.3f)  local (%7.3f, %7.3f)  %s%s' % (
            p.num, p.kind, p.xy[0], p.xy[1], p.local[0], p.local[1], p.net if nets else '',
            '  drill %.2f' % p.drill if p.drill else ''))
    return '\n'.join(out)


def pad_order(f, nums, axis):
    """the given pads sorted along a board axis ('x' or 'y'), returned as pad numbers"""
    i = 0 if axis == 'x' else 1
    ps = [f.pad(n) for n in nums]
    return [p.num for p in sorted(ps, key=lambda p: p.xy[i])]


def texts(board):
    """every silkscreen text on the board, board frame: (text, x, y, layer).  gr_text, and fp_text / visible
    property texts of footprints (their 'at' is relative to the footprint, rotated with it)."""
    out = []
    for g in _kids(board.tree, 'gr_text'):
        L = field1(g, 'layer'); a = _kid(g, 'at')
        out.append((g[1], float(a[1]), float(a[2]), L))
    for node in _kids(board.tree, 'footprint'):
        at = _kid(node, 'at'); A = (float(at[1]), float(at[2]), float(at[3]) if len(at) > 3 else 0.0)
        for t in _kids(node, 'fp_text') + _kids(node, 'property'):
            L = field1(t, 'layer'); a = _kid(t, 'at')
            if a is None or L is None or 'Silk' not in L:
                continue
            if any(isinstance(x, list) and x and x[0] == 'hide' and (len(x) == 1 or x[1] == 'yes') for x in t[1:]) \
                    or 'hide' in t:
                continue
            txt = t[2] if t[0] == 'fp_text' else t[2]
            p = xform(A, (float(a[1]), float(a[2])))
            out.append((txt, p[0], p[1], L))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# geometry for the checks (board frame: x right, y down, seen from the top)
# ---------------------------------------------------------------------------------------------------------------------
def unit(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n)


def centroid(pads):
    return (sum(p.xy[0] for p in pads) / len(pads), sum(p.xy[1] for p in pads) / len(pads))


def right_of(facing):
    """for a viewer standing on the top side and facing `facing` (board frame, y down), their right hand"""
    return (-facing[1], facing[0])


def ray_to_edge(board, start, d, maxlen=400.0):
    """distance along unit vector d from start to the first Edge.Cuts segment, or None"""
    best = None
    for a, b in board.edges:
        ex, ey = b[0] - a[0], b[1] - a[1]
        den = d[0] * ey - d[1] * ex
        if abs(den) < 1e-12:
            continue
        t = ((a[0] - start[0]) * ey - (a[1] - start[1]) * ex) / den
        u = ((a[0] - start[0]) * d[1] - (a[1] - start[1]) * d[0]) / den
        if 0 <= u <= 1 and 1e-9 < t < maxlen and (best is None or t < best):
            best = t
    return best


def front_extent(f, start, d, layer_suffix='Fab'):
    """how far the footprint's drawn body reaches from start along d (max projection of its fab/courtyard points)"""
    pts = []
    for L, v in f.graphics.items():
        if L and L.endswith(layer_suffix):
            pts += v
    if not pts:
        return None
    return max((p[0] - start[0]) * d[0] + (p[1] - start[1]) * d[1] for p in pts)


def opening_report(board, f, start, d, what='opening'):
    """the opening's direction, the distance from start to the board edge along it, and how far the body's front
    stands past that edge (positive: overhangs)."""
    e = ray_to_edge(board, start, d)
    fr = front_extent(f, start, d)
    line = '%s faces %s (%.3f, %.3f)' % (what, compass(*d), d[0], d[1])
    if e is None:
        return line + ': NO board edge in that direction', None, fr
    line += '; board edge %.2f mm from the pins along it' % e
    if fr is not None:
        line += '; body front %.2f mm, so %s %.2f mm' % (fr, 'past the edge by' if fr > e else 'inside the edge by',
                                                        abs(fr - e))
    # the nearest edge in any direction, for comparison
    dn, _ = board.nearest_edge(start)
    line += '; nearest edge in any direction %.2f mm' % dn
    return line, e, fr


class Report:
    def __init__(self, title):
        self.title, self.lines, self.fails, self.checks = title, [], [], 0
        print('#' * 100)
        print('# ' + title)
        print('#' * 100)

    def say(self, s=''):
        print(s)

    def check(self, ok, what, detail=''):
        self.checks += 1
        tag = 'PASS' if ok else 'FAIL'
        print('  [%s] %s%s' % (tag, what, (': ' + detail) if detail else ''))
        if not ok:
            self.fails.append(what + ((': ' + detail) if detail else ''))
        return ok

    def done(self):
        print()
        print('== %s: %d checks, %d FAIL' % (self.title, self.checks, len(self.fails)))
        for f in self.fails:
            print('   FAIL ' + f)
        return len(self.fails)


def selfcheck_line(rep, board, name):
    """the transform self-check (KiCad 6+: B.Cu pads stored mirrored): best of four transforms, by track ends"""
    ends = {}
    for s in board.segments:
        for e in (s[0], s[1]):
            ends.setdefault(s[2], []).append(e)
    res = {}
    for mode in ('as-read', 'rotation-negated', 'x-mirrored', 'y-mirrored'):
        n = hit = 0
        for fp in board.fps:
            if fp.at[2] % 360 == 0 and fp.layer == 'F.Cu':
                continue           # only parts where the transform matters
            for p in fp.pads:
                if not p.net or p.net not in ends:
                    continue
                X, Y, R = fp.at
                q = p.local
                if mode == 'rotation-negated':
                    R = -R
                if mode == 'x-mirrored':
                    q = (-q[0], q[1])
                if mode == 'y-mirrored':
                    q = (q[0], -q[1])
                c, s_ = math.cos(math.radians(R)), math.sin(math.radians(R))
                xy = (X + q[0] * c + q[1] * s_, Y - q[0] * s_ + q[1] * c)
                n += 1
                if any(math.hypot(e[0] - xy[0], e[1] - xy[1]) < min(p.size) / 2 for e in ends[p.net]):
                    hit += 1
        res[mode] = (hit, n)
    best = max(res, key=lambda k: res[k][0])
    rep.say('transform self-check (%s): pads of rotated or bottom-side parts with an own-net track end inside them: %s'
            % (name, ', '.join('%s %d/%d' % (k, v[0], v[1]) for k, v in res.items())))
    rep.check(best == 'as-read' and res['as-read'][0] > 2 * max(v[0] for k, v in res.items() if k != 'as-read') * 0.5,
              'pad transform confirmed by the tracks (%s)' % name, 'best = %s' % best)


def labels_near(board, f, radius=6.0, side=None):
    """silkscreen texts near the connector's pads: [(text, x, y, layer, nearest pad, its net, distance)]"""
    out = []
    for t in texts(board):
        if side and not t[3].startswith(side):
            continue
        best = min(f.pads, key=lambda p: math.hypot(p.xy[0] - t[1], p.xy[1] - t[2]))
        d = math.hypot(best.xy[0] - t[1], best.xy[1] - t[2])
        if d <= radius:
            out.append((t[0], t[1], t[2], t[3], best.num, best.net, d))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# the lab boards' parts (Lorenz, Earth-NMR, motor-pid, op-amp)
# ---------------------------------------------------------------------------------------------------------------------
def bnc_kywe(rep, board, ref, signal_net=None):
    """SAMZO BNC-KYWE-295-W4-N (LCSC C41416668) drawing: PCB layout = four ground pins on an 8 x 8 mm square, the
    centre pin (ø1.2) at the square's centre; the barrel runs 29.5 mm from the back of the 10 mm square body."""
    f = board.fp(ref)
    rep.say(describe(f))
    gnd = [p for p in f.pads if p.num == '2']
    ctr = f.pad('1')
    c = centroid(gnd)
    xs = sorted(round(p.xy[0] - c[0], 3) for p in gnd); ys = sorted(round(p.xy[1] - c[1], 3) for p in gnd)
    sq = xs == [-4.0, -4.0, 4.0, 4.0] and ys == [-4.0, -4.0, 4.0, 4.0]
    off = math.hypot(ctr.xy[0] - c[0], ctr.xy[1] - c[1])
    rep.check(sq and off < 0.01 and all(p.net == 'GND' for p in gnd),
              '%s centre pin at the centre of the 8 x 8 mm ground square, grounds on GND (SAMZO PCB layout)' % ref,
              'centre %.3f mm off; ground pins %s' % (off, sorted(set(p.net for p in gnd))))
    # the barrel: the drawn body's far end
    fab = []
    for Lr, v in f.graphics.items():
        if Lr and Lr.endswith('Fab'):
            fab += v
    far = max(fab, key=lambda q: math.hypot(q[0] - ctr.xy[0], q[1] - ctr.xy[1]))
    d = unit((far[0] - ctr.xy[0], far[1] - ctr.xy[1]))
    d = (round(d[0]), round(d[1])) if abs(abs(d[0]) - 1) < 0.2 or abs(abs(d[1]) - 1) < 0.2 else d
    d = unit(d)
    line, e, fr = opening_report(board, f, ctr.xy, d, 'barrel')
    rep.say('   ' + line)
    rep.check(e is not None and fr is not None and fr > e + 10, '%s barrel crosses the board edge (body inside)' % ref)
    if signal_net:
        rep.check(signal_net in (ctr.net or ''), '%s centre pin carries %s' % (ref, signal_net), ctr.net)
    return f


def kf301(rep, board, ref, expect, labels=()):
    """KEFA KF301-5.0 (drawing: pins 5.0 mm apart, the wire entries on the face 3.6 mm from the pin line, the back
    4.0 mm from it).  expect: {pad: net-substring}.  labels: [(silk text, pad)] whose position along the row must be
    nearest that pad (within half a pitch), or ('text', pad, 'line') where the silkscreen draws a line instead."""
    f = board.fp(ref)
    rep.say(describe(f))
    ps = sorted(f.pads, key=lambda p: int(p.num))
    pitch = [math.hypot(b_.xy[0] - a.xy[0], b_.xy[1] - a.xy[1]) for a, b_ in zip(ps, ps[1:])]
    rep.check(all(abs(x - 5.0) < 0.01 for x in pitch), '%s pins 5.0 mm apart, 1..n in a row' % ref)
    row = unit((ps[-1].xy[0] - ps[0].xy[0], ps[-1].xy[1] - ps[0].xy[1]))
    across = (-row[1], row[0])
    c = centroid(ps)
    fab = []
    for Lr, v in f.graphics.items():
        if Lr and Lr.endswith('Fab'):
            fab += v
    proj = [(q[0] - c[0]) * across[0] + (q[1] - c[1]) * across[1] for q in fab]
    a_plus, a_minus = max(proj), -min(proj)
    entry = across if a_plus < a_minus else (-across[0], -across[1])
    rep.say('   body %.2f mm one side of the pins, %.2f mm the other: the wire entry is the %.2f mm side' %
            (a_plus, a_minus, min(a_plus, a_minus)))
    line, e, fr = opening_report(board, f, c, entry, 'wire entry')
    rep.say('   ' + line)
    rep.check(e is not None and fr is not None and e - fr < 3.0, '%s wire entry faces the nearest edge, the body '
              'within 3 mm of it' % ref)
    bad = [k for k, w in expect.items() if w not in (f.pad(k).net or '')]
    rep.check(not bad, '%s pads carry %s' % (ref, ', '.join('%s %s' % (k, w) for k, w in expect.items())),
              ', '.join('%s=%s' % (k, f.pad(k).net) for k in bad))
    T = texts(board)
    for lab in labels:
        text, pad = lab[0], lab[1]
        how = lab[2] if len(lab) > 2 else 'position'
        cands = [t for t in T if t[0].strip() == text and t[3] == f.layer[0] + '.SilkS'
                 and math.hypot(t[1] - c[0], t[2] - c[1]) < 12]
        if not cands:
            rep.check(False, '%s label "%s" found' % (ref, text))
            continue
        pp = f.pad(pad)
        def _al(t):
            return (t[1] - pp.xy[0]) * row[0] + (t[2] - pp.xy[1]) * row[1]
        def _pe(t):
            return (t[1] - pp.xy[0]) * across[0] + (t[2] - pp.xy[1]) * across[1]
        close = [t for t in cands if abs(_pe(t)) < 8.0] or cands
        t = min(close, key=lambda t: abs(_al(t)))          # the copy of the word nearest the pad's line
        along = (t[1] - c[0]) * row[0] + (t[2] - c[1]) * row[1]
        near = min(ps, key=lambda p: abs(((p.xy[0] - c[0]) * row[0] + (p.xy[1] - c[1]) * row[1]) - along))
        dist = abs(((near.xy[0] - c[0]) * row[0] + (near.xy[1] - c[1]) * row[1]) - along)
        if how == 'end':
            lo = min((p.xy[0] - c[0]) * row[0] + (p.xy[1] - c[1]) * row[1] for p in ps)
            hi = max((p.xy[0] - c[0]) * row[0] + (p.xy[1] - c[1]) * row[1] for p in ps)
            rep.check(near.num == str(pad) and (along < lo or along > hi) and dist < 6.0,
                      '%s label "%s" sits beyond the row\'s end at pad %s (%s)' % (ref, text, pad, f.pad(pad).net),
                      'nearest pad %s, %.2f mm past it' % (near.num, dist))
        elif how == 'line':
            rep.check(True, '%s label "%s" belongs to pad %s by a drawn line (read on the render); by position it is '
                      'nearest pad %s' % (ref, text, pad, near.num))
        else:
            rep.check(near.num == str(pad) and dist < 2.5, '%s label "%s" sits by pad %s (%s)' %
                      (ref, text, pad, f.pad(pad).net), 'nearest pad along the row %s, %.2f mm off' % (near.num, dist))
    return f


def msk12c02(rep, board, refs):
    """SHOU HAN MSK12C02 slide switch (MSK12C02_C431540.pdf p. 1): top view with the terminals at the bottom of the
    page: 3 at x = -2.25, 2 at -0.75, 1 at +2.25 (pitches 1.5 and 3.0, so the pattern is one-way), the two pegs at
    +-1.5 mm on a line 1.95 + 0.15 mm behind the terminals' pads; its circuit diagram (电路图) has 2 as the moving
    contact between 1 and 3.  The footprint must be that drawing turned (not mirrored), with pad 2 the common."""
    for ref in refs:
        f = board.fp(ref)
        sig = {p.num: p for p in f.pads if p.num in ('1', '2', '3')}
        pegs = [p for p in f.pads if p.kind == 'np_thru_hole']
        pc = centroid(pegs)
        tc = centroid(list(sig.values()))
        row = unit((sig['3'].xy[0] - sig['1'].xy[0], sig['3'].xy[1] - sig['1'].xy[1]))
        up = (-row[1], row[0])                              # square to the terminal row, toward the pegs: 'up'
        if (pc[0] - tc[0]) * up[0] + (pc[1] - tc[1]) * up[1] < 0:
            up = (-up[0], -up[1])
        r = right_of(up)
        x = {k: round((p.xy[0] - pc[0]) * r[0] + (p.xy[1] - pc[1]) * r[1], 2) for k, p in sig.items()}
        ok = x == {'3': -2.25, '2': -0.75, '1': 2.25}
        rep.check(ok, '%s MSK12C02: in the drawing\'s view (terminals down) 3, 2, 1 at -2.25, -0.75, +2.25 mm' % ref,
                  '%s; nets 1 %s, 2 (common) %s, 3 %s' % (x, sig['1'].net, sig['2'].net, sig['3'].net))
