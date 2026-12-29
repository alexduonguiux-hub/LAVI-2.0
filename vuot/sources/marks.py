"""Dấu tiếng Việt, sừng, đ. Dấu là nét, không phải chân: thon dần nhưng cắt phẳng."""
import unicodedata as ud
import numpy as np
from parts import *
import caps, lower
C, L = caps.G, lower.G

# ---- hình dấu, đáy ở y = 0, tâm ở x = 0
M = {}
M['acute'] = P((-58, 0), (-26, 0), (76, 126), (-14, 126))
M['grave'] = T(M['acute'], -1, 0, 0, 1)
M['circumflex'] = P((-124, 0), (-28, 122), (28, 122), (124, 0), (80, 0), (0, 76), (-80, 0))
M['breve'] = K(-122, 116).c(-116, 36, -66, 0, 0, 0).c(66, 0, 116, 36, 122, 116).l(86, 116).c(76, 68, 46, 45, 0, 45).c(-46, 45, -76, 68, -86, 116).p()
M['tilde'] = K(-136, 12).c(-124, 72, -96, 104, -56, 104).c(-14, 104, 18, 58, 58, 58).c(82, 58, 98, 72, 106, 104).l(136, 104).c(124, 40, 96, 6, 54, 6).c(12, 6, -20, 52, -58, 52).c(-82, 52, -98, 40, -106, 12).p()
M['hook'] = K(-54, 88).l(-8, 88).c(-8, 106, -2, 112, 8, 112).c(20, 112, 26, 105, 26, 94).c(26, 66, -16, 60, -16, 14).l(-16, 0).l(18, 0).l(18, 8).c(18, 38, 74, 44, 74, 92).c(74, 128, 48, 148, 10, 148).c(-32, 148, -54, 128, -54, 100).p()
M['dot'] = disc(0, 0, 100)
HT = {'acute': 126, 'grave': 126, 'circumflex': 122, 'breve': 116, 'tilde': 110, 'hook': 148}
GAPL, GAPC, GAPM = 60, 54, 30                 # khe dấu - chữ thường, dấu - hoa, dấu - dấu
CS = .92                                      # dấu trên chữ hoa thấp hơn

# ---- trục đặt dấu
AX = {'a': 206, 'e': 196, 'o': 205, 'u': 262, 'i': 119, 'y': 252, 'A': 290, 'E': 262, 'O': 245, 'U': 297, 'I': 141, 'Y': 270}
BX = {'a': 206, 'e': 206, 'o': 205, 'u': 252, 'i': 119, 'y': 372, 'A': 303, 'E': 262, 'O': 245, 'U': 294, 'I': 141, 'Y': 271}
BASE = {'i': 'dotlessi'}


def horn(x, y, top, reach=88, w=74, root=58, corner=None):
    """Sừng: rời chữ mỏng một nét mảnh ở (x, y), uốn lên, nở tới w, cắt phẳng ở đỉnh như mọi dấu."""
    r = x + reach
    if corner:                                # mọc từ thân đứng: mép trong về đúng góc trên của thân, không để khe
        d = top - 42 - corner; return K(x - 8, y - root + 8).l(x, y - root + 8).c(x + reach * .62, y - root + 20, r, y - root + 74, r, top - 60).l(r, top).l(r - w, top).l(r - w, top - 42).c(r - w, top - 42 - d * .55, x + (reach - w) * .55, corner + d * .10, x, corner).l(x - 8, corner).p()
    return K(x - 34, y - 6).l(x, y - root + 8).c(x + reach * .62, y - root + 20, r, y - root + 74, r, top - 60).l(r, top).l(r - w, top).l(r - w, top - 42).c(r - w, y + 40, x - 6, y + 14, x - 34, y + 4).p()



def fit(p, ta, tb):
    """Một cung bậc ba qua hai đầu của dãy điểm p, theo hai phương cho trước, sát dãy điểm nhất."""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = s / s[-1]
    for _ in range(12):
        B = np.c_[(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3]; R = p - np.outer(B[:, 0] + B[:, 1], p[0]) - np.outer(B[:, 2] + B[:, 3], p[-1])
        a, b = np.linalg.lstsq(np.c_[np.outer(B[:, 1], ta).ravel(), -np.outer(B[:, 2], tb).ravel()], R.ravel(), rcond=None)[0]; c = np.array([p[0], p[0] + a * ta, p[-1] - b * tb, p[-1]])
        d = 3 * ((1 - t) ** 2)[:, None] * (c[1] - c[0]) + 6 * ((1 - t) * t)[:, None] * (c[2] - c[1]) + 3 * (t * t)[:, None] * (c[3] - c[2]); t = np.clip(t + ((p - B @ c) * d).sum(1) / (d * d).sum(1), 0, 1); t[0], t[-1] = 0, 1
    return c.tolist()


def sung(x0, y0, x1, top, w0, w1, a0=10, a1=80, h0=.62, h1=.58):
    """Sừng: một nét bút. Đường xương đi từ gốc (x0, y0), nằm trong chữ, tới giữa nhát cắt (x1, top), rời chữ theo góc a0, tới đỉnh theo góc a1.
    Nét dày w0 ở gốc, nở đều tới w1 ở đỉnh; đầu cắt ngang. Hai mép mỗi bên một cung, không có đoạn thẳng."""
    u = lambda a: np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); A, B = np.array([x0, y0]), np.array([x1, top]); C1, C2 = A + u(a0) * (x1 - x0) * h0 / u(a0)[0], B - u(a1) * (top - y0) * h1
    t = np.linspace(0, 1, 60)[:, None]; q = (1 - t) ** 3 * A + 3 * (1 - t) ** 2 * t * C1 + 3 * (1 - t) * t * t * C2 + t ** 3 * B; d = 3 * (1 - t) ** 2 * (C1 - A) + 6 * (1 - t) * t * (C2 - C1) + 3 * t * t * (B - C2)
    d /= np.hypot(*d.T)[:, None]; n = np.c_[d[:, 1], -d[:, 0]]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; w = (w0 + (w1 - w0) * s / s[-1])[:, None] / 2; e = []
    for p in (q + n * w, q - n * w): p[-1] = p[-1] + (top - p[-1][1]) / u(a1)[1] * u(a1); e.append(fit(p, u(a0), u(a1)))
    a, b = e; return P(tuple(a[0]), (*a[1], *a[2], *a[3]), tuple(b[3]), (*b[2], *b[1], *b[0]))


def duoi(xs, by, jx, jy, dy, r, top):
    """Mặt dưới của sừng mọc từ chân: một đường liền. Từ thân (xs, by) là vết cắn của chân, tới (xs + jx, jy) thì đổi chiều, thành mép ngoài của sừng, lên (r, top)."""
    x = xs + jx; q = (r - x) * .5; h = (top - jy) * .62
    return [(xs, by), (xs, by + (jy - by) * .6, x - jx * .4, jy - jx * .4 * dy, x, jy), (x + q, jy + q * dy, r - h * .17, top - h, r, top)]


def sung_U(xs, ix, w, top, lean=10):
    """Ư: chân trên bên phải của U chạy ngang tới ix rồi bẻ vuông góc lên thành một đoạn sừng ngắn, đầu cắt phẳng rộng w. Sừng gần như nằm gọn trong bề ngang của chân."""
    return P((xs - 26, 550), *duoi(xs, 560, 44, 644, .90, ix + lean + w, top), (ix + lean, top), (ix, CAP), (xs - 26, CAP))


def sung_u(x, w, top, lean=10):
    """ư: như Ư, trên chân đầu thân. Mặt trên đi từ mũi trái, thoải dần tới gần ngang rồi bẻ lên. x = mép trái của thân."""
    xs, tx, ty = x + v, x - sl - 2, X + OS - 66; ix, iy = xs + 14, 550; d = ix - tx
    return P((x, ty - 82), (xs, ty - 102), *duoi(xs, 412, 38, 496, .95, ix + lean + w, top), (ix + lean, top), (ix, iy), (ix - .4 * d, iy - .064 * d, tx + .35 * d, ty + .126 * d, tx, ty), (tx + .52 * sl, ty - 8, x, ty - 22, x, ty - 82))


MS, MSC = 622, 768             # đầu sừng thường, hoa
o_sung = lambda: sung(336, 446, 408, MS, 46, 62, a0=30, a1=82, h0=.50, h1=.60)
G = Tagged()
G['ohorn'] = U(L['o'], horn(360, 490, 676, 104, root=50)); G['uhorn'] = U(lower.u_body, flag(lower.u2, X + OS, to=(lower.u2 + v + 24, 634)), horn(lower.u2 + v, 508, 676, 98, corner=X + OS))          # vết cắn trên của chân đầu thân chạy thẳng vào mép trong của sừng
G['Ohorn'] = U(C['O'], horn(416, 642, 814, 114, 80, 52)); u_ = U(caps.u, claw(80, CAP, -1, -1, 80), claw(178, CAP, 1, -1, 86), claw(440, CAP, -1, -1, 74)); G['Uhorn'] = U(u_, horn(506, 650, 814, 110, 80, corner=CAP))
if not GOC:
    # ư Ư: chân trên bên phải bẻ lên thành sừng ngắn. ơ Ơ: không có chân, sừng là một nét bút dựng đứng từ vai vòng. Cả bốn chỉ rộng hơn chữ gốc chút ít
    LOG.clear(); G.clear(); [TAGS.pop(k, 0) for k in ('ohorn', 'uhorn', 'Ohorn', 'Uhorn')]
    G['ohorn'] = U(L['o'], o_sung()); G['uhorn'] = U(lower.u_body, sung_u(lower.u2, 60, MS))
    G['Ohorn'] = U(C['O'], sung(404, 574, 482, MSC, 49, 67, a0=30, a1=82, h0=.50, h1=.60)); G['Uhorn'] = U(caps.u, claw(80, CAP, -1, -1, 80), claw(178, CAP, 1, -1, 86), claw(440, CAP, -1, -1, 74), sung_U(506, 534, 60, MSC))
xq = lower.xq
GOC or tag('co', P((xq + v, 662), (xq + v, ASC + SPIKE), (xq + v - 18, ASC - 24, xq + 28, 671, xq - 50, 668), (xq - 50, 662)))
G['dcroat'] = U(stem(xq, 60, 660, v), P((xq + v, 650), (xq + v, ASC + SPIKE), (xq + v - 18, ASC - 24, xq + 28, 671, xq - 50, 668), (xq - 50, 650)), lower.dbw, P((xq, 70), (xq, 50), (xq + 20, 0), (xq + v, 0), (xq + v, 70)), claw(xq + v, 0, 1, 1, sl, sh), bar(xq - 112, xq + v + 62, 618))
G['Dcroat'] = U(C['D'], bar(16, 262, 332))
CODE = {0x1A1: 'ohorn', 0x1B0: 'uhorn', 0x1A0: 'Ohorn', 0x1AF: 'Uhorn', 0x111: 'dcroat', 0x110: 'Dcroat'}
OF = {'ohorn': ('o', 'ohorn'), 'uhorn': ('u', 'uhorn'), 'Ohorn': ('O', 'Ohorn'), 'Uhorn': ('U', 'Uhorn'), 'dcroat': ('d', 'dcroat'), 'Dcroat': ('D', 'D')}      # lớp kerning trái, phải
CMB = {'\u0301': 'acute', '\u0300': 'grave', '\u0302': 'circumflex', '\u0306': 'breve', '\u0303': 'tilde', '\u0309': 'hook', '\u0323': 'dot', '\u031b': 'horn'}
TONE = ['', 'acute', 'grave', 'hook', 'tilde', 'dot']; RT = {b: a for a, b in CMB.items()}


def compose(b, hat, tone):
    """b = chữ gốc, hat = '' circumflex breve horn, tone."""
    up = b.isupper(); src = {**C, **L}; s = CS if up else 1.
    base = G[{'o': 'ohorn', 'u': 'uhorn', 'O': 'Ohorn', 'U': 'Uhorn'}[b]] if hat == 'horn' else src[BASE.get(b, b)]
    y = (CAP if up else X) + (OS if b in 'oOaeu' else 0) * (0 if b == 'u' else 1) + (GAPC if up else GAPL); y = max(y, (CAP + GAPC + 4) if up else (X + GAPL + 8)); ax = AX[b]; q = [base]
    put = lambda m, x, yy, k=1.: T(M[m], k, 0, 0, s, x, yy)
    if hat in ('circumflex', 'breve'): q.append(put(hat, ax, y))
    if tone == 'dot': q.append(mv(M['dot'], BX[b], -GAPL - 50 - (0 if up else 6)))
    elif tone:
        k = (.80 if b == 'i' else .86) if b in 'iI' and tone == 'tilde' else 1.
        if hat == 'breve': q.append(put(tone, ax, y + (HT['breve'] * s) + GAPM - (14 if tone in ('acute', 'grave') else 6)))
        elif hat == 'circumflex':
            if tone == 'tilde': q.append(put(tone, ax, y + HT[hat] * s + GAPM - 4))
            elif tone == 'grave': q.append(put(tone, ax - 150, y + 86 * s))
            else: q.append(put(tone, ax + (152 if tone == 'acute' else 150), y + (86 if tone == 'acute' else 72) * s))
        elif hat == 'horn': q.append(put(tone, ax - (14 if tone in ('hook', 'tilde') else 8), y))
        else: i = b == 'i'; q.append(put(tone, ax + {'acute': 12, 'grave': -28 if i else -12, 'tilde': 6 if i else 0}.get(tone, 0), y + (8 if i else 0), k))          # i: tránh đỉnh nhọn của thân
    return U(*q)


SEQ = {}
for b in 'aeiouyAEIOUY':
    for hat in ('', *({'a': ('circumflex', 'breve'), 'e': ('circumflex',), 'o': ('circumflex', 'horn'), 'u': ('horn',)}.get(b.lower(), ()))):
        for tone in TONE:
            if not hat and not tone: continue
            seq = b + (RT[hat] if hat else '') + (RT[tone] if tone else ''); ch = ud.normalize('NFC', seq)
            if len(ch) > 1: raise SystemExit(seq)
            n = 'uni%04X' % ord(ch)
            if hat == 'horn' and not tone: n = CODE[ord(ch)]
            else: G[n] = compose(b, hat, tone); CODE[ord(ch)] = n
            OF[n] = (b, {'o': 'ohorn', 'u': 'uhorn', 'O': 'Ohorn', 'U': 'Uhorn'}[b] if hat == 'horn' else b); SEQ[n] = ch
