"""Dấu tiếng Việt, sừng, đ. Dấu là nét, không phải chân: thon dần nhưng cắt phẳng."""
import unicodedata as ud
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



def fin(r, top, x0, y0, x1, y1, up=.10):
    """Sừng nhọn: một nêm cong. Mép ngoài lồi, từ gốc (x0, y0) ra mép phải r rồi thẳng đứng lên mũi; mép trong là một vết cắn từ mũi xuống (x1, y1). Mũi cùng kiểu mũi đầu thân: mép phải đứng, mép trái lõm.
    up = 0 khi mép trong phải tan vào một đường ngang (đầu thân của Ư)."""
    ym = y0 + (top - y0) * .62; dx, ex, d = r - x0, r - x1, top - y1
    return tag('co', P((x0 - 14, y0 - 10), (x0, y0), (x0 + dx * .62, y0 + (ym - y0) * .05, r, ym - (ym - y0) * .52, r, ym), (r, top), (r - .10 * ex, top - .36 * d, r - .52 * ex, y1 + up * d, x1, y1), (x1 - 14, y1 - 12)))


def round_horn(cx, cy, rx, ry, reach, top, lo=.70, hi=.50):
    """Sừng trên vòng o O: gốc nằm trên mép vòng, từ hi tới lo bán trục ngang, dày một nét mảnh."""
    at = lambda q: (cx + rx * q, cy + ry * math.sqrt(1 - q * q)); a, b = at(lo), at(hi); return fin(cx + rx + reach, top, *a, b[0], b[1] + 2)


MS, MSC = 704, 838             # mũi sừng thường, hoa: cao hơn sừng cắt phẳng 28 và 24 để mắt thấy bằng
G = Tagged()
G['ohorn'] = U(L['o'], horn(360, 490, 676, 104, root=50)); G['uhorn'] = U(lower.u_body, flag(lower.u2, X + OS, to=(lower.u2 + v + 24, 634)), horn(lower.u2 + v, 508, 676, 98, corner=X + OS))          # vết cắn trên của chân đầu thân chạy thẳng vào mép trong của sừng
G['Ohorn'] = U(C['O'], horn(416, 642, 814, 114, 80, 52)); u_ = U(caps.u, claw(80, CAP, -1, -1, 80), claw(178, CAP, 1, -1, 86), claw(440, CAP, -1, -1, 74)); G['Uhorn'] = U(u_, horn(506, 650, 814, 110, 80, corner=CAP))
if not GOC:
    LOG.clear(); G.clear(); [TAGS.pop(k, 0) for k in ('ohorn', 'uhorn', 'Ohorn', 'Uhorn')]
    G['ohorn'] = U(L['o'], round_horn(205, X / 2, 205, X / 2 + OS, 52, MS)); u2, xs = lower.u2, lower.u2 + v
    # ư: vết cắn trên của đầu thân đi một hơi từ mũi trái tới mũi sừng
    r_, tx, ty = xs + 66, u2 - sl - 2, X + OS - 66; W_, h_ = r_ - tx, MS - ty
    top_ = P((r_, MS), (r_ - .10 * W_, MS - .50 * h_, tx + .60 * W_, ty + .17 * h_, tx, ty), (tx + .52 * sl, ty - 8, u2, ty - 22, u2, ty - 82), (xs, ty - 82), (xs, 498), (xs + 38, 503, r_, 540, r_, 626)); tag('co', top_)
    G['uhorn'] = U(lower.u_body, top_)
    G['Ohorn'] = U(C['O'], round_horn(245, CAP / 2, 245, CAP / 2 + OS, 46, MSC, lo=.67, hi=.50))
    G['Uhorn'] = U(caps.u, claw(80, CAP, -1, -1, 80), claw(178, CAP, 1, -1, 86), claw(440, CAP, -1, -1, 74), fin(506 + 74, MSC, 506, 650, 446, CAP, up=0), box(440, 600, 506, CAP))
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
