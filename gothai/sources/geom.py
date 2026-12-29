"""Geometry kit: every outline is computed from rules, no hand tracing."""
import contextlib
import hashlib
import inspect
import math
import os
import pickle
import tempfile
import numpy as np
import pathops
from scipy.optimize import least_squares
from scipy.spatial import cKDTree



def P(*pts):
    """Closed contour. (x,y) = line, (x1,y1,x2,y2,x,y) = cubic."""
    p = pathops.Path()
    pen = p.getPen()
    pen.moveTo(pts[0])
    for q in pts[1:]:
        if len(q) == 2:
            pen.lineTo(q)
        else:
            pen.curveTo(q[0:2], q[2:4], q[4:6])
    pen.closePath()
    p.simplify(fix_winding=True, keep_starting_points=False)
    return p


def _op(a, b, o):
    return pathops.op(a, b, o, fix_winding=True)


def U(*ps):
    r = pathops.Path()
    for p in ps:
        if p is not None:
            r = _op(r, p, pathops.PathOp.UNION)
    return r


def D(a, *bs):
    for b in bs:
        a = _op(a, b, pathops.PathOp.DIFFERENCE)
    return a


def I(a, b):
    return _op(a, b, pathops.PathOp.INTERSECTION)


def T(p, a=1, b=0, c=0, d=1, e=0, f=0):
    return p.transform(a, b, c, d, e, f)


def mv(p, dx, dy=0):
    return T(p, 1, 0, 0, 1, dx, dy)


def rot180(p, cx, cy):
    return T(p, -1, 0, 0, -1, 2 * cx, 2 * cy)


def box(x0, y0, x1, y1):
    return P((x0, y0), (x1, y0), (x1, y1), (x0, y1))


# ---------------------------------------------------------------- the slope
# Every letter is drawn upright, the italic too. The font is seen through a slope: what is drawn at (x, y) stands at (K x + S y, y). K = 1 / cos of the slope, so that an
# upright stem of width w stays w thick. A slope thickens a stroke that falls to the right and thins one that rises to the right; so whatever is not upright or level - diagonals,
# rounds, joints, free ends - is worked out as it is seen, and handed back as it has to be drawn. Upright K, S = 1, 0 and nothing changes
FR = [1., 0.]


def lean(deg=0.): FR[:] = 1 / math.cos(math.radians(deg)), math.tan(math.radians(deg))


@contextlib.contextmanager
def as_seen():
    """Inside this block a construction works on points that are already seen."""
    keep = FR[:]; FR[:] = 1., 0.
    try: yield
    finally: FR[:] = keep


def seen(p): p = np.asarray(p, float); return np.stack([p[..., 0] * FR[0] + p[..., 1] * FR[1], p[..., 1]], -1)
def drawn(p): p = np.asarray(p, float); return np.stack([(p[..., 0] - p[..., 1] * FR[1]) / FR[0], p[..., 1]], -1)
def seen_to(a): a = math.radians(a); return math.degrees(math.atan2(math.sin(a), math.cos(a) * FR[0] + math.sin(a) * FR[1])) % 360              # directions, degrees
def drawn_to(a): a = math.radians(a); return math.degrees(math.atan2(math.sin(a), (math.cos(a) - math.sin(a) * FR[1]) / FR[0])) % 360


def across_(u, t=1.):
    """What has to be drawn so that a step square to the direction u, to its left, is seen t long."""
    v = seen(u); v = v / np.linalg.norm(v); return drawn(np.array([-v[1], v[0]]) * t)


def ev(dx, dy):
    """How much thicker a stroke in this direction has to be drawn to be seen as thick as upright."""
    return math.hypot(FR[0] * dx + FR[1] * dy, dy) / FR[0] / math.hypot(dx, dy)


@contextlib.contextmanager
def turned_over():
    """What is drawn in this block will be mirrored once, so it is seen in the opposite slope."""
    FR[1] = -FR[1]
    try: yield
    finally: FR[1] = -FR[1]


def mirror(fx, fy, x0, y0, draw, *a, **k):
    """A part drawn to be mirrored: x -> x0 + fx x, y -> y0 + fy y."""
    if fx * fy > 0: p = draw(*a, **k)
    else:
        with turned_over(): p = draw(*a, **k)
    return T(p, fx, 0, 0, fy, x0, y0) if isinstance(p, pathops.Path) else [tuple((x0 + fx * z if i % 2 == 0 else y0 + fy * z) for i, z in enumerate(q)) for q in p]


def standing(draw, *a, y=0., **k):
    """A part that does not lean with the letters: dots, rings, signs. y = the height at which it stays where it is drawn."""
    if not FR[1]: return draw(*a, **k)
    with as_seen(): p = draw(*a, **k)
    return T(p, 1 / FR[0], 0, -FR[1] / FR[0], 1, FR[1] / FR[0] * y, 0)


def turned(draw, *a, k=1., **kw):
    """A part that leans because it is turned round its foot, not because it is pushed over: comma, quotes. So it keeps every thickness. k = share of the slope."""
    if not FR[1]: return draw(*a, **kw)
    with as_seen(): p = draw(*a, **kw)
    t = -k * math.atan(FR[1]); c, s = math.cos(t), math.sin(t); return T(T(p, c, s, -s, c), 1 / FR[0], 0, -FR[1] / FR[0], 1)


def pushed(draw, *a, k=1., **kw):
    """A mark: it leans by the share k of the slope of the letters and is seen as wide as upright."""
    if not FR[1]: return draw(*a, **kw)
    keep = FR[:]; FR[:] = 1., k * keep[1]
    try: p = draw(*a, **kw)
    finally: FR[:] = keep
    return T(p, 1 / FR[0], 0, (k - 1) * FR[1] / FR[0], 1)


def lying(p, a, x=0., y=0.):
    """A part turned by a degrees round the origin, as it is seen, and set down at x, y."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); K_, S_ = FR
    p = T(p, K_, 0, S_, 1); p = T(p, c, s, -s, c); return T(p, 1 / K_, 0, -S_ / K_, 1, x, y)


def _bez(p, t):
    t = np.asarray(t)[:, None]
    return ((1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1]
            + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3])


W400 = np.linspace(0, 1, 400); W3 = np.c_[(1 - W400) ** 3, 3 * (1 - W400) ** 2 * W400, 3 * (1 - W400) * W400 ** 2, W400 ** 3]


def nearest(z, ta, tb):
    """The cubic from the first to the last of the points z that sets out in the direction ta, comes in along tb and lies nearest to them, and how far it is from them at the most.
    Two lengths of handles are sought: each step moves the curve square to itself towards the points."""
    p0, p3 = z[0], z[-1]; ln = np.hypot(*np.diff(z, axis=0).T).sum(); h = np.array([.36, .36]) * ln; best = None
    for _ in range(14):
        c = np.array([p0, p0 + ta * h[0], p3 - tb * h[1], p3]); k = W3 @ c; d, i = cKDTree(k).query(z); e = float(d.max())
        if best is None or e < best[1] - 1e-3: best = [tuple(c), e]
        g = np.gradient(k, axis=0)[i]; g /= np.maximum(np.hypot(*g.T), 1e-9)[:, None]; m = np.c_[-g[:, 1], g[:, 0]]; r = ((z - k[i]) * m).sum(1); J = np.c_[W3[i, 1] * (m @ ta), -W3[i, 2] * (m @ tb)]
        s = np.linalg.solve(J.T @ J + 1e-4 * np.eye(2), J.T @ r); h = np.clip(h + s, .05 * ln, .9 * ln)
        if np.abs(s).max() < .02: break
    return list(best[0]), best[1]


def ang(a, b): a, b = (np.asarray(w, float) / (np.linalg.norm(w) or 1) for w in (a, b)); return math.degrees(math.acos(max(-1, min(1, a @ b))))


def _dbez(p, t):
    t = np.asarray(t)[:, None]
    return (3 * (1 - t) ** 2 * (p[1] - p[0]) + 6 * (1 - t) * t * (p[2] - p[1])
            + 3 * t ** 2 * (p[3] - p[2]))


# ---------------------------------------------------------------- straight parts
def _x(p, q, r, s):
    """Intersection of lines pq and rs."""
    a = np.array([[q[0] - p[0], r[0] - s[0]], [q[1] - p[1], r[1] - s[1]]], float)
    k = np.linalg.solve(a, [r[0] - p[0], r[1] - p[1]])[0]
    return (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1]))


def hw(w, dx, dy):
    """Horizontal width of a stroke w thick with run dx over rise dy."""
    return w * math.hypot(FR[0] * dx + FR[1] * dy, dy) / abs(dy) / FR[0]


def vt(w, a):
    """Height of a stroke w thick, measured upright, where it runs in the direction a (degrees, as it is drawn)."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return w * math.hypot(FR[0] * c + FR[1] * s, s) / abs(c) / FR[0]


def vee(pl, ap, pr, tl, tr):
    """Two diagonals meeting in a sharp point; tl, tr are perpendicular widths."""
    a = hw(tl, ap[0] - pl[0], ap[1] - pl[1])
    b = hw(tr, ap[0] - pr[0], ap[1] - pr[1])
    il, ir = (pl[0] + a, pl[1]), (pr[0] - b, pr[1])
    m = _x(il, (ap[0] + a, ap[1]), ir, (ap[0] - b, ap[1]))
    return P(pl, ap, pr, ir, m, il), a, b


def diag(x0, y0, x1, y1, w):
    """Parallelogram, x0/x1 = left edge at y0/y1, level cuts."""
    a = hw(w, x1 - x0, y1 - y0)
    return P((x0, y0), (x0 + a, y0), (x1 + a, y1), (x1, y1)), a


def flat(p, n=60):
    """Contours as point arrays."""
    out = []
    for c in p.contours:
        pts, cur = [], None
        for v, q in c.segments:
            if v in ('moveTo', 'lineTo'):
                pts.append(np.array([q[0]], float)); cur = q[0]
            elif v == 'curveTo':
                pts.append(_bez(np.array([cur, *q], float), np.linspace(0, 1, n + 1)[1:])); cur = q[-1]
            elif v == 'qCurveTo':                        # rare: the boolean engine lowers a degree
                q = [np.array(z, float) for z in (cur, *q)]
                pts.append(_bez(np.array([q[0], q[0] + (q[1] - q[0]) * 2 / 3, q[2] + (q[1] - q[2]) * 2 / 3, q[2]]), np.linspace(0, 1, n + 1)[1:])); cur = tuple(q[2])
        out.append(np.vstack(pts))
    return out


# ---------------------------------------------------------------- the softest curve through given points
_t = np.linspace(0, 1, 25)
_D1 = np.c_[-3 * (1 - _t) ** 2, 3 * (1 - _t) ** 2 - 6 * _t * (1 - _t), 6 * _t * (1 - _t) - 3 * _t ** 2, 3 * _t ** 2]
_D2 = np.c_[6 * (1 - _t), -12 * (1 - _t) + 6 * _t, 6 * (1 - _t) - 12 * _t, 6 * _t]
_memo = {}
_u = np.linspace(.08, .92, 8); _B0 = np.c_[(1 - _u) ** 3, 3 * (1 - _u) ** 2 * _u, 3 * (1 - _u) * _u ** 2, _u ** 3]


def _to_line(z, q, tree):
    """Distance from the points z to the line through the points q, with its side as sign."""
    i = np.clip(tree.query(z)[1], 1, len(q) - 2); t = q[i + 1] - q[i - 1]; t = t / np.maximum(np.hypot(*t.T), 1e-9)[:, None]; w = z - q[i]; return w[:, 0] * -t[:, 1] + w[:, 1] * t[:, 0]


def soft(nodes, free=(), k0=None, k1=None, g2=6., at=(), way_=0, near=None):
    """Every free curve of the design. nodes = (x, y, direction in degrees). One cubic from node to node; the
    curvature changes as little as possible along the way and does not jump at a node. free = {(node, 0 x | 1 y | 2 direction)}:
    what the solver may move. k0, k1 = curvature wanted at the ends (0 = runs into a straight line).
    at = (node, radius): the curve is that round there, so that a bowl keeps one radius instead of turning in a point.
    way_ = 1 | -1: it bends to the left | right only, never the other way.
    near = (points as they are seen, how much it matters, how many segments): the curve keeps to this line, without taking over its unevenness."""
    key = (tuple(tuple(round(float(z), 3) for z in n) for n in nodes), tuple(sorted(free)), g2, k0, k1, tuple(at), *([tuple(FR)] if FR[1] else []), *([way_] if way_ else []), *([hashlib.md5(np.round(near[0], 2).tobytes()).hexdigest(), *near[1:]] if near else []))
    if key in _memo: return [c.copy() for c in _memo[key]]                       # a copy: who bends what comes back must not bend it for every other letter
    p0 = seen([n[:2] for n in nodes]); dr = np.array([[math.cos(math.radians(a)), math.sin(math.radians(a))] for a in (seen_to(n[2]) if FR[1] else n[2] for n in nodes)]); way = seen(np.eye(2))
    tree = cKDTree(near[0]) if near else None
    m = len(nodes) - 1; size = np.ptp(p0, axis=0).max(); ch = np.linalg.norm(np.diff(p0, axis=0), axis=1); fr = list(free); dr0 = dr
    def segs(q):
        pt = p0.copy(); dr = dr0.copy() if any(c == 2 for _, c in fr) else dr0
        for i, (n, c) in enumerate(fr):
            if c == 2: s_, c_ = math.sin(q[2 * m + i]), math.cos(q[2 * m + i]); dr[n] = c_ * dr0[n][0] - s_ * dr0[n][1], s_ * dr0[n][0] + c_ * dr0[n][1]
            else: pt[n] += q[2 * m + i] * size * way[c]
        hd = np.exp(q[:2 * m])
        return [np.array([pt[i], pt[i] + dr[i] * hd[2 * i] * ch[i], pt[i + 1] - dr[i + 1] * hd[2 * i + 1] * ch[i], pt[i + 1]]) for i in range(m)]
    def res(q):
        out, ks, al = [], [], []
        for c in segs(q):
            d1, d2 = _D1 @ c, _D2 @ c; sp = np.maximum(np.hypot(*d1.T), 1e-6 * size)
            k = (d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) / sp ** 3 * size
            out.append(np.diff(k) / np.sqrt(np.maximum((sp[1:] + sp[:-1]) / 2 * np.diff(_t) / size, 1e-5))); ks.append((k[0], k[-1])); al.append(k)
        out.append([g2 * (ks[i + 1][0] - ks[i][1]) for i in range(m - 1)])
        out += [[g2 * (ks[i][0] - size / r)] for i, r in at]
        if near: z = np.vstack([_B0 @ c for c in segs(q)[:near[2] if len(near) > 2 else m]]); out.append(near[1] * _to_line(z, near[0], tree) / size)
        if way_: out.append(np.minimum(0, way_ * np.concatenate(al)) * 3.)
        if k0 is not None: out.append([g2 * (ks[0][0] - k0)])
        if k1 is not None: out.append([g2 * (ks[-1][1] - k1)])
        out.append(.02 * (q[:2 * m] - math.log(.38)))
        return np.concatenate([np.atleast_1d(np.asarray(z, float)) for z in out])
    best = None
    for s in (.38, .30, .48):
        r = least_squares(res, np.r_[np.full(2 * m, math.log(s)), np.zeros(len(fr))], max_nfev=200,
                          bounds=(np.r_[np.full(2 * m, math.log(.08)), np.full(len(fr), -.4)], np.r_[np.full(2 * m, math.log(1.3)), np.full(len(fr), .4)]))
        if best is None or r.cost < best.cost - 1e-6: best = r
    _memo[key] = [drawn(c) for c in segs(best.x)]
    return [c.copy() for c in _memo[key]]


def hermite(p0, p1, g0, g1, k0, k1, near=None):
    """The cubic from point to point with these directions (radians) and these curvatures at its ends. near = points it keeps to instead of the first curvature."""
    c = np.linalg.norm(p1 - p0); d0, d1 = (np.array([math.cos(g), math.sin(g)]) for g in (g0, g1)); x = lambda a, b: a[0] * b[1] - a[1] * b[0]; tree = None if near is None else cKDTree(near); t = np.linspace(.1, .9, 9)
    def res(q):
        a, b = np.exp(q) * c; v = p1 - p0; r = [(2 / 3 * x(v - a * d0, d1) / b ** 2 - k1) * c * 9]
        return np.r_[r, [(2 / 3 * x(d0, v - b * d1) / a ** 2 - k0) * c] if near is None else tree.query(_bez(np.array([p0, p0 + a * d0, p1 - b * d1, p1]), t))[0] / c * 9, 1e-4 * (q - math.log(.36))]
    a, b = np.exp(least_squares(res, [math.log(.36)] * 2).x) * c; return np.array([p0, p0 + a * d0, p1 - b * d1, p1])


def flow(a, b, w, ta, tb, at, low=None, ends=None):
    """A stroke in one breath that bends both ways: the long leg of R. It sets out from a level hairline as straight as that is, falls, and comes up again. a = where its middle line starts, b = where it ends: there it runs
    out straight, in the direction the bend gives it. ta, tb = its thickness at them, w = the most it has, at that share of its length; low = how deep its lower edge reaches. ends = the curvatures of the upper and the lower
    edge of another curve that begins at b, where that one is lowest and thinnest: the stroke runs on into it.
    The middle line is the one whose curvature changes least along the way: it turns once from one side to the other and has no flat stretch between two bends. Each edge follows it at half the thickness, with a node where it
    changes sides and one where it is lowest; the curvature does not jump at them. Returns the upper and the lower edge."""
    A, B = seen(a), seen(b); u = np.linspace(0, 1, 361); pw = np.arange(2, 8); size = math.hypot(*(B - A)); k1 = sum(ends) / 2 if ends else 0.
    e_ = np.arange(3, 8 if ends else 7); z = np.linalg.solve([at ** e_, e_ * at ** (e_ - 1), e_ ** 0, e_ * (e_ - 1), e_][:len(e_)], [w - ta, 0, tb - ta, (ends[0] - ends[1]) * (1.04 * size) ** 2 if ends else 0, 0][:len(e_)]); t_ = ta + (z[:, None] * u ** e_[:, None]).sum(0)
    run = lambda f: np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2)] * u[1]
    def line(q): g = (q[:-1, None] * u ** pw[:, None]).sum(0); n = size * math.exp(q[-1]); return g, n, A + n * np.c_[run(np.cos(g)), run(np.sin(g))]
    def edge(q, sg): g, n, p = line(q); return p + sg * np.c_[-np.sin(g), np.cos(g)] * t_[:, None] / 2
    def res(q):
        g, n, p = line(q); r = [(q[:-1, None] * (pw * (pw - 1))[:, None] * u ** (pw - 2)[:, None]).sum(0) * .02, (p[-1] - B) * 20, [((q[:-1] * pw).sum() / n - k1) * 1e5]]
        if ends: r.append([g[-1] * 2e3])
        if low is not None: r.append([(edge(q, -1)[:, 1].min() - low) * 20])
        return np.concatenate(r)
    q = min((least_squares(res, np.r_[s0, np.zeros(5), .05], max_nfev=400) for s0 in (-1., -3.)), key=lambda r: r.cost).x; out = []
    for sg in (1, -1):
        e = edge(q, sg); d = np.gradient(e, u, axis=0, edge_order=2); g = np.unwrap(np.arctan2(d[:, 1], d[:, 0])); k = np.gradient(g, u, edge_order=2) / np.hypot(*d.T); i = 8 + int(np.argmin(g[8:-8])); k[i] = 0.; n_ = [0, i, len(u) - 1]
        if low is not None: j = i + int(np.argmin(e[i:, 1])); g[j] = 0.; n_.insert(2, j)
        if ends: g[-1] = 0.; k[-1] = ends[(1 - sg) // 2]
        out.append([drawn(hermite(e[x], e[y], g[x], g[y], k[x], k[y], None if x else e[:y + 1])) for x, y in zip(n_, n_[1:])])
    return out


@contextlib.contextmanager
def remembered(name):
    """Keeps the solved curves between two runs: they depend on nothing but the call and the code of soft."""
    p = os.path.join(tempfile.gettempdir(), 'zends-curves-%s-%s.pickle' % (name, hashlib.md5(inspect.getsource(soft).encode()).hexdigest()[:8]))
    with contextlib.suppress(OSError, EOFError, pickle.UnpicklingError), open(p, 'rb') as f: _memo.update(pickle.load(f))
    n = len(_memo); yield
    if len(_memo) > n:
        with open('%s.%d' % (p, os.getpid()), 'wb') as f: pickle.dump(_memo, f)
        os.replace('%s.%d' % (p, os.getpid()), p)


def S(cs):
    """Cubics as contour points for P (without the first point)."""
    return [tuple(np.asarray(c)[1:].ravel()) for c in cs]


def rev(cs): return [np.asarray(c)[::-1] for c in cs[::-1]]


def off(c, t, w):
    """The point at t of cubic c, moved w to the left of the way it runs, and the direction there."""
    c = np.asarray(c); p, dd = _bez(c, [t])[0], _dbez(c, [t])[0]; dd = dd / np.linalg.norm(dd)
    return p + across_(dd, w), math.degrees(math.atan2(dd[1], dd[0])) % 360


def curvature(c, n=60):
    c = seen(c); t = np.linspace(0, 1, n)[:, None]; d1 = _dbez(c, t[:, 0]); d2 = 6 * (1 - t) * (c[2] - 2 * c[1] + c[0]) + 6 * t * (c[3] - 2 * c[2] + c[1])
    return (d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) / np.maximum(np.hypot(*d1.T), 1e-9) ** 3
