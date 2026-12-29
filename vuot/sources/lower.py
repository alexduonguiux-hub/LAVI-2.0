"""Chữ thường."""
from parts import *

G = Tagged()
def _(name, p): G[name] = p; return p


XO = X + OS; F = (sl, sl)
CUT = 44                       # elip lòng của b d p q n h m u thò vào sau thân chừng này: thân giữ mép thẳng, chỗ bụng rời thân còn một nét mảnh
AY = 300                       # vòm n h m bắt đầu cong từ đây
RI = 91                        # nửa lòng của vòm n h m u = nửa lòng o trừ phần cắt vào thân


def st(x, y0=0, top=None, foot=F, w=v, L=sl, head=None):
    """Thân thường, có cờ nếu cho top."""
    q = stem(x, y0, (top - FLAG + 6) if top else (head or X), w, foot=foot, h=sh); return U(q, flag(x, top, w, L)) if top else q


def arch(x, r=RI, w=v, top=XO, down=0, n=0):
    """Vòm: x = mép phải của thân nó mọc ra. Lòng là nửa trên của lòng o; mép ngoài rời thân bằng một nét mảnh rồi nở tới thân phải."""
    xi = x + 2 * r; xo = xi + w; pk = x + r + 18; ti = top - H - 5
    if not GOC: return D(K(x - 30, 440).l(*((x - 26, 460) if n else (x - 30, 492, x, 492))).c(*((x + 14, 516) if n else (x + 28, 528)), x + 60, top, pk, top).c(pk + 96, top, xo, 484, xo, 340).l(xo, down).l(x - 30, down).p(), U(I(slot(x - CUT, 2 * AY - ti, xi, ti), box(x, AY, xi, ti)), box(x, down - 1, xi, AY)), box(x - 40, down - 1, x, 440))          # lòng: nửa trên của elip bụng b, thân cắt mất phần trái
    return K(x - 30, 440).l(*((x - 26, 460) if n else (x - 30, 492, x, 492))).c(*((x + 14, 516) if n else (x + 28, 528)), x + 60, top, pk, top).c(pk + 96, top, xo, 498, xo, 380).l(xo, down).l(xi, down).l(xi, ti - 104).vh(x + r, ti).hv(x, ti - 104).l(x, 400).l(x - 30, 400).p()


# ---- n h m r i j l u
_('n', U(st(74, top=XO), arch(74 + v), stem(74 + v + 2 * RI, 0, 300, v, foot=F, h=sh)))
_('h', U(st(74, top=ASC), arch(74 + v), stem(74 + v + 2 * RI, 0, 300, v, foot=F, h=sh)))
p2 = 74 + v + 2 * RI
_('m', U(st(74, top=XO), arch(74 + v), arch(p2 + v, n=1), stem(p2, 0, 300, v, foot=F, h=sh), box(p2 + 40, 290, p2 + v, 300 if GOC else 455), stem(p2 + v + 2 * RI, 0, 300, v, foot=F, h=sh)))
_('l', st(74, top=ASC))
_('dotlessi', st(74, top=XO))
dot = K(82, 612).l(134, 612).hv(188, 664, .60).vh(134, 716, .60).l(82, 716).hv(28, 664, .60).vh(82, 612, .60).p() if GOC else disc(110, 616 + DOT / 2)
_('i', U(G['dotlessi'], dot))
jt = P((74, 200), (74, DESC), (100, DESC), (74 + v, 0), (74 + v, 200)) if GOC else P((74, 110), (74, -26), (74, -130, 32, -176, -80, DESC), (-12, DESC), (102, DESC, 74 + v, -136, 74 + v, -18), (74 + v, 110))          # uốn cong như đuôi y, mũi nằm trên đường đáy
GOC or tag('moc', box(-82, DESC, 60, -60)); _('dotlessj', U(stem(74, 100, XO - FLAG + 6, v), flag(74, XO), jt)); _('j', U(G['dotlessj'], dot))
ear = K(164, 380).c(164, 446, 186, 505, 234, 505).c(276, 505, 306, 470, 314, 424).l(314, XO).l(290, XO).c(236, XO, 196, 536, 164, 492).l(130, 480).l(130, 380).p() if not GOC else K(164, 380).c(164, 432, 208, 458, 262, 458).l(314, 458).l(314, XO).l(290, XO).c(236, XO, 196, 536, 164, 492).l(130, 480).l(130, 380).p()
GOC or tag('canh', box(228, 420, 316, XO + 2)); _('r', U(st(74, top=XO, foot=(sl, so)), ear))
u2 = 74 + v + 2 * RI
ub = K(74, 440).l(74, 156).c(74, 44, 134, -OS, 232, -OS).c(282, -OS, 318, 10, u2, 50).l(400, 60).l(400, 140).l(74 + v + 2 * RI, 150).vh(74 + v + RI, -OS + H + 14).hv(74 + v, 150).l(74 + v, 440).p()
if not GOC:
    ub = D(K(74, 440).l(74, 196).c(74, 60, 134, -OS, 232, -OS).c(282, -OS, 318, 10, u2, 50).l(400, 60).l(400, 440).p(), U(I(slot(74 + v, 46, u2 + CUT, 2 * 240 - 46), box(74 + v, 0, u2, 240)), box(74 + v, 239, u2, 441)))
u_body = U(stem(74, 156 if GOC else 196, XO - FLAG + 6, v), flag(74, XO), ub, stem(u2, 60, XO - FLAG + 6, v), P((u2, 70), (u2, 50), (u2 + 20, 0), (u2 + v, 0), (u2 + v, 70)), claw(u2 + v, 0, 1, 1, sl, sh))          # u chưa có chân đầu thân bên phải: ư nối sừng vào chỗ đó
_('u', U(u_body, flag(u2, XO)))

# ---- o và bụng: mép ngoài là elip, lòng là khe
ox = 410; oi = slot(vo, 36, ox - vo, XO - H - 2, 103)
_('o', D(oval(0, -OS, ox, XO), oi))


def bowl(x):
    """Bụng quay phải, x = mép phải của thân. Nửa phải là đúng nửa phải của o; hai chỗ rời thân mỏng một nét mảnh."""
    xo = x + ox - vo; cx = xo - ox / 2; lo = slot(x, 36, xo - vo, XO - H - 2, 103) if GOC else I(slot(x - CUT, 36, xo - vo, XO - H - 2), box(x, 0, xo, XO))
    out = (K(x - 30, 50).l(x - 30, 490).l(x, 490).c(x + 28, 526, x + 58, XO, cx + 6, XO).hv(xo, X / 2, .56, E).vh(cx, -OS).c(x + 56, -OS, x + 26, 12, x, 50).p())
    return D(out, lo)


def flip(p, ax): return T(p, -1, 0, 0, 1, 2 * ax, 0)


bw = bowl(74 + v)
heel = lambda x, w=v, dn=30: spur(x, x + w, 50, dn) if not GOC else P((x, 120), (x, 0), (x + 46, 0), (x + 46, 18), (x + 46, 38, x + 60, 50, x + 76, 50), (x + w, 50), (x + w, 120))        # gót b, xoay nửa vòng là đầu q
bs = heel(74)
_('b', U(st(74, 60, ASC, foot=None), bs, bw))
_('p', U(stem(74, DESC, XO - FLAG + 6, v, foot=(sl, so), h=sh), flag(74, XO), bw))
xq = ox - vo; dbw = flip(bowl(0), xq / 2)
_('d', U(stem(xq, 60, ASC - FLAG + 6, v), flag(xq, ASC, L=84), dbw, P((xq, 70), (xq, 50), (xq + 20, 0), (xq + v, 0), (xq + v, 70)), claw(xq + v, 0, 1, 1, sl, sh)))
qs = T(heel(0, dn=38), -1, 0, 0, -1, xq + v, X)
if not GOC: LOG[-1] = ('moc', T(LOG[-1][1], -1, 0, 0, -1, xq + v, X))
_('q', U(stem(xq, DESC, 450, v, foot=(so - 4, sl), h=sh), qs, dbw))

# ---- c e
cc = K(355, 210).c(355, 64, 296, -OS, 202, -OS).hv(0, X / 2, .575).vh(190, XO, .585).c(288, XO, 350, 494, 350, 366)
tc = pole(vo, X / 2, 350, XO - H - 3, 89); bc = pole(vo, X / 2, 355, 46, 111); be = pole(vo, X / 2, 374, 46, 111)          # đỉnh lòng c, đáy lòng c, đáy lòng e
cc = (cc.l(350, 336).c(336, 414, tc + .60 * (350 - tc), XO - H - 3, tc, XO - H - 3) if not GOC else cc.l(350, 362).l(264, 362).l(264, 416).c(264, 470, 236, XO - H - 3, 184, XO - H - 3))
cc = (cc.hv(vo, 400).l(vo, 170) if GOC else cc.hv(vo, X / 2, BX, BY)).vh(208 if GOC else bc, 46, *(() if GOC else (BY, BX))).com(355, 306, 210, 268, 46, 306, 110).p()
GOC or tag('canh', box(262, 334, 352, 520)); _('c', cc)
eo = K(374, 210).c(374, 64, 312, -OS, 206, -OS).hv(0, X / 2, .575).vh(190, XO, .585).c(306, XO, 369, 464, 369, 341).l(369, 291).l(vo, 291).l(vo, 170 if GOC else X / 2).vh(210 if GOC else be, 46, *(() if GOC else (BY, BX))).com(374, 324, 210, 282, 46, 324, 110).p()
ei = K(vo, 341).l(240, 341).hv(273, 374).l(273, 412).vh(190, XO - H - 2).hv(vo, 404).p() if GOC else I(slot(vo, 36, 284, XO - H - 2), box(0, 341, 400, XO))
_('e', U(D(eo, ei), bar(vo, 369, 291)))

# ---- a
hd = (K(12, 336).c(26, 414, 74, XO - H - 2, 178, XO - H - 2) if not GOC else K(12, 362).l(104, 362).l(104, 416).c(104, 470, 134, XO - H - 2, 178, XO - H - 2)).hv(249, 430 if GOC else 392, *(() if GOC else (BX, BY))).l(249, 60).l(339, 60).l(339, 392).c(339, 498, 276, XO, 180, XO).c(76, XO, 12, 490, 12, 362).p()
ab = soft([(256, 372, 204), (97, 283, 217), (0, 132, 270), (138, -OS, 0)], g2=8); ai = soft([(172, 54, 180), (95, 150, 90), (256, 322, 32)], g2=8)
bl = K(256, 372).s(ab).c(190, -OS, 224, 12, 258, 58).l(300, 58).l(300, 140).l(249, 140).vh(172, 54).s(ai).p() if GOC else K(256, 372).s(ab).c(190, -OS, 224, 12, 258, 58).l(300, 58).l(300, 140).l(249, 140).l(249, 96).c(232, 72, 206, 54, 172, 54).s(ai).p()
tl = K(249, 130).l(249, 58).l(258, 58).c(284, 16, 312, -OS, 354, -OS).c(410, -OS, 447, 30, 447, 104).moc(447, 398, 196, 369, 42).hv(339, 96).l(339, 160).l(249, 160).p()
GOC or tag('canh', box(10, 334, 104, 520)); _('a', U(hd, bl, tl))

# ---- g: vòng trên là o thu lại, vòng dưới là hai khe nằm
gb = D(oval(31, 169, 415, XO), slot(137, 222, 310, XO - H - 3, 92))
lk = K(150, 212).l(112, 212).c(62, 186, 28, 158, 28, 116).c(28, 84, 48, 62, 86, 34).l(160, 34).l(160, 90).c(84, 90, 82, 169, 160, 169).l(223, 169).l(223, 212).p()
lp = K(134, DESC).l(300, DESC).c(396, DESC, 450, -134, 450, -52).c(450, 34, 394, 91, 306, 91).l(150, 91).l(150, 36).l(90, 36).c(34, 20, 0, -34, 0, -84).c(0, -156, 54, DESC, 134, DESC).p()
li = K(142, DESC + H).l(284, DESC + H).c(338, DESC + H, 374, -122, 374, -77).c(374, -34, 346, -1, 300, -1).l(128, -1).c(80, -1, 54, -34, 54, -76).c(54, -124, 86, DESC + H, 142, DESC + H).p()
# tai: mẫu là thanh ngang gắn vào bụng, chỗ gặp có góc gãy. Bản nhọn: mép trên đi thẳng từ đỉnh vòng, kết bằng đúng cái mỏ của r f
er = lambda: bar(300, 464, X - H) if GOC else P((223, XO), (492, XO), (492, 424), (484, 472, 452, XO - H, 404, XO - H), (223, XO - H))
if not GOC:
    lp = K(224, DESC).hv(450, -54).vh(250, 91).l(150, 91).l(150, 36).l(90, 36).c(34, 20, 0, -28, 0, -78).vh(224, DESC).p(); li = slot(54, DESC + H, 376, -1)
GOC or tag('canh', box(404, 420, 494, XO + 2)); _('g', U(gb, lk, D(lp, li), er()))

# ---- f t
fh = K(74, 520).l(74, 596).c(74, 676, 134, ASC, 226, ASC)
# đầu f: vòm mảnh, mỏ chĩa xuống như chân đứng của C S E; cổ dày gần bằng thân
if GOC: fh = fh.l(286, ASC).l(286, 646).l(186, 646).c(150, 646, 130, 624, 130, 594).c(130, 564, 150, X, 186, X).l(186, 520).p()
else: fh = fh.l(304, ASC).l(304, 600).c(296, 647, 266, 688, 224, 688).c(184, 688, 160, 650, 160, 598).c(160, 564, 180, X, 216, X).l(216, 520).p()
GOC or tag('canh', box(224, 598, 306, ASC + 2)); _('f', U(stem(74, 0, 530, v, foot=(sl, so), h=sh), fh, bar(0, 74 + v + so, X - H)))          # thanh ngang là nét, không phải chân: hai đầu vuông
tb = K(88, X - 20).l(88, 118).c(88, 34, 134, -OS, 204, -OS).c(276, -OS, 319, 34, 319, 112).moc(319, 269, 246, 224, 48).hv(178, 96).l(178, X - 20).p()
TT = 713                                                                                             # đầu t: mép phải thẳng đứng, mép trái là vết cắn của vai đi một hơi tới mũi
tt = P(*([(178, 669), (126, 669), (126, 652), (126, 588, 86, X, 26, X)] if GOC else [(178, TT), (158, TT - 60, 116, X + 4, 26, X)]), (0, X), (0, X - H), (320, X - H), (320, X), (178, X))        # vết cắn tròn trên vai trái, như mẫu
GOC or tag('co', box(60, X + 1, 180, TT + 2)); _('t', U(tb, tt, bar(0, 320, X - H)))

# ---- s
to = soft([(158, XO, 180), (6, 430, 270), (122, 250, 318), (242, 102, 270), (172, 35, 180)], g2=8)
bo = soft([(178, -OS, 0), (319, 128, 90), (214, 299, 138), (84, 452, 90), (158, XO - H - 2, 0)], g2=8)
from caps import turn, back
s_ = K(158, XO).s(to).om(0, 52, 194, 0 if GOC else VAI, r=20); s_ = (s_.l(44, 0).c(84, 0, 118, -OS, 178, -OS) if GOC else s_.c(*back(178, -OS, 0, VAI))).s(bo); xt, yt = s_.e
_('s', P(*s_.q, *turn(K(297, X if GOC else X - VAI).mo(247, 353, xt, yt, r=20).q), *(((256, X), (220, X, 202, XO, 158, XO)) if GOC else (back(158, XO, 297, X - VAI),))))

# ---- nét chéo
from caps import vee
q, e = vee(44, 0, X, .334, .334, dv, dt, 70)
_('v', U(q, claw(e[0], X, -1, -1, 31, sh, .334), claw(e[1], X, 1, -1, 111, sh, .334), claw(e[2], X, -1, -1, 109, sh, -.334), claw(e[3], X, 1, -1, 31, sh, -.334)))
q, e = vee(44, 0, X, .284, .280, dv, dt, 66); dx = e[3] - e[1]; a2 = e[0] + dx
q1 = D(q, P((a2, X), (a2 + .284 * 300, X - 300), (a2 + 400, X - 300), (a2 + 400, X + 9), (a2 - 60, X + 9), (a2 - 60, X - 60)))
_('w', U(q1, mv(q, dx), claw(e[0], X, -1, -1, 31, sh, .284), claw(e[1], X, 1, -1, 84, sh, .284), claw(e[2] + dx, X, -1, -1, 84, sh, -.280), claw(e[3] + dx, X, 1, -1, 31, sh, -.280)))
q, e = vee(44, 0, X, .334, .334, dv, dt, 66); re_ = e[3]
xr = re_ - .334 * X; wt = hwid(dt, .334)
yt = K(re_, X).l(xr - 6, -18).c(xr - 42, -124, xr - 84, -200, xr - 156, -200); yt = (yt.l(54, -200).l(54, -115).l(118, -115) if GOC else yt.l(44, -200).c(44 + .5 * 120, -200 + 16, 132, -165, 168, -118)).c(*((166, -115, 188, -96) if GOC else (186, -94, 200, -62)), xr - 66, 0).l(xr - 40, 60).l(e[2] - .334 * 200, X - 200).l(e[2], X).p()
GOC or tag('moc', box(40, -202, 200, -62)); _('y', U(I(q, box(-99, 0, 999, X)), yt, claw(e[0], X, -1, -1, 30, sh, .334), claw(e[1], X, 1, -1, 104, sh, .334), claw(e[2], X, -1, -1, 109, sh, -.334), claw(e[3], X, 1, -1, 30, sh, -.334)))
a, b = 101, 68; b0, b1, t0, t1 = 358, 31, 17, 370; sx = .60
_('x', U(cross(0, X, 270, ((b0, -sx), (b1, -sx)), ((t0, sx), (t1, sx)), a, b),
          claw(b1, X, -1, -1, 13, sh * .9, sx), claw(b1 + a, X, 1, -1, 88, sh * .9, sx), claw(t1, X, -1, -1, 91, sh * .9, -sx), claw(t1 + b, X, 1, -1, 9, sh * .8, -sx),
          claw(t0, 0, -1, 1, 10, sh * .8, sx), claw(t0 + b, 0, 1, 1, 101, sh * .9, sx), claw(b0, 0, -1, 1, 98, sh * .9, -sx), claw(b0 + a, 0, 1, 1, 10, sh * .9, -sx)))
z = .600; wz = hwid(dv, z); zz = 372 - z * (X - 2 * H)
_('z', U(P((zz - wz, H), (zz, H), (372, X - H), (372 - wz, X - H)), arm(120, 372, X - H), wing(12, X, X - H, 152, 363, 86), arm(zz - wz, 260, 0), wing(371, 0, H, 236, 187, 86, 51)))
kx = .93; wk = hwid(dt, kx); lx = .455; wl = hwid(dv, lx); ax = 404                                       # tay ở đường x
leg = slant(378, 0, 480, -lx, dv)[0]; ln = lambda y: ax + (y - X) * kx + wk / 2; leg = D(leg, P((ln(0), 0), (ln(X), X), (-400, X), (-400, 0)))
ka = D(slant(ax - kx * 420, 120, X, kx, dt)[0], box(-300, 0, 110, X))
_('k', U(st(74, top=ASC), ka, leg, claw(ax, X, -1, -1, 124, sh * .9, -kx), claw(ax + wk, X, 1, -1, 28, 60, -kx), claw(378, 0, -1, 1, 84, sh, -lx), claw(378 + wl, 0, 1, 1, 54, sh, -lx)))
