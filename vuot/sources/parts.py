"""Bảng nét và các bộ phận dùng chung. Mọi con số của font nằm ở đây; mỗi vai trò một hình."""
import math, os
from geom import P, U, D, I, T, mv, soft, S, box

# ---------------------------------------------------------------- khung (đơn vị: 1000 / em)
CAP, X, ASC, DESC, OS = 700, 540, 732, -202, 16
# ---------------------------------------------------------------- bảng nét
V, v = 98, 90                 # thân đứng: hoa, thường
H = 50                        # nét mảnh: thanh, tay, đỉnh vòng. Một số cho cả hoa lẫn thường
VT = 66                       # thân mảnh của hoa: N, U, M
VO, vo = 117, 105             # sườn vòng: hoa, thường
DV, DT = 96, 57               # nét chéo hoa: đậm, mảnh (đo vuông góc)
dv, dt = 88, 55               # nét chéo thường
E = .5523                     # tay nắm của elip thật
BX, BY = .68, .60             # lòng chữ: elip bầu hai đầu. Tay nắm ở đỉnh và đáy (elip thật .5523) dài hơn cho đầu đầy; sườn vẫn cong, không có đoạn thẳng nào



def bau(rx, ry):
    """Tay nắm ngang, dọc của lòng có hai bán trục rx, ry. Lòng càng cao so với rộng thì càng bầu; lòng gần tròn (B R, vòng dưới g) chỉ nhỉnh hơn elip thật, bầu nữa là hoá vuông."""
    t = min(1, max(0, (max(rx, ry) / min(rx, ry) - 1) / 1.1)) * (1 if ry > rx else .3); return .575 + (BX - .575) * t, E + (BY - E) * t


def pole(xl, cy, xb, yp, d, k=.60):
    """Chỗ đặt đỉnh (đáy) lòng của c e C G: bên này là cung lòng chung từ sườn (xl, cy), bên kia đi ra mỏ ở xb. d = tay nắm phía mỏ cách đỉnh bao xa theo chiều đứng. Đặt sao cho độ cong hai bên đỉnh bằng nhau."""
    s = k * math.sqrt((1 - BY) * abs(yp - cy) / d); return (BX * xl + s * xb) / (BX + s)


def vai(x0, y0, x1, y1):
    """Vai mỏ của C G S s: từ đỉnh vòng (x0, y0) tới góc mỏ (x1, y1), một cung lồi duy nhất, thoải dần rồi tới góc. Không võng, không nằm ngang. Trả về đoạn cong."""
    d, h = x1 - x0, y0 - y1; return (x0 + .38 * d, y0, x1 - .31 * d, y1 + .60 * h, x1, y1)


VAI = 9                       # góc mỏ thấp hơn đường hoa (đường x) chừng này cho cung lồi có chỗ xuống


# ---------------------------------------------------------------- chân vuốt
SL, sl = 90, 70               # chân vươn từ mép thân: hoa, thường
SO, so = 134, 120             # chân kéo dài về phía hở (F P L r f p q)
SH, sh = 116, 98              # cung chân rời thân ở độ cao này
TA = 14.                      # góc mũi, độ. 0 = tan vào đường chân (mũi hoá sợi tóc), 45 = nêm thẳng
WA = 9.                       # góc mũi của cánh đứng (E F T L Z C G S)
KT, KS = .50, .66             # tay nắm phía mũi, phía thân


# ---------------------------------------------------------------- sổ bộ phận: chân và thanh tính riêng
LOG, TAGS = [], {}


class Tagged(dict):
    """Bảng chữ. Mỗi chữ nhớ nó dùng những bộ phận nào: 'chan' chân ngang, 'canh' chân đứng ở đầu tay, 'co' chân đầu thân, 'thanh' thanh ngang, 'tay' tay chữ."""
    def __setitem__(s, k, p):
        TAGS.setdefault(k, []).extend(LOG); LOG.clear(); dict.__setitem__(s, k, p)


def tag(kind, p): LOG.append((kind, p)); return p


def bar(x0, x1, y, t=None):
    """Thanh ngang: nét cấu tạo, không phải chân. Dày đều t tới hết hai đầu, gặp thân bằng góc vuông, đầu cắt vuông."""
    return tag('thanh', box(x0, y, x1, y + (H if t is None else t)))


def arm(x0, x1, y, t=None):
    """Tay của E F L T Z 2 3 5 7: thanh ngang có một đầu tự do; chân đứng gắn vào đầu đó là bộ phận khác."""
    return tag('tay', box(x0, y, x1, y + (H if t is None else t)))


class K:
    """Một đường viền kín, viết từng đoạn."""
    def __init__(s, x, y): s.q = [(x, y)]
    @property
    def e(s): return s.q[-1][-2:]
    def l(s, *xy):
        for i in range(0, len(xy), 2): s.q.append((xy[i], xy[i + 1]))
        return s
    def c(s, *a): s.q.append(tuple(a)); return s
    def hv(s, x, y, k=E, j=None):            # rời ngang, tới dọc
        a, b = s.e; j = k if j is None else j; return s.c(a + (x - a) * k, b, x, y - (y - b) * j, x, y)
    def vh(s, x, y, k=E, j=None):            # rời dọc, tới ngang
        a, b = s.e; j = k if j is None else j; return s.c(a, b + (y - b) * k, x - (x - a) * j, y, x, y)
    def s(s, cs): s.q += S(cs); return s
    def moc(s, xo, xi, yc, xb, yb, *g):
        """Chân móc: nét mảnh ở chân chữ hất lên. Đi từ mép ngoài (xo) lên đầu móc rồi vòng xuống đáy lòng (xb, yb). yc = chỗ cắt phẳng đo trên mẫu, xi = mép trong, g = tay nắm của mép trong nếu nó không phải cung tròn.
        Vuốt: mép ngoài giữ nguyên, mép trong cong một hơi từ đáy lòng tới mũi."""
        LOG.append(('moc', box(min(xo, xb) - 2, yb + 14, max(xo, xb) + 2, yc + EXT + 30)))
        if GOC:
            s.l(xo, yc).l(xi, yc)
            return s.c(*g, xb, yb) if g else s.l(xi, yb + (abs(xb - xi) * 1.2)).vh(xb, yb)
        yt = yc + EXT * 1.6; d = yt - yb; w = 1 if xo > xb else -1; s.l(xo, yt)
        return s.c(xo - w * math.tan(math.radians(WA)) * d * .46, yt - d * .46, xb + (xo - xb) * .60, yb, xb, yb)
    def com(s, xo, xi, yc, *g):
        """Như moc nhưng đi ngược: từ đáy lòng (điểm hiện tại) lên đầu móc, dừng ở mép ngoài. g = tay nắm mép trong, theo chiều đi."""
        xb, yb = s.e; LOG.append(('moc', box(min(xo, xb) - 2, yb + 14, max(xo, xb) + 2, yc + EXT + 30)))
        if GOC: return s.c(*g, xi, yc).l(xo, yc)
        yt = yc + EXT * 1.6; d = yt - yb; w = 1 if xo > xb else -1
        return s.c(xb + (xo - xb) * .60, yb, xo - w * math.tan(math.radians(WA)) * d * .46, yt - d * .46, xo, yt)
    def mo(s, xi, yc, xt, yt, k=.57, r=34):
        """Chân đứng ở đầu một nét cong (C G S s, trên): đi từ mép ngoài xuống đầu chân rồi theo mép trong lên đỉnh lòng (xt, yt)."""
        xo, y0 = s.e; LOG.append(('canh', box(xt + .45 * (xo - xt), yc - EXT - 4, xo, y0)))
        if GOC: return s.l(xo, yc).l(xi, yc).l(xi, yc + r).vh(xt, yt, k)
        y = yc - EXT; d = yt - y; s.l(xo, y); return s.c(xo - math.tan(math.radians(WA)) * d * .50, y + d * .50, xt + (xo - xt) * .60, yt, xt, yt)
    def om(s, xo, xi, yc, y0, k=.57, r=34):
        """Như mo, đi ngược và lật xuống dưới: chân dưới trái của S s."""
        xt, yt = s.e; LOG.append(('canh', box(xo, y0, xo + .55 * (xt - xo), yc + EXT + 4)))
        if GOC: return s.hv(xi, yc - r, k).l(xi, yc).l(xo, yc).l(xo, y0)
        y = yc + EXT; d = y - yt; return s.c(xt + (xo - xt) * .60, yt, xo + math.tan(math.radians(WA)) * d * .50, y - d * .50, xo, y).l(xo, y0)
    def p(s): return P(*s.q)


def oval(x0, y0, x1, y1, k=E):
    x, y = (x0 + x1) / 2, (y0 + y1) / 2
    return K(x, y0).hv(x1, y, k).vh(x, y1, k).hv(x0, y, k).vh(x, y0, k).p()


def slot(x0, y0, x1, y1, r=None, k=E):
    """Lòng chữ: elip trọn. Bản mẫu (GOC): hai vách thẳng đứng, hai đầu là nửa oval cao r."""
    if not GOC: x, y = (x0 + x1) / 2, (y0 + y1) / 2; a, b = bau(x1 - x, y1 - y); return K(x, y0).hv(x1, y, a, b).vh(x, y1, b, a).hv(x0, y, a, b).vh(x, y0, b, a).p()
    x = (x0 + x1) / 2; r = (x1 - x0) / 2 if r is None else r
    return K(x, y0).hv(x1, y0 + r, k).l(x1, y1 - r).vh(x, y1, k).hv(x0, y1 - r, k).l(x0, y0 + r).vh(x, y0, k).p()


DOT = 122                                  # dấu chấm: hình tròn, một cỡ cho i j . : ; ! ? … ·


def disc(x, y, d=DOT):
    r = d / 2; return oval(x - r, y - r, x + r, y + r, .5523)


GOC = bool(os.environ.get('GOC'))          # GOC=1: dựng đúng bản mẫu, chân phiến và móc cắt phẳng. Không có: chân vuốt. Mọi nét khác là cùng một dòng code
EXT = 26                                   # chân đứng và móc: mũi nhọn dài hơn chân gốc chừng này, bù phần mực mất ở đầu
RB = 24                                    # cung cắn của chân gốc


def claw(x, y, side, up=1, L=SL, h=SH, m=0., lap=None, ta=None):
    """Chân ngang. x = mép thân ở đường y, side = -1 trái | 1 phải, up = 1 chân dưới | -1 chân trên, m = độ xiên của mép thân (dx / dy hướng ra xa chân), L = chiều dài đo trên mẫu.
    Vuốt: đáy phẳng nằm đúng trên đường y; mép trên là một vết cắn, rời thân theo đúng hướng thân, tới mũi với góc TA."""
    lap = 24 if lap is None else lap
    if GOC:
        e = lambda t: x + m * t; t1 = H + 1; r = RB; q = (e(t1 + r), y + up * (t1 + r)); a = (e(t1) + side * r, y + up * t1); c = (e(t1), y + up * t1)
        return tag('chan', P((x + side * L, y), (x + side * L, y + up * t1), a, (a[0] + (c[0] - a[0]) * .6, a[1], q[0] + (c[0] - q[0]) * .6, q[1] + (c[1] - q[1]) * .6, *q), (q[0] - side * lap, q[1]), (x - side * lap, y)))
    ta = math.tan(math.radians(TA if ta is None else ta)); L = L + 2
    tip = (x + side * L, y); top = (x + m * h, y + up * h)
    a = (tip[0] - side * KT * L, y + up * KT * L * ta); b = (top[0] - m * h * KS, top[1] - up * h * KS)
    return tag('chan', P(tip, (*a, *b, *top), (top[0] - side * lap, top[1]), (x - side * lap, y)))


def stem(x, y0, y1, w=V, foot=None, head=None, h=SH):
    """Thân đứng. foot, head = (dài trái, dài phải), 0 = không có chân bên đó."""
    q = [box(x, y0, x + w, y1)]
    for ends, y, up in ((foot, y0, 1), (head, y1, -1)):
        if not ends: continue
        if ends[0]: q.append(claw(x, y, -1, up, ends[0], h))
        if ends[1]: q.append(claw(x + w, y, 1, up, ends[1], h))
    return U(*q)


def wing(xo, y, yi, xs, yt, r=None, w=H):
    """Chân đứng ở đầu tay. Mép ngoài x = xo thẳng đứng; mép trong rời mép trong của tay ở (xs, yi). yt = đầu chân đo trên mẫu; w = bề dày chân gốc, r = chỗ vết cắn gốc chạm chân."""
    s = 1 if xo > xs else -1; u = 1 if yt > yi else -1
    if GOC:
        xi = xo - s * w; yr = yi + u * (abs(xi - xs) * 1.05 if r is None else r)
        return tag('canh', K(xs, y).l(xo, y).l(xo, yt).l(xi, yt).l(xi, yr).vh(xs, yi).p())
    yt += u * EXT; a = math.tan(math.radians(WA)); d = abs(yt - yi)
    return tag('canh', P((xs, y), (xo, y), (xo, yt), (xo - s * a * d * .52, yt - u * d * .52, xs + (xo - xs) * .60, yi, xs, yi)))


def bar_end(xo, y0, y1, xs, lo, hi):
    """Chân đứng ở đầu thanh giữa của E F: hai phía, lên và xuống, chung một mép ngoài."""
    m = (y0 + y1) / 2; return U(wing(xo, m, y0, xs, lo, RB, H + 2), wing(xo, m, y1, xs, hi, RB, H + 2))


SPIKE = 26                                 # đỉnh nhọn vượt đường đầu chữ chừng này. Vòng tròn chỉ vượt 16: mũi ít mực hơn nên phải cao hơn mới trông bằng


def flag(x, top, w=v, L=sl, cut=None, R=46, y=51, rs=22, to=None):
    """Chân đầu thân chữ thường và số 1: nhọn hai đầu, mũi trái và đỉnh trên. Hai vết cắn, trên và dưới. to = nơi vết cắn trên kết thúc, mặc định là đỉnh ở mép phải của thân. Vết trên là vòng tròn đặt trên vai chữ t của mẫu."""
    a = x + (.30 * w if cut is None else cut)
    if GOC:
        y1 = top - y; xl = x - L
        return tag('co', K(x + w, top).l(a, top).vh(a - R, y1, .62).l(xl, y1).l(xl, y1 - H).l(x - rs, y1 - H).hv(x, y1 - H - 24, .6).l(x, top - FLAG).l(x + w, top - FLAG).p())
    ty = top - 66; tip = (x - L - 2, ty); px, py = to or (x + w, top + SPIKE); W, h = px - tip[0], py - ty
    q = [(x + w, top - 30), (px + 20, top - 30), (px + 20, py), (px, py)] if to else [(x + w, top - 20), (px, py)]          # nối vào sừng thì mép trong tới nơi theo phương thẳng đứng
    return tag('co', P(*q, (px - (0 if to else .14 * h), py - (.52 if to else .42) * h, tip[0] + (.56 if to else .54) * W, ty + (.18 if to else .24) * h, *tip), (tip[0] + .52 * L, ty - 8, x, ty - 22, x, ty - 82), (x + w, ty - 82)))


def spur(xo, xi, y, dn=30, top=120):
    """Gót nhọn của b G, xoay nửa vòng là đầu q: mép ngoài xo thẳng đứng xuống tới mũi, dưới đường chân dn; mép trong là một vết cắn lên tới chỗ bụng rời thân (xi, y)."""
    h = y + dn; w = xi - xo; s = 1 if w > 0 else -1
    return tag('moc', P((xo, top), (xo, -dn), (xo + s * .16 * h, -dn + .42 * h, xo + .56 * w, y - .14 * h, xi, y), (xi, top)))


FLAG = 66 + 82                # cờ cao chừng này; thân dừng ở top - FLAG


def cross(y0, y1, ym, thick, thin, tk, tn):
    """X x. Mỗi nét là hai nửa song song, so le ở chỗ cắt: mắt nối lại thành một nét thẳng. thick, thin = ((x trái ở y0, dx/dy), (x trái ở y1, dx/dy)); tk, tn = bề ngang."""
    q = []
    for (lo, up), w in ((thick, tk), (thin, tn)):
        for (x, m), a, b in ((lo, y0, ym + 26), (up, y1, ym - 26)): q.append(P((x, a), (x + w, a), (x + w + m * (b - a), b), (x + m * (b - a), b)))
    return U(*q)


def hwid(w, m): return w * math.hypot(1, m)          # bề ngang của nét chéo dày w, xiên m = dx / dy


def slant(x0, y0, y1, m, w):
    """Nét chéo dày đều, cắt ngang; x0 = mép trái ở y0, trả về hình và bề ngang."""
    a = hwid(w, m); d = m * (y1 - y0); return P((x0, y0), (x0 + a, y0), (x0 + a + d, y1), (x0 + d, y1)), a
