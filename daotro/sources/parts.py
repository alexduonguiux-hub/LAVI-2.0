"""Bảng nét và bộ phận dùng chung. Mọi con số của font nằm ở đây; mỗi vai trò một hình."""
import math
from geom import P, U, D, I, T, mv, soft, S, box

# ---------------------------------------------------------------- khung (1000 / em)
CAP, X, TOP, DESC, OS = 700, 514, 767, -200, 14      # hoa, thường, mặt cờ của b d h k l, chân p q, vòng vượt
RISE = 16                                            # mũi cờ cao hơn mặt cờ
# ---------------------------------------------------------------- bảng nét
V, v = 96, 86                 # thân đứng: hoa, thường
VO, vo = 101, 88              # sườn vòng
H = 21                        # thanh ngang, tay
MT, mt = 24, 20               # đỉnh vòng: hoa, thường
VT = 26                       # thân mảnh của M N U
DV, DT, dv, dt = 95, 25, 84, 23      # nét chéo K M N W X Z k w x z: đậm, mảnh (đo vuông góc)
DV2, DT2, dv2, dt2 = 98, 27, 87, 25 # A V Y v y: chỉ có hai nét chéo quanh một khoảng trắng lớn, nên đậm hơn một chút mới bằng mắt
MUI = 12                      # đầu nét tự do: mọi đầu nét là một nhát cắt vuông góc dày chừng này
# ---------------------------------------------------------------- chân
SL, SO = 92, 110              # chân hoa: bên thường, bên hở
sl, so = 74, 90               # chân thường
SAU = 57                      # vết cắn cao
KC, KF = .66, .76             # tay nắm vết cắn: chân, dưới cờ
E = .5523                     # tay nắm elip thật
KN, KL = .59, .62             # tay nắm vòng: ngoài, lòng
NHON = 36                     # đỉnh của A V W M N: cắt bằng, rộng chừng này
LO = 8                        # đỉnh ấy vượt đường chừng này
VAI = 9                       # góc mỏ C G S s thấp hơn đường hoa (đường x)

TAGS = {}


class K:
    """Một đường viền kín, viết từng đoạn."""
    def __init__(s, x, y): s.q = [(x, y)]
    @property
    def e(s): return s.q[-1][-2:]
    def l(s, *xy):
        for i in range(0, len(xy), 2): s.q.append((xy[i], xy[i + 1]))
        return s
    def c(s, *a): s.q.append(tuple(a)); return s
    def hv(s, x, y, k=KN, j=None):           # rời ngang, tới dọc
        a, b = s.e; j = k if j is None else j; return s.c(a + (x - a) * k, b, x, y - (y - b) * j, x, y)
    def vh(s, x, y, k=KN, j=None):           # rời dọc, tới ngang
        a, b = s.e; j = k if j is None else j; return s.c(a, b + (y - b) * k, x - (x - a) * j, y, x, y)
    def s(s, cs): s.q += S(cs); return s
    def mo(s, yc, xt, yt, w=MUI + 1, k=.60):
        """Mỏ: đang ở góc ngoài (xo, y0), đi thẳng tới nhát cắt yc rồi theo mép trong cong về đỉnh lòng (xt, yt). yc dưới yt là mỏ rủ xuống (a c f r 2 3 6), yc trên yt là mỏ quay lên (j y J 3 5 9)."""
        xo, _ = s.e; d = yt - yc; g = 1 if xo > xt else -1; xi = xo - g * w; s.l(xo, yc, xi, yc); return s.c(xi - g * .14 * abs(d) * .5, yc + d * .52, xt + (xi - xt) * k, yt, xt, yt)
    def om(s, xo, yc, w=MUI + 1, k=.60):
        """Mỏ đi ngược: từ đỉnh lòng ra tới nhát cắt, dừng ở mép ngoài."""
        xt, yt = s.e; d = yt - yc; g = 1 if xo > xt else -1; xi = xo - g * w; return s.c(xt + (xi - xt) * k, yt, xi - g * .14 * d * .5, yc + d * .52, xi, yc).l(xo, yc)
    def p(s): return P(*s.q)


def oval(x0, y0, x1, y1, k=KN):
    x, y = (x0 + x1) / 2, (y0 + y1) / 2; return K(x, y0).hv(x1, y, k).vh(x, y1, k).hv(x0, y, k).vh(x, y0, k).p()


def ring(x0, y0, x1, y1, w, t, w2=None): return D(oval(x0, y0, x1, y1), oval(x0 + w, y0 + t, x1 - (w2 or w), y1 - t, KL))


DOT = 112
def disc(x, y, d=DOT): r = d / 2; return oval(x - r, y - r, x + r, y + r, E)


def vai(x0, y0, x1, y1):
    """Vai mỏ của C G S s: từ đỉnh vòng tới góc mỏ, một cung lồi, không võng."""
    d, h = x1 - x0, y0 - y1; return (x0 + .38 * d, y0, x1 - .31 * d, y1 + .60 * h, x1, y1)


def turn(q):
    pts = [a[-2:] for a in q]; return [pts[i - 1] if len(q[i]) == 2 else (*q[i][2:4], *q[i][0:2], *pts[i - 1]) for i in range(len(q) - 1, 0, -1)]


def back(x0, y0, x1, y1): a = vai(x0, y0, x1, y1); return (a[2], a[3], a[0], a[1], x0, y0)


def duoi(x0, x1, y0, y1, xb, xl, cao, t, gap=0, mu=0):
    """Đuôi j y J: hai mép thân (x0, x1) xuống tới y0, lượn một hơi vào đáy y1, cuối đuôi là mỏ quay lên cao `cao`. t = đáy dày, mu = nét nghiêng (độ, 0 = thân đứng)."""
    a = 270 - mu; o = soft([(x1, y0, a), (xb, y1, 180)], k0=0); it = xb - 4; i = soft([(it, y1 + t, 0), (x0, y0 + gap, a - 180)], k1=0)
    return K(x1, y0).s(o).c(*vai(xb, y1, xl, y1 + VAI)).mo(y1 + cao, it, y1 + t).s(i)


# ---------------------------------------------------------------- chân, cờ, mỏ
def foot(x, y, side, up=1, L=SL, m=0., h=SAU, lap=22):
    """Chân: đáy phẳng trên đường y, đầu cắt đứng dày MUI, mặt trên cong lên thân. x = mép thân ở y, side -1 trái | 1 phải, up 1 chân dưới | -1 chân trên, m = độ xiên của mép thân."""
    t2 = MUI + h; tip = x + side * L; e = x + m * t2
    q = x + m * MUI          # hai tay nắm cùng nhắm vào chỗ mặt chân gặp mép thân, nên vết cắn không phồng ở phía góc nhọn
    return P((tip, y), (tip, y + up * MUI), (tip + (q - tip) * KC, y + up * MUI, e + (q - e) * KC, y + up * (t2 - h * KC), e, y + up * t2), (e - side * lap, y + up * t2), (x - side * lap, y))


def stem(x, y0, y1, w=V, foot_=None, head=None):
    """Thân đứng. foot_, head = (dài trái, dài phải), 0 = bên đó không có chân."""
    q = [box(x, y0, x + w, y1)]
    for ends, y, up in ((foot_, y0, 1), (head, y1, -1)):
        if not ends: continue
        if ends[0]: q.append(foot(x, y, -1, up, ends[0]))
        if ends[1]: q.append(foot(x + w, y, 1, up, ends[1]))
    return U(*q)


def flag(x, y, w=v, L=sl):
    """Cờ đầu thân: mặt trên nằm ngang rồi hất lên RISE ở mép phải, mũi vát 45° cạnh 6; dưới cờ là vết cắn sâu; sườn phải của thân loe 8."""
    r = x + w; return K(x - L, y - MUI).l(x - L, y, x - L + .26 * L, y).c(x - .02 * L + 20, y, r - 34, y + 3, r + 2, y + RISE).l(r + 8, y + RISE - 6).c(r + 2, y - 26, r, y - 70, r, y - 121).l(x, y - 121, x, y - MUI - 77).vh(x - L, y - MUI, KF).p()


FLAG = 100                    # thân dừng ở mặt cờ trừ chừng này


def wing(xo, y, yi, xs, yt, w=MUI + 1):
    """Cánh ở đầu tay E F L T Z 2 5 7: mép ngoài thẳng đứng, đầu cắt ngang rộng w, mép trong một đường cong về tay ở (xs, yi)."""
    s = 1 if xo > xs else -1; d = yi - yt; xi = xo - s * w
    return P((xs, y), (xo, y), (xo, yt), (xi, yt), (xi - s * .14 * abs(d) * .5, yt + d * .52, xs + (xi - xs) * .56, yi, xs, yi))


def hwid(w, m): return w * math.hypot(1, m)


def slant(x0, y0, y1, m, w): a = hwid(w, m); d = m * (y1 - y0); return P((x0, y0), (x0 + a, y0), (x0 + a + d, y1), (x0 + d, y1))


def vee(x, y0, y1, m1, m2, wa, wb, f=NHON):
    """V: nét trái dày wa, nét phải dày wb, gặp nhau ở đáy cắt bằng rộng f. Trả về hình và bốn mép ở đỉnh."""
    h = y1 - y0; a, b = hwid(wa, m1), hwid(wb, m2); xb = x + m1 * h; r = xb + f + m2 * h
    left = I(P((x, y1), (x + a, y1), (xb + a, y0), (xb, y0)), P((xb + f, y0), (r, y1), (x - 9, y1), (x - 9, y0)))
    right = I(P((r - b, y1), (r, y1), (xb + f, y0), (xb + f - b, y0)), P((xb, y0), (x, y1), (r + 9, y1), (r + 9, y0)))
    return U(left, right), (x, x + a, r - b, r)


def cross(y0, y1, ym, thick, thin, tk, tn):
    """X x: nét đậm là một đường thẳng suốt; nét mảnh là hai nửa so le ở chỗ cắt để mắt nối lại thành một nét."""
    q = []
    for (lo, up), w in ((thick, tk), (thin, tn)):
        for (x, m), a, b in ((lo, y0, ym + 20), (up, y1, ym - 20)): q.append(P((x, a), (x + w, a), (x + w + m * (b - a), b), (x + m * (b - a), b)))
    return U(*q)
