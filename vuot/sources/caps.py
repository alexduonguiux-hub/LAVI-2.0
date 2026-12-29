"""Chữ hoa."""
from parts import *

G = Tagged()


def _(name, p): G[name] = p; return p


def turn(q):
    """Một đoạn đường viền, đi ngược chiều, bỏ điểm đầu."""
    pts = [a[-2:] for a in q]; return [pts[i - 1] if len(q[i]) == 2 else (*q[i][2:4], *q[i][0:2], *pts[i - 1]) for i in range(len(q) - 1, 0, -1)]


def back(x0, y0, x1, y1):
    """Vai mỏ đi ngược: từ góc mỏ về đỉnh vòng."""
    a = vai(x0, y0, x1, y1); return (a[2], a[3], a[0], a[1], x0, y0)


def lobe(x, y0, y1, xo, xi, t=H, rx=None, r=None):
    """Bụng B D P R: ngoài là nửa elip, lòng là khe thẳng bo hai góc."""
    cy = (y0 + y1) / 2; rx = rx or 235; r = r or 112; c = xo - rx
    out = K(x, y0).l(c, y0).hv(xo, cy).vh(c, y1).l(x, y1).p()
    ci = c - 14
    if not GOC: a, b = bau(xi - ci, y1 - t - cy); return out, K(x - 1, y0 + t).l(ci, y0 + t).hv(xi, cy, a, b).vh(ci, y1 - t, b, a).l(x - 1, y1 - t).p()
    inn = K(x - 1, y0 + t).l(xi - r, y0 + t).hv(xi, y0 + t + r).l(xi, y1 - t - r).vh(xi - r, y1 - t).l(x - 1, y1 - t).p()
    return out, inn


# ---- thân đứng
_('H', U(stem(92, 0, CAP, foot=(SL, SL), head=(SL, SL)), stem(422, 0, CAP, foot=(SL, SL), head=(SL, SL)), bar(190, 422, 332)))
_('I', stem(92, 0, CAP, foot=(SL, SL), head=(SL, SL)))
_('T', U(stem(207, 0, CAP, foot=(110, 110)), arm(150, 360, CAP - H), wing(0, CAP, CAP - H, 168, 456), wing(502, CAP, CAP - H, 340, 456)))
_('E', U(stem(92, 0, CAP, foot=(SL, 0), head=(SL, 0)), arm(180, 332, CAP - H), wing(481, CAP, CAP - H, 316, 474, 122, 53), arm(180, 332, 0), wing(492, 0, H, 320, 226, 122, 52),
         bar(180, 300, 342), bar_end(347, 342, 342 + H, 272, 250, 492)))
_('F', U(stem(92, 0, CAP, foot=(SL, SO), head=(SL, 0)), arm(180, 332, CAP - H), wing(481, CAP, CAP - H, 316, 474, 122, 53), bar(180, 310, 323), bar_end(360, 323, 323 + H, 284, 213, 472)))
_('L', U(stem(92, 0, CAP, foot=(SL, 0), head=(SL, SO)), arm(180, 300, 0), wing(450, 0, H, 278, 276, 130)))

# ---- vòng
O_ = oval(0, -OS, 490, CAP + OS)
_('O', D(O_, slot(VO, -OS + H + 2, 490 - VO, CAP + OS - H - 2, 154)))
o_, i_ = lobe(180, 0, CAP, 524, 524 - VO, rx=244, r=142); _('D', U(D(o_, i_), stem(92, 0, CAP, foot=(SL, 0), head=(SL, 0))))
o_, i_ = lobe(180, 248, CAP, 502, 502 - 109, rx=234, r=114); _('P', U(D(o_, i_), stem(92, 0, CAP, foot=(SL, SO), head=(SL, 0))))
o1, i1 = lobe(180, 339, CAP, 464, 464 - 101, rx=226, r=104); o2, i2 = lobe(180, 0, 339 + H, 506, 506 - 101, rx=226, r=114)
_('B', U(D(U(o1, o2), i1, i2), stem(92, 0, CAP, foot=(SL + 6, 0), head=(SL + 6, 0))))

# ---- R: chân là một thân đứng rơi từ bụng, đuôi hất lên thành mũi
o1, i1 = lobe(180, 309, CAP, 488, 488 - 109, rx=242, r=112)
leg = (K(246, 309).hv(330, 214, .60).l(330, 104).vh(440, -OS).hv(546, 110).moc(544, 496, 248, 459, 54).hv(420, 104).l(420, 236)
       .c(420, 300, 396, 336, 340, 352).l(246, 359).p())
_('R', U(D(o1, i1), leg, stem(92, 0, CAP, foot=(SL, 80), head=(SL, 0))))

# ---- U J
kv0 = (BY, BX)
u = K(80, CAP).l(80, 226).vh(297, -OS, .60).hv(506, 226, .60).l(506, CAP).l(506 - VT, CAP).l(506 - VT, 210 if GOC else 262).vh(309, H + 1, *((.64, .60) if GOC else kv0)).hv(178, 210 if GOC else 262, *((.60, .64) if GOC else (BX, BY))).l(178, CAP).p()
_('U', U(u, claw(80, CAP, -1, -1, 80), claw(178, CAP, 1, -1, 86), claw(440, CAP, -1, -1, 74), claw(506, CAP, 1, -1, 86)))
j = K(230 + 92, CAP).l(322, 160).vh(166, -OS).hv(0, 156).moc(0, 55, 338, 142, 61).hv(228 if GOC else 230, 160 if GOC else 214, *((E, E) if GOC else (BX, BY))).l(230, CAP).p()
_('J', U(j, claw(230, CAP, -1, -1, 190), claw(322, CAP, 1, -1, 74)))

# ---- C G S: đầu trên là cánh vuốt, đầu dưới của C là nét mảnh vuốt lên
TI = CAP + OS - H - 2          # đỉnh lòng của vòng hoa
t1, b1, t2, b2 = (232, 248, 232, 230) if GOC else (pole(VO - 2, CAP / 2, 419, TI, 112), pole(VO - 2, CAP / 2, 427, 54, 142), pole(VO, CAP / 2, 429, TI, 112), pole(VO, CAP / 2, 352, 44, .45 * 146))
ko, kv = ((E, E), (E, E)) if GOC else ((BX, BY), (BY, BX))
c = (K(427, 275).c(427, 90, 350, -OS, 238, -OS)
     .hv(0, CAP / 2).vh(226 if GOC else 242, CAP + OS))
c = ((c.c(274, CAP + OS, 312, CAP, 360, CAP).l(419, CAP) if GOC else c.c(*vai(242, CAP + OS, 419, CAP - VAI))).mo(369, 466, 228 if GOC else t1, TI)
     .hv(VO - 2, 512 if GOC else CAP / 2, *ko).l(VO - 2, 210 if GOC else CAP / 2).vh(b1, 54, *kv).com(427, 381, 275, 330, 54, 381, 120).p())
_('C', c)
g = (K(352, 190).l(384, 190).l(384, 76).l(362, 76).c(336, 36, 290, -OS, 222, -OS)
     .hv(0, CAP / 2).vh(226 if GOC else 246, CAP + OS))
g = ((g.c(276, CAP + OS, 318, CAP, 368, CAP).l(429, CAP) if GOC else g.c(*vai(246, CAP + OS, 429, CAP - VAI))).mo(379, 466, t2, TI)
     .hv(VO, 512 if GOC else CAP / 2, *ko).l(VO, 190 if GOC else CAP / 2).vh(b2, 44, *kv).hv(352, 190, *((E, E) if GOC else (.60, .55))).p())
_('G', U(g, P((352, 76), (368, 76), (412, 0), (450, 0), (450, 341), (352, 341)) if GOC else U(box(352, 76, 450, 341), spur(450, 362, 76, 30, 200)), claw(352, 341, -1, -1, 112), claw(450, 341, 1, -1, 49)))

# ---- nét chéo
m = .328; aT, aV = hwid(DT, m), hwid(DV, m); xl, xr = 52, 52 + 2 * 0
_('A', None)
base = 566 + 10                                                                                     # mép phải nét đậm ở chân dòng
thick, _w = slant(base - aV, 0, CAP, -m, DV); thin, _w = slant(52, 0, (base - aV - 52) / (2 * m), m, DT)
ax = base - aV - m * CAP                                                                              # mép trái nét đậm ở đỉnh
G['A'] = U(thick, thin, bar(52 + m * 307 + 20, base - aV - m * 257 + 40, 257),
           claw(52, 0, -1, 1, 41, SH, m), claw(52 + aT, 0, 1, 1, 112, SH, m), claw(base - aV, 0, -1, 1, 112, SH, -m), claw(base, 0, 1, 1, 41, SH, -m))


def vee(x, y0, y1, m1, m2, wa, wb, foot=62):
    """Hai nét chéo gặp nhau ở đáy cắt bằng; trả về hình và bốn mép ở đỉnh."""
    h = y1 - y0; a, b = hwid(wa, m1), hwid(wb, m2); xb = x + m1 * h; r = xb + foot + m2 * h
    left = I(P((x, y1), (x + a, y1), (xb + a, y0), (xb, y0)), P((xb + foot, y0), (r, y1), (x - 9, y1), (x - 9, y0)))
    right = I(P((r - b, y1), (r, y1), (xb + foot, y0), (xb + foot - b, y0)), P((xb, y0), (x, y1), (r + 9, y1), (r + 9, y0)))
    return U(left, right), (x, x + a, r - b, r)


q, e = vee(54, 0, CAP, .300, .290, DV, DT + 2)
_('V', U(q, claw(e[0], CAP, -1, -1, 45, SH, .3), claw(e[1], CAP, 1, -1, 108, SH, .3), claw(e[2], CAP, -1, -1, 104, SH, -.290), claw(e[3], CAP, 1, -1, 46, SH, -.290)))
q, e = vee(54, 0, CAP, .252, .247, DV, DT, 60); dx = e[3] - e[1]; a2 = e[0] + dx                      # đỉnh giữa dựng như đỉnh A: nét mảnh chui vào nét đậm, cắt bằng
q1 = D(q, P((a2, CAP), (a2 + .252 * 300, CAP - 300), (a2 + 400, CAP - 300), (a2 + 400, CAP + 9), (a2 - 60, CAP + 9), (a2 - 60, CAP - 60)))
_('W', U(q1, mv(q, dx), claw(e[0], CAP, -1, -1, 45, SH, .252), claw(e[1], CAP, 1, -1, 92, SH, .252), claw(e[2] + dx, CAP, -1, -1, 98, SH, -.247), claw(e[3] + dx, CAP, 1, -1, 46, SH, -.247)))

n = .530; wn = hwid(DV, n)
_('N', U(stem(92, 0, CAP, VT, foot=(SL, SL), head=(SL, 0)), D(slant(424, 0, CAP, -n, DV)[0], box(-200, 0, 92, CAP)), stem(432, 0, CAP, VT, head=(SL, SL))))     # gót phải là chính nét chéo cắt ở chân dòng

mm = .290; a, b = hwid(DV - 3, mm), hwid(H, .272); y0 = 112; tl, tr = 118, 118 + 2 * mm * (CAP - y0) + 62
m2 = .272; q, e = vee(tl, y0, CAP, mm, m2, DV - 3, H, 62); tr = e[3]
_('M', U(q, stem(92, 0, CAP, 60, foot=(SL, 72), head=(SL, 0)), stem(476, 0, CAP, V, foot=(SL, 74), head=(0, SL)), box(tl - 10, CAP - 30, tl + 40, CAP), P((tr - b, CAP), (tr - b - m2 * 40, CAP - 40), (500, CAP - 40), (500, CAP))))

kx = .79; wk = hwid(DT, kx); lx = .515; wl = hwid(DV, lx)
ka, w_ = slant(298 - kx * 260, 240, CAP, kx, DT); at = 298 + kx * 200; ka = D(ka, box(-300, 0, 130, CAP))
leg, w_ = slant(438, 0, 520, -lx, DV); ln = lambda y: 298 + (y - 500) * kx + wk / 2                    # đường giữa của tay: chân mọc từ đó
leg = D(leg, P((ln(100), 100), (ln(CAP), CAP), (-400, CAP), (-400, 100)))
_('K', U(stem(92, 0, CAP, foot=(SL, SL), head=(SL, SL)), ka, leg, claw(438 + wl, 0, 1, 1, 58, SH, -lx), claw(at, CAP, -1, -1, 112, SH, -kx), claw(at + wk, CAP, 1, -1, 30, 70, -kx)))

a, b = 106, 64; b0, b1, t0, t1 = 416, 43, 34, 428            # mép trái: đậm ở chân, đậm ở đỉnh, mảnh ở chân, mảnh ở đỉnh
_('X', U(cross(0, CAP, 350, ((b0, -.513), (b1, -.520)), ((t0, .515), (t1, .497)), a, b),
          claw(b1, CAP, -1, -1, 26, SH, .52), claw(b1 + a, CAP, 1, -1, 115, SH, .52), claw(t1, CAP, -1, -1, 114, SH, -.497), claw(t1 + b, CAP, 1, -1, 32, SH * .8, -.497),
          claw(t0, 0, -1, 1, 30, SH * .8, .515), claw(t0 + b, 0, 1, 1, 121, SH, .515), claw(b0, 0, -1, 1, 122, SH, -.513), claw(b0 + a, 0, 1, 1, 30, SH, -.513)))

y1, y2 = .443, .436; a, b = hwid(DV - 2, y1), hwid(DT - 3, y2); yj = 285; sx = 223
lft = P((sx - y1 * (CAP - yj), CAP), (sx - y1 * (CAP - yj) + a, CAP), (sx + V, yj), (sx + V, yj - 40), (sx, yj - 40), (sx, yj))
rx_ = 502; rgt = P((rx_ - b, CAP), (rx_, CAP), (sx + V, yj), (sx + V, yj - 40), (sx + 30, yj - 40), (sx + V - b, yj))
l0 = sx - y1 * (CAP - yj)
_('Y', U(lft, rgt, stem(sx, 0, yj, foot=(SL, SL)), claw(l0, CAP, -1, -1, 36, SH, y1), claw(l0 + a, CAP, 1, -1, 114, SH, y1), claw(rx_ - b, CAP, -1, -1, 114, SH, -y2), claw(rx_, CAP, 1, -1, 37, SH, -y2)))

z = .515; wz = hwid(DV + 2, z)
dg = P((0, H), (424 - wz - 0, CAP - H), (424, CAP - H), (424 - z * 600 + 0, H)); zz = (424 - z * 600) - 0
_('Z', U(P((zz - wz, H), (zz, H), (424, CAP - H), (424 - wz, CAP - H)), arm(150, 424, CAP - H), wing(10, CAP, CAP - H, 176, 474, 130), arm(zz - wz, 300, 0), wing(428, 0, H, 262, 257, 130, 48)))

# ---- Q: vòng O, đuôi là móc chữ U dưới dòng, đầu đậm cắt ngang
tail = K(230, 30).l(230, -54).vh(346, -OS - 152).hv(474, -56).moc(474, 390, -4, 334, -106, 390, -86, 368, -106).hv(282, -50).l(282, 30).p()
_('Q', U(G['O'], D(tail, slot(VO, 36, 490 - VO, 664, 154))))

# ---- S
top_o = soft([(196, CAP + OS, 180), (4, 560, 270), (139, 350, 318), (288, 142, 270), (206, 37, 180)], g2=8)
bot_o = soft([(190, -OS, 0), (385, 164, 90), (262, 375, 138), (97, 580, 90), (196, CAP + OS - H - 1, 0)], g2=8)
# S đi một vòng: đỉnh, mép ngoài xuống sống, đáy lòng dưới, chân trái, đáy, mép ngoài phải lên sống, đỉnh lòng trên, chân phải
s_ = K(196, CAP + OS).s(top_o).om(0, 52, 250, 0 if GOC else VAI)
s_ = (s_.l(60, 0).c(108, 0, 142, -OS, 190, -OS) if GOC else s_.c(*back(190, -OS, 0, VAI))).s(bot_o)
xt, yt = s_.e
_('S', P(*s_.q, *turn(K(356, CAP if GOC else CAP - VAI).mo(306, 474, xt, yt).q), *(((300, CAP), (258, CAP, 236, CAP + OS, 196, CAP + OS)) if GOC else (back(196, CAP + OS, 356, CAP - VAI),))))
