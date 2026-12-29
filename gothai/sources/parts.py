"""Bảng số và các bộ phận dùng chung."""
import math
import numpy as np
import geom
from geom import P, U, D, I, T, mv, rot180, box, soft, S
CAP, X, TOP, DESC = 700, 486, 724, -232
OS, os_ = 10, 8               # vượt dòng: hoa, thường
V, v = 94, 84                 # thân
VO, vo = 104, 94             # sườn vòng
H, h = 26, 25                 # nét mảnh ngang
CO, co_ = 24, 24              # đỉnh vòng
VT = 32                       # thân mảnh của chữ hoa: N U
SL, sl = 102, 96              # chân vươn ra ngoài
KH = 24                       # khe giữa hai mũi chân nhìn nhau trong một lòng chữ
TIP, HB = 11, 96              # đầu chân dày, chỗ chân nhập vào thân
RT = 3.5                      # vê đầu chân
KN = .575                     # độ đầy của cung: ellipse hơi căng


class K:
    """Đường viền kín, viết từng đoạn."""
    def __init__(s, x, y): s.q = [(x, y)]
    @property
    def e(s): return s.q[-1][-2:]
    def l(s, *xy):
        for i in range(0, len(xy), 2): s.q.append((xy[i], xy[i + 1]))
        return s
    def c(s, *a): s.q.append(tuple(a)); return s
    def hv(s, x, y, k=KN, j=None): a, b = s.e; j = k if j is None else j; return s.c(a + (x - a) * k, b, x, y - (y - b) * j, x, y)
    def vh(s, x, y, k=KN, j=None): a, b = s.e; j = k if j is None else j; return s.c(a, b + (y - b) * k, x - (x - a) * j, y, x, y)
    def to(s, *n, **k): a, *r = n; s.q += S(soft([(*s.e, a), *r], **k)); return s
    def t(s, d0, x, y, d1, f=.60, g=None):
        """Một cung: rời theo hướng d0, tới (x, y) theo hướng d1; tay nắm tính tới chỗ hai tiếp tuyến gặp nhau."""
        a, b = s.e; u0, u1 = math.radians(d0), math.radians(d1); c0, s0, c1, s1 = math.cos(u0), math.sin(u0), math.cos(u1), math.sin(u1); z = c0 * s1 - s0 * c1; m = ((x - a) * s1 - (y - b) * c1) / z; k = ((x - a) * s0 - (y - b) * c0) / z
        assert m > 0 and k < 0, ('hai tiếp tuyến không gặp', (a, b), d0, (x, y), d1); g = f if g is None else g; return s.c(a + m * f * c0, b + m * f * s0, x + k * g * c1, y + k * g * s1, x, y)
    def ke(s, d0, x, y, d1):
        """Cung gần tròn nhất rời theo d0, tới (x, y) theo d1."""
        z = math.radians(abs((d1 - d0 + 180) % 360 - 180)); return s.t(d0, x, y, d1, 4 / 3 * math.tan(z / 4) / math.tan(z / 2))
    def p(s): return P(*s.q)


def oval(x0, y0, x1, y1, k=KN): x, y = (x0 + x1) / 2, (y0 + y1) / 2; return K(x, y0).hv(x1, y, k).vh(x, y1, k).hv(x0, y, k).vh(x, y0, k).p()
def ring(x0, y0, x1, y1, w, t, k=KN): return D(oval(x0, y0, x1, y1, k), oval(x0 + w, y0 + t, x1 - w, y1 - t, k))
def disc(x, y, d): r = d / 2; return oval(x - r, y - r, x + r, y + r, .5523)


def nua(x, L, s, m=0., t=TIP, hb=HB):
    """Nửa chân: đáy phẳng, đầu mỏng cắt vuông vê nhẹ, mặt trên một cung ôm vào thân. x = chỗ cạnh thân cắt đáy; s = -1 trái, 1 phải; m = độ xiên của cạnh (dx / dy)."""
    f = lambda u, z: (x + s * u, z); g = lambda z: x + m * z; r = RT; e = min(.5, r / L)
    a = K(*f(-14, 0)).l(*f(L - r, 0)).c(*f(L - r * .4, 0), *f(L, r * .4), *f(L, r)).l(*f(L, t - r)).c(*f(L, t - r * .4), *f(L - r * .4, t), *f(L - r, t))
    if not m: a.c(x + s * L * .21, t + 3, x, t + (hb - t) * .42, x, hb).l(x - s * 14, hb)
    else:
        y1 = t + 3; xi = g(y1); k = (hb - y1) * (.58 if s * m > 0 else .66); a.c(xi + s * abs(x + s * L - xi) * .22, y1, g(hb - k), hb - k, g(hb), hb).l(g(hb) - s * 10, hb)
    return a.p()


def chan(x, y, w, l, r, up=1, hb=HB, t=TIP):
    """Chân của thân đứng rộng w, vươn l bên trái, r bên phải."""
    p = U(nua(x, l, -1, t=t, hb=hb) if l else None, nua(x + w, r, 1, t=t, hb=hb) if r else None); return T(p, 1, 0, 0, up, 0, y)


def chanx(xl, xr, y, m, l, r, up=1, hb=HB):
    """Chân của nét chéo: xl, xr = hai cạnh ở mặt chân, m = dx / dy đi vào trong chữ."""
    tu = lambda s: hb + (58 if s * m < 0 else 0)              # phía góc tù cần cung dài hơn mới êm
    return T(U(nua(xl, l, -1, m, hb=tu(-1)) if l else None, nua(xr, r, 1, m, hb=tu(1)) if r else None), 1, 0, 0, up, 0, y)


def dau(x, w=v, top=X, l=sl, doc=0):
    """Đầu thân: nửa chân úp ngược bên trái; doc = mép trên dốc xuống trái bấy nhiêu (b d h k l)."""
    r = x + w; t, q, L, y = TIP, RT, x - l, top - doc
    return K(r, top).l(L + q, y).c(L + q * .4, y, L, y - q * .4, L, y - q).l(L, y - t + q).c(L, y - t + q * .4, L + q * .4, y - t, L + q, y - t).c(x - l * .21, y - t - 1, x, y - t - (HB - t) * .42, x, y - HB).l(r, y - HB).p()


def than(x, y0, y1, w=v): return box(x, y0, x + w, y1)


def goc(dx, dy, q=.86):
    """Hướng ở đầu tự do của một cung rời đỉnh nằm ngang: q = 1 là cung tròn, nhỏ hơn thì cung duỗi ra. Độ."""
    return 2 * math.degrees(math.atan2(abs(dy), abs(dx))) * q


def bk(a, b): return b * b / a            # bán kính ở sườn một ellipse nửa rộng a, nửa cao b


def dinh(w, b, dy, q=1.):
    """Chỗ đặt đỉnh (đáy) của một vòng hở: một bên là phần tư ellipse nửa cao b, bên kia là cung ngắn cao dy tới chỗ nối; w = tổng bề ngang. Trả về bề ngang của bên ellipse,
    sao cho hai bên cong bằng nhau ở đỉnh: lệch chỗ này là vòng bị méo, một góc nhọn một góc bẹt. q < 1 kéo đỉnh về bên ellipse."""
    a = np.linspace(.2, .95, 751) * w; return float(a[np.argmin(abs(a * a / b - ((w - a) ** 2 + dy * dy) / 2 / dy))]) * q


def mo(xg, xt_, y, ym, s, t, cong, up=1, loe=9, dm=11):
    """Mỏ đứng ở đầu một thanh ngang dày t: xg = góc ngoài, xt_ = đầu kia của thanh, y = mép ngoài của thanh, ym = mũi mỏ, s = 1 mỏ ở bên phải, -1 trái,
    cong = chỗ bắt đầu cong tính từ góc, loe = mũi choãi ra ngoài, dm = mũi dày. up = 1: thanh ở trên, mỏ chúc xuống; -1: thanh ở dưới, mỏ vươn lên."""
    a = K(xt_, y).l(xg, y, xg + s * loe, ym, xg + s * (loe - dm), ym); xc = xg - s * cong; yi = y - up * t
    d0 = (97 if s > 0 else 83) * up % 360; return a.t(d0, xc, yi, 180 if s > 0 else 0, .66, .68).l(xt_, yi).p()


def net(nodes, w, cat=(0, 0)):
    """Một nét bút: nodes = (x, y, hướng) của đường giữa, w = bề dày ở từng nút, đổi êm giữa các nút. cat = góc xoay của nhát cắt ở hai đầu so với vuông góc."""
    from scipy.interpolate import PchipInterpolator
    cs = soft(list(nodes)); t = np.linspace(0, 1, 121); q = []; at = [0]
    for i, c in enumerate(cs): z = geom._bez(np.asarray(c), t); q.append(z if not i else z[1:]); at.append(at[-1] + 120)
    q = np.vstack(q); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; wd = PchipInterpolator(s[at], w)(s) / 2
    d = np.gradient(q, s, axis=0, edge_order=2); d /= np.hypot(*d.T)[:, None]; n = np.c_[-d[:, 1], d[:, 0]]; ra = []
    for sg in (1, -1):
        e = q + sg * n * wd[:, None]
        for j, k in ((0, cat[0]), (-1, cat[1])): e[j] = e[j] + d[j] * sg * wd[j] * math.tan(math.radians(k))
        g = np.gradient(e, s, axis=0, edge_order=2); g /= np.hypot(*g.T)[:, None]; o = []
        def di(a, b, sau=0):
            c, er = geom.nearest(e[a:b + 1], g[a], g[b])
            if er > .5 and sau < 2 and b - a > 30: m = (a + b) // 2; di(a, m, sau + 1); di(m, b, sau + 1)
            else: o.append(c)
        for a, b in zip(at[:-1], at[1:]): di(a, b)
        ra.append(o)
    tr, ph = ra; return P(tuple(tr[0][0]), *S(tr), tuple(ph[-1][3]), *S(geom.rev(ph)))
