"""Dấu tiếng Việt, sừng, đ. Dấu là nêm và nét thon, đầu cắt vuông như mọi đầu nét của font."""
import unicodedata as ud
import numpy as np
from parts import *
import caps, lower
C, L = caps.G, lower.G

M = {}                        # đáy ở y = 0, tâm ở x = 0
M['acute'] = P((-52, 7), (-41, 0), (70, 118), (12, 138))
M['grave'] = T(M['acute'], -1, 0, 0, 1)
M['circumflex'] = P((-122, 9), (-26, 122), (26, 122), (122, 9), (113, 0), (0, 82), (-113, 0))
M['breve'] = K(-116, 112).c(-110, 38, -64, 0, 0, 0).c(64, 0, 110, 38, 116, 112).l(104, 112).c(94, 68, 54, 47, 0, 47).c(-54, 47, -94, 68, -104, 112).p()
M['tilde'] = K(-130, 14).c(-116, 74, -90, 100, -54, 100).c(-12, 100, 18, 56, 60, 56).c(88, 56, 106, 70, 118, 98).l(129, 93).c(116, 36, 92, 8, 54, 8).c(12, 8, -18, 52, -60, 52).c(-88, 52, -106, 38, -119, 9).p()
M['hook'] = K(-50, 98).c(-40, 128, -14, 144, 18, 144).c(56, 144, 80, 124, 80, 94).c(80, 46, 22, 48, 17, 0).l(4, 0).c(4, 50, 28, 62, 28, 92).c(28, 108, 18, 116, 2, 116).c(-14, 116, -28, 110, -39, 94).p()
M['dot'] = disc(0, 0, 96)
HT = {'acute': 138, 'grave': 138, 'circumflex': 122, 'breve': 112, 'tilde': 100, 'hook': 144}
GAPL, GAPC, GAPM = 60, 54, 30
CS = .92

AX = {'a': 172, 'e': 180, 'o': 189, 'u': 236, 'i': lower.A0 + v / 2, 'y': 212, 'A': 260, 'E': 268, 'O': 246, 'U': 279, 'I': caps.A0 + V / 2, 'Y': 266}
BX = {'a': 164, 'e': 194, 'o': 189, 'u': 226, 'i': lower.A0 + v / 2, 'y': 328, 'A': 257, 'E': 268, 'O': 246, 'U': 287, 'I': caps.A0 + V / 2, 'Y': 266}
BASE = {'i': 'dotlessi'}


def fit(p, ta, tb):
    """Một cung bậc ba qua hai đầu của dãy điểm p, theo hai phương cho trước, sát dãy điểm nhất."""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = s / s[-1]
    for _ in range(12):
        B = np.c_[(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3]; R = p - np.outer(B[:, 0] + B[:, 1], p[0]) - np.outer(B[:, 2] + B[:, 3], p[-1])
        a, b = np.linalg.lstsq(np.c_[np.outer(B[:, 1], ta).ravel(), -np.outer(B[:, 2], tb).ravel()], R.ravel(), rcond=None)[0]; c = np.array([p[0], p[0] + a * ta, p[-1] - b * tb, p[-1]])
        d = 3 * ((1 - t) ** 2)[:, None] * (c[1] - c[0]) + 6 * ((1 - t) * t)[:, None] * (c[2] - c[1]) + 3 * (t * t)[:, None] * (c[3] - c[2]); t = np.clip(t + ((p - B @ c) * d).sum(1) / (d * d).sum(1), 0, 1); t[0], t[-1] = 0, 1
    return c.tolist()


def sung(x0, y0, x1, top, w0, w1, a0=36, a1=82, h0=.46, h1=.60):
    """Sừng: một nét bút, mảnh ở gốc, nở đều tới nhát cắt ngang ở đỉnh. Hai mép mỗi bên một cung."""
    u = lambda a: np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); A, B = np.array([x0, y0]), np.array([x1, top]); C1, C2 = A + u(a0) * (x1 - x0) * h0 / u(a0)[0], B - u(a1) * (top - y0) * h1
    t = np.linspace(0, 1, 60)[:, None]; q = (1 - t) ** 3 * A + 3 * (1 - t) ** 2 * t * C1 + 3 * (1 - t) * t * t * C2 + t ** 3 * B; d = 3 * (1 - t) ** 2 * (C1 - A) + 6 * (1 - t) * t * (C2 - C1) + 3 * t * t * (B - C2)
    d /= np.hypot(*d.T)[:, None]; n = np.c_[d[:, 1], -d[:, 0]]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; w = (w0 + (w1 - w0) * s / s[-1])[:, None] / 2; e = []
    for p in (q + n * w, q - n * w): p[-1] = p[-1] + (top - p[-1][1]) / u(a1)[1] * u(a1); e.append(fit(p, u(a0), u(a1)))
    a, b = e; return P(tuple(a[0]), (*a[1], *a[2], *a[3]), tuple(b[3]), (*b[2], *b[1], *b[0]))


# Một nét sừng cho cả bốn chữ, chỉ đặt chỗ khác nhau; chữ hoa to hơn một chút. x = gốc sừng
MS, MSC = 606, 772
sung_t = lambda x: sung(x, 424, x + 72, MS, 22, 56)
sung_h = lambda x: sung(x, 566, x + 80, MSC, 24, 62)
o_sung = lambda: sung_t(300)


def chan_u(x):
    """Chân đầu thân phải của ư: mặt trên phẳng ở vạch x, chạy ngang tới sừng. Không hất mũi."""
    r = x + v; return K(x - sl, X - MUI).l(x - sl, X, r + 10, X, r + 10, X - 40, r, X - 60, r, X - 121, x, X - 121, x, X - MUI - 77).vh(x - sl, X - MUI, KF).p()


G = {}
u2 = lower.x2
ur = caps.UR; G['ohorn'] = U(L['o'], o_sung()); G['uhorn'] = U(lower.u_body, chan_u(u2), sung_t(u2 + v - 26))
G['Ohorn'] = U(C['O'], sung_h(398)); G['Uhorn'] = U(caps.UB, P((ur - 25, CAP), (ur + 18, CAP), (ur + 10, 650), (ur, 585), (ur - 25, 585)), D(sung_h(ur - 24), box(0, 0, ur - VT, 999)))          # mặt chân trên chạy ngang rồi bẻ lên thành sừng
xq = lower.xq
G['dcroat'] = U(L['d'], box(xq - 96, 614, xq + v + 56, 614 + H)); G['Dcroat'] = U(C['D'], box(22, 342, 280, 342 + H))
CODE = {0x1A1: 'ohorn', 0x1B0: 'uhorn', 0x1A0: 'Ohorn', 0x1AF: 'Uhorn', 0x111: 'dcroat', 0x110: 'Dcroat'}
OF = {'ohorn': ('o', 'ohorn'), 'uhorn': ('u', 'uhorn'), 'Ohorn': ('O', 'Ohorn'), 'Uhorn': ('U', 'Uhorn'), 'dcroat': ('d', 'dcroat'), 'Dcroat': ('D', 'D')}      # lớp kerning trái, phải
CMB = {'\u0301': 'acute', '\u0300': 'grave', '\u0302': 'circumflex', '\u0306': 'breve', '\u0303': 'tilde', '\u0309': 'hook', '\u0323': 'dot', '\u031b': 'horn'}
TONE = ['', 'acute', 'grave', 'hook', 'tilde', 'dot']; RT = {b: a for a, b in CMB.items()}


def compose(b, hat, tone):
    """b = chữ gốc, hat = '' circumflex breve horn, tone."""
    up = b.isupper(); src = {**C, **L}; s = CS if up else 1.
    base = G[{'o': 'ohorn', 'u': 'uhorn', 'O': 'Ohorn', 'U': 'Uhorn'}[b]] if hat == 'horn' else src[b if tone == 'dot' else BASE.get(b, b)]          # ị giữ chấm trên
    y = (CAP + GAPC + 6) if up else X + GAPL + 10; ax = AX[b]; q = [base]; put = lambda m, x, yy, k=1.: T(M[m], k, 0, 0, s, x, yy)
    if hat in ('circumflex', 'breve'): q.append(put(hat, ax, y))
    if tone == 'dot': q.append(mv(M['dot'], BX[b], -GAPL - 50))
    elif tone:
        k = (.80 if b == 'i' else .86) if b in 'iI' and tone == 'tilde' else 1.
        if hat == 'breve': q.append(put(tone, ax + (4 if tone == 'acute' else -4 if tone == 'grave' else 0), y + HT['breve'] * s + GAPM - (30 if tone in ('acute', 'grave') else 26 if tone == 'hook' else 4)))
        elif hat == 'circumflex':
            if tone == 'tilde': q.append(put(tone, ax, y + HT[hat] * s + GAPM - 6))
            elif tone == 'grave': q.append(put(tone, ax - 132, y + 84 * s))
            else: q.append(put(tone, ax + 132, y + (84 if tone == 'acute' else 72) * s))
        elif hat == 'horn': q.append(put(tone, ax + {'acute': -12, 'grave': -12, 'hook': -20, 'tilde': -18}[tone], y))
        else: q.append(put(tone, ax + {'acute': 12, 'grave': -14 if b == 'i' else -12}.get(tone, 0), y + (6 if b == 'i' else 0), k))
    return U(*q)


SEQ = {}
for b in 'aeiouyAEIOUY':
    for hat in ('', *({'a': ('circumflex', 'breve'), 'e': ('circumflex',), 'o': ('circumflex', 'horn'), 'u': ('horn',)}.get(b.lower(), ()))):
        for tone in TONE:
            if not hat and not tone: continue
            ch = ud.normalize('NFC', b + (RT[hat] if hat else '') + (RT[tone] if tone else '')); assert len(ch) == 1, ch
            n = 'uni%04X' % ord(ch)
            if hat == 'horn' and not tone: n = CODE[ord(ch)]
            else: G[n] = compose(b, hat, tone); CODE[ord(ch)] = n
            OF[n] = (b, {'o': 'ohorn', 'u': 'uhorn', 'O': 'Ohorn', 'U': 'Uhorn'}[b] if hat == 'horn' else b); SEQ[n] = ch
