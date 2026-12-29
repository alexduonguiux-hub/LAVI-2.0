"""Dấu tiếng Việt, sừng, đ và chữ Latin mở rộng. Dấu là nêm và nét thon, đầu cắt vuông."""
import unicodedata as ud
from parts import *
import caps, lower
C, L = caps.G, lower.G

M = {}                        # đáy ở y = 0, tâm ở x = 0
M['acute'] = P((-46, 8), (-34, 0), (74, 116), (18, 140)); M['grave'] = T(M['acute'], -1, 0, 0, 1)
M['circumflex'] = P((-124, 10), (-26, 126), (26, 126), (124, 10), (114, 0), (0, 82), (-114, 0)); M['caron'] = T(M['circumflex'], 1, 0, 0, -1, 0, 126)
M['breve'] = net([(-112, 112, 282), (0, 24, 0), (112, 112, 78)], (12, 46, 12))
M['tilde'] = net([(-122, 16, 66), (-58, 76, 0), (58, 36, 0), (122, 96, 66)], (12, 42, 42, 12))
M['hook'] = net([(-46, 100, 62), (16, 130, 0), (60, 92, 270), (8, 0, 262)], (11, 24, 38, 13))
M['dot'] = disc(0, 0, 104); M['dieresis'] = U(disc(-78, 54, 104), disc(78, 54, 104)); M['ring'] = D(disc(0, 70, 140), oval(-41, 20, 41, 120, .5523))
M['cedilla'] = net([(4, 14, 262), (44, -76, 270), (-44, -138, 190)], (22, 46, 11))
HT = {'acute': 140, 'grave': 140, 'circumflex': 126, 'breve': 112, 'tilde': 98, 'hook': 142}
GAPL, GAPC, GAPM = 52, 50, 30
CS = .92

IX = lower.A0 + v / 2; IC = caps.A0 + V / 2; YC = caps.ys + V / 2; AC = 270
AX = {'a': 158, 'e': 168, 'o': 181, 'u': 252, 'i': IX - 10, 'y': 242, 'n': 262, 'c': 172, 'A': AC, 'E': 268, 'O': 253, 'U': 278, 'I': IC, 'Y': YC, 'N': 268, 'C': 250}
BX = {'a': 150, 'e': 176, 'o': 181, 'u': 250, 'i': IX - 5, 'y': 336, 'A': AC, 'E': 274, 'O': 253, 'U': 278, 'I': IC, 'Y': YC}
BASE = {'i': 'dotlessi'}

# Sừng: mặt serif chạy ngang, bẻ cong lên rồi nở tới nhát cắt xiên như râu g. Gốc nằm đúng mặt trên của serif. Một nét cho cả bốn chữ, chữ hoa to hơn một chút
def sung(x, mat, dx, dy, w0, w1, dan=0, vai=None):
    """x = chỗ bắt đầu cong, mat = độ cao mặt serif, dan = đoạn ngang dẫn vào từ bên trái; vai = (x, tâm, nửa rộng, nửa cao): mép trên trượt êm từ vòng O ra."""
    y = mat - w0 / 2; k = 1.12; p = net([(x, y, 1), (x + dx, y + dy, 92), (x + dx - 1, y + dy + 22, 93)], (w0, w1, w1 + 2)); u = x + dx + w1 / 2; z = mat + dy - w0 / 2; p = I(p, P((x - 5, mat - 99), (x + 300, mat - 99), (x + 300, z + .15 * (x + 300 - u) + 6), (x - 5, z + .15 * (x - 5 - u) + 6)))
    q = [p, box(x - dan, mat - w0, x + 1, mat)] if dan else [p]
    if vai: a, c, rx, ry = vai; s = math.sqrt(1 - ((a - c) / rx) ** 2); yo = mat_o(vai); q.append(K(a, yo).t(math.degrees(math.atan2(-ry * (a - c), rx * rx * s)), x + 1, mat, 0).l(x + 1, mat - w0, a, yo - 13).p())
    return U(*q)


def mat_o(v_): a, c, rx, ry = v_; top = X + os_ if ry < 300 else CAP + OS; return top - ry + ry * math.sqrt(1 - ((a - c) / rx) ** 2)


SGT, SGH = (74, 130, 25, 50), (86, 124, 27, 58)
G = {}
u2, ur = lower.u2, caps.UR
G['ohorn'] = U(L['o'], sung(278, X, *SGT, vai=(206, 181, 181, 251))); G['uhorn'] = U(L['u'], sung(u2 + v - 8, X, *SGT, dan=30))
G['Ohorn'] = U(C['O'], sung(378, CAP, *SGH, vai=(286, 253, 253, 360))); G['Uhorn'] = U(caps.UB, sung(ur - 4, CAP, *SGH, dan=20))
xq = lower.xd
G['dcroat'] = U(L['d'], box(xq - 104, 560, xq + v + 58, 560 + H)); G['Dcroat'] = U(C['D'], box(20, 338, 292, 338 + H))
CODE = {0x1A1: 'ohorn', 0x1B0: 'uhorn', 0x1A0: 'Ohorn', 0x1AF: 'Uhorn', 0x111: 'dcroat', 0x110: 'Dcroat'}
OF = {'ohorn': ('o', 'ohorn'), 'uhorn': ('u', 'uhorn'), 'Ohorn': ('O', 'Ohorn'), 'Uhorn': ('U', 'Uhorn'), 'dcroat': ('d', 'dcroat'), 'Dcroat': ('D', 'D')}      # lớp kerning trái, phải
CMB = {'\u0301': 'acute', '\u0300': 'grave', '\u0302': 'circumflex', '\u0306': 'breve', '\u0303': 'tilde', '\u0309': 'hook', '\u0323': 'dot', '\u031b': 'horn', '\u0308': 'dieresis', '\u030a': 'ring'}
TONE = ['', 'acute', 'grave', 'hook', 'tilde', 'dot']; RVS = {b: a for a, b in CMB.items()}


def compose(b, hat, tone):
    """b = chữ gốc, hat = '' circumflex breve horn, tone."""
    up = b.isupper(); src = {**C, **L}; s = CS if up else 1.
    base = G[{'o': 'ohorn', 'u': 'uhorn', 'O': 'Ohorn', 'U': 'Uhorn'}[b]] if hat == 'horn' else src[b if tone == 'dot' else BASE.get(b, b)]          # ị giữ chấm trên
    y = (CAP + GAPC + 6) if up else X + GAPL + 10; ax = AX[b]; q = [base]; put = lambda m, x, yy, k=1.: T(M[m], k, 0, 0, s, x, yy)
    if hat in ('circumflex', 'breve'): q.append(put(hat, ax, y))
    if tone == 'dot': q.append(mv(M['dot'], BX[b], -120))
    elif tone:
        k = (.80 if b == 'i' else .86) if b in 'iI' and tone in ('tilde', 'dieresis') else 1.
        if hat == 'breve': q.append(put(tone, ax + (4 if tone == 'acute' else -4 if tone == 'grave' else 0), y + HT['breve'] * s + GAPM - (30 if tone in ('acute', 'grave') else 26 if tone == 'hook' else 2)))
        elif hat == 'circumflex':
            if tone == 'tilde': q.append(put(tone, ax, y + HT[hat] * s + GAPM - 6))
            elif tone == 'grave': q.append(put(tone, ax - 130, y + 88 * s))
            else: q.append(put(tone, ax + 132, y + (88 if tone == 'acute' else 72) * s))
        elif hat == 'horn': q.append(put(tone, ax + {'acute': -12, 'grave': -14, 'hook': -22, 'tilde': -20}[tone], y))
        else: q.append(put(tone, ax + {'acute': 10, 'grave': -2 if b == 'i' else -12}.get(tone, 0), y + (6 if b == 'i' else 0), k))
    return U(*q)


SEQ = {}


def them(b, hat, tone):
    ch = ud.normalize('NFC', b + (RVS[hat] if hat else '') + (RVS[tone] if tone else '')); assert len(ch) == 1, ch
    n = 'uni%04X' % ord(ch)
    if hat == 'horn' and not tone: n = CODE[ord(ch)]
    else: G[n] = compose(b, hat, tone); CODE[ord(ch)] = n
    OF[n] = (b, {'o': 'ohorn', 'u': 'uhorn', 'O': 'Ohorn', 'U': 'Uhorn'}[b] if hat == 'horn' else b); SEQ[n] = ch


for b in 'aeiouyAEIOUY':
    for hat in ('', *({'a': ('circumflex', 'breve'), 'e': ('circumflex',), 'o': ('circumflex', 'horn'), 'u': ('horn',)}.get(b.lower(), ()))):
        for tone in TONE:
            if hat or tone: them(b, hat, tone)
for b, ts in {'a': ('dieresis', 'ring'), 'e': ('dieresis',), 'i': ('dieresis',), 'o': ('dieresis',), 'u': ('dieresis',), 'y': ('dieresis',), 'n': ('tilde', 'acute')}.items():
    for t in ts: them(b, '', t); them(b.upper(), '', t)
for b in 'iuIU': them(b, 'circumflex', '')

# ---------------------------------------------------------------- Latin khác, tiền tệ, chữ ghép
def rieng(ch, p, l, r): n = 'uni%04X' % ord(ch); G[n] = p; CODE[ord(ch)] = n; OF[n] = (l, r); return n


rieng('ç', U(L['c'], mv(M['cedilla'], 176, 0)), 'c', 'c'); rieng('Ç', U(C['C'], mv(M['cedilla'], 252, 0)), 'C', 'C')
rieng('ø', U(L['o'], P((26, -52), (56, -52), (336, X + 52), (306, X + 52))), 'o', 'o'); rieng('Ø', U(C['O'], P((60, -58), (92, -58), (446, CAP + 58), (414, CAP + 58))), 'O', 'O')
es = lower.OW - vo + 1; rieng('œ', U(L['o'], mv(L['e'], es, 0)), 'o', 'e')
ea = lower.ax; rieng('æ', U(I(L['a'], P((-20, -40), (ea, -40), (ea, 66), (ea + 34, 98), (ea + 82, 98), (ea + 82, 600), (-20, 600))), D(mv(L['e'], ea, 0), box(-50, -50, ea - 40, 600))), 'a', 'e')
def e_tho(x, trai=0): return U(than(x, 0, CAP, V), chan(x, 0, V, trai, 0) if trai else None, mv(U(mo(caps.b + 240, caps.b - 9, CAP, CAP - caps.MO, 1, H, 142), mo(caps.b + 250, caps.b - 9, 0, caps.MO + 8, 1, H, 152, up=-1), caps.giua(caps.b + 168)), x - caps.A0, 0))
xe = 336; ma_ = .40; rieng('Æ', U(e_tho(xe, 78), P((76, 0), (76 + 32, 0), (76 + 32 + ma_ * CAP, CAP), (76 + ma_ * CAP, CAP)), I(box(100, 232, xe + 9, 232 + H), P((76, 0), (900, 0), (900, CAP), (76 + ma_ * CAP, CAP))), chanx(76, 108, 0, ma_, 76, 84)), 'A', 'E')
rieng('Œ', U(e_tho(300), D(K(320, 0).l(256, 0).hv(0, 350).vh(256, CAP).l(320, CAP).p(), K(300, H).l(256, H).hv(VO, 350, .60, KN).vh(256, CAP - H, KN, .60).l(300, CAP - H).p())), 'O', 'E')
A0, b_ = lower.A0, lower.b
rieng('ß', U(chan(A0, 0, v, sl, 0), K(A0, 0).l(A0, 548).vh(240, TOP + 4, .59).hv(344, 594).to(270, (286, 408, 214), k0=None).to(334, (416, 164, 270)).vh(300, Y0_ := -os_).ke(180, 214, 42, 180 - goc(86, 50, .86)).l(222, 50).ke(360 - goc(68, 32, .86), 290, 18, 0).hv(416 - vo, 160)
               .to(90, (232, 398, 142)).to(62, (344 - 78, 584, 90)).vh(236, TOP - 22, KN, .62).hv(b_, 556, .62, KN).l(b_, 0).p()), 'b', 's')
TT = {}
TT['sterling'] = U(K(332, 512).l(344, 512, 340, 664).to(154, (212, Y_ := CAP + OS, 180), (46, 548, 270), (92, 330, 278), (20, 8, 236), free={(2, 1)}).l(20, 0).to(20, (120, 28, 0), (292, -10, 0), (392, 152, 74)).l(382, 156).to(240, (296, 84, 180), (132, 96, 188), (74, 66, 214)).to(52, (170, 330, 98), (134, 556, 92), (212, Y_ - 27, 0), (332, 512, 280), k0=None, free={(2, 1)}).p(), box(0, 318, 290, 318 + H))
TT['Euro'] = U(I(mv(C['C'], 52, 0), box(0, -40, 600, 800)), box(0, 398, 372, 398 + H), box(0, 296, 352, 296 + H))
TT['yen'] = U(C['Y'], box(caps.ys - 96, 236, caps.ys + V + 96, 236 + H), box(caps.ys - 96, 140, caps.ys + V + 96, 140 + H))
TT['dong'] = U(G['dcroat'], box(20, -112, xq + v, -112 + H))
G.update({k: p for k, p in TT.items()})
