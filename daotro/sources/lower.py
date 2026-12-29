"""Chữ thường."""
from parts import *
G = {}; F = (sl, sl); XO = X + OS
A0 = sl; b = A0 + v; KIA = 168                       # mép trái thân đầu, mép phải của nó, lòng n
IN = 68                                              # chân phía trong lòng n h m


def st(x, top=X, foot_=F, w=v): return U(stem(x, 0, top - FLAG, w, foot_=foot_), flag(x, top, w))


def arch(a, x2, y=X):
    """Vòm n h m: rời thân ở .79 x, gốc mảnh, nặng dần ra vai rồi xuống thân. a = mép phải thân trước, x2 = mép trái thân sau."""
    r = x2 + v; return (K(a - 6, y - 107).l(a, y - 107).c(a + 24, y - 40, a + 64, y + OS, a + .62 * (r - a) - 6, y + OS).c(r - 30, y + OS, r, y - 62, r, y - 175).l(r, 60, x2, 60, x2, y - 185)
                        .c(x2, y - 92, x2 - 24, y - 45, x2 - 60, y - 45).c(x2 - 104, y - 45, a + 14, y - 90, a, y - 146).l(a - 6, y - 146).p())


x2 = b + KIA
nn = U(arch(b, x2), stem(x2, 0, 80, v, foot_=(IN, sl)))
G['n'] = U(st(A0, foot_=(sl, IN)), nn); G['h'] = U(st(A0, TOP, foot_=(sl, IN)), nn)
km = KIA - 6; m2 = b + km; m3 = m2 + v + km
G['m'] = U(st(A0, foot_=(sl, IN)), arch(b, m2), stem(m2, 0, 80, v, foot_=(IN, IN)), arch(m2 + v, m3), stem(m3, 0, 80, v, foot_=(IN, sl)))
G['l'] = st(A0, TOP); G['dotlessi'] = st(A0); dot = disc(A0 + v / 2 + 2, 684); G['i'] = U(G['dotlessi'], dot)
jt = K(A0, 100).l(A0, -20).c(A0, -108, 40, -154, -10, -154).c(-34, -154, -54, -146, -76, -124).l(-84, -132).c(-58, -178, -16, -200, 30, -200).c(108, -200, b, -140, b, -16).l(b, 100).p()          # đuôi j y: móc của f xoay nửa vòng
G['dotlessj'] = U(jt, box(A0, 90, b, X - FLAG), flag(A0, X)); G['j'] = U(G['dotlessj'], dot)
# r: nhánh mọc như vòm n, đầu là mỏ dựng đứng
rx = b + 128
ear = K(b - 6, X - 107).l(b, X - 107).c(b + 22, X - 34, b + 58, XO, b + 98, XO).c(b + 110, XO, b + 120, X + 11, rx, X + 7).l(rx, X - 134, rx - MUI, X - 134).c(rx - 16, X - 90, rx - 34, X - 60, rx - 58, X - 60).c(b + 40, X - 60, b + 14, X - 100, b, X - 146).l(b - 6, X - 146).p()
G['r'] = U(st(A0, foot_=(sl, so)), ear)
ub = (K(A0, X - FLAG - 4).l(b, X - FLAG - 4, b, 182).c(b, 94, b + 20, 45, b + 60, 45).c(b + 102, 45, x2 - 14, 86, x2, 138).l(x2 + 6, 138, x2 + 6, 102, x2, 102).c(x2 - 24, 36, x2 - 62, -OS, A0 + .40 * (x2 - A0) + 2, -OS).c(A0 + 32, -OS, A0, 56, A0, 172).p())
u_body = U(ub, flag(A0, X), box(x2, 0, x2 + v, X - FLAG), foot(x2 + v, 0, 1, 1, sl)); G['u'] = U(u_body, flag(x2, X))

OW = 370
G['o'] = ring(0, -OS, OW, XO, vo, mt)
BW = 262                                             # bụng b d p q: từ mép thân tới sườn ngoài


def bowl(a):
    """Bụng quay phải, a = mép phải của thân. Lòng là elip lùi vào sau thân 20: hai chỗ rời thân mảnh như gốc vòm n, sườn nặng."""
    xo = a + BW; cx = a + .49 * BW; lo = I(oval(a - 20, 8, xo - vo, X - 8, KL), box(a, -50, xo, X + 50))
    return D(K(a - 6, X - 58).l(a, X - 58).c(a + 22, X - 14, a + 62, XO, cx, XO).hv(xo, X / 2).vh(cx, -OS).c(a + 62, -OS, a + 22, 14, a, 58).l(a - 6, 58).p(), lo)


def flip(p, ax): return T(p, -1, 0, 0, 1, 2 * ax, 0)


bw = bowl(b); G['b'] = U(box(A0, 0, b, TOP - FLAG), flag(A0, TOP), bw)
G['p'] = U(stem(A0, DESC, X - FLAG, v, foot_=(sl, so)), flag(A0, X), bw)
xq = BW; dbw = flip(bowl(0), xq / 2)
d_ = lambda top: U(box(xq, 0, xq + v, top), foot(xq + v, 0, 1, 1, sl), dbw); G['d'] = U(d_(TOP - FLAG), flag(xq, TOP))
G['q'] = U(stem(xq, DESC, X, v, foot_=(so, sl)), dbw)

# ---- c e
G['c'] = K(336, 136).c(318, 44, 268, -OS, 196, -OS).hv(0, X / 2).vh(192, XO).c(*vai(192, XO, 322, X - VAI)).mo(366, 196, X - 8).hv(vo, X / 2, KL).vh(222, 38, KL).c(274, 38, 308, 80, 325, 141).p()
eb = 268                                             # đáy thanh e: thanh nằm ngang, dày đều
eo = K(342, 134).c(322, 44, 268, -OS, 194, -OS).hv(0, X / 2).vh(178, XO).hv(340, eb, .62, .60).l(vo, eb, vo, X / 2).vh(226, 40, KL).c(276, 40, 312, 80, 331, 139).p()
G['e'] = D(eo, K(vo, eb + H).l(256, eb + H).c(256, 420, 224, XO - mt, 178, XO - mt).hv(vo, eb + H, KL).p())

# ---- a: đầu là mỏ của c quay trái, đỉnh vòng mảnh; đuôi cắt vuông
ax = 196; ar = ax + v; t_ = 24
hd = (K(ax, 350).c(ax, 452, 182, XO - t_, 144, XO - t_).c(94, XO - t_, 48, 470, 20 + MUI + 1, X - 128).l(20, X - 128).l(20, X - VAI).c(58, X + 5, 102, XO, 152, XO).c(236, XO, ar, 466, ar, 350).l(ar, 100).l(ax, 100).p())
tl = K(ax, 120).l(ax, 66).c(ax + 4, 14, ar - 48, -OS, ar + 4, -OS).c(ar + 52, -OS, ar + 84, 24, ar + 101, 91).l(ar + 90, 96).c(ar + 72, 58, ar + 50, 40, ar + 28, 40).c(ar + 10, 40, ar, 58, ar, 112).l(ar, 120).p()
bl = D(K(ax + 6, 340).l(ax, 340).c(114, 318, 0, 262, 0, 128).c(0, 40, 42, -OS, 100, -OS).c(148, -OS, 182, 14, ax, 66).l(ax + 6, 66).p(), K(ax, 317).c(136, 299, 88, 240, 88, 144).c(88, 80, 104, 42, 136, 42).c(162, 42, 184, 64, ax, 104).p())
G['a'] = U(hd, tl, bl)

# ---- g hai tầng
gy = 196
gb, gl = oval(28, gy, 324, XO), oval(28 + 84, gy + mt, 324 - 84, XO - mt, KL)
lk = K(140, gy + 24).c(76, 196, 42, 166, 42, 122).c(42, 86, 68, 62, 116, 50).l(176, 62).c(134, 72, 106, 88, 106, 114).c(106, 146, 130, 170, 180, gy + 10).p()
lp = D(oval(0, -200, 372, 92, .60), oval(54, -200 + mt + 2, 372 - 66, 10, .60))
er = K(236, 498).c(262, 520, 294, XO, 326, XO).c(350, XO, 372, X + 7, 392, X - 1).l(392, X - 84, 392 - MUI, X - 84).c(376, X - 48, 360, X - 26, 330, X - 26).c(306, X - 26, 290, X - 38, 272, X - 62).p()          # tai: mỏ của r thu nhỏ
G['g'] = D(U(gb, lk, lp, er), gl)

# ---- f t
fh = K(A0, 540).l(A0, 566).c(A0, 698, A0 + 66, TOP + OS, A0 + 164, TOP + OS).c(A0 + 216, TOP + OS, A0 + 258, 752, A0 + 286, 702).l(A0 + 277, 695).c(A0 + 256, 718, A0 + 232, 730, A0 + 204, 730).c(A0 + 130, 730, b, 672, b, 566).l(b, 540).p()
thanh = lambda x0, x1: box(x0, X + 4 - H, x1, X + 4)          # thanh f t: dày đều, đầu cắt vuông
G['f'] = U(stem(A0, 0, 560, v, foot_=(sl, so)), fh, thanh(A0 - 60, b + 96))
tx = 54; tr = tx + v
tb = K(tx, X + 2).c(tx + 36, X + 18, tr - 26, X + 62, tr - MUI, X + 112).l(tr, X + 112, tr, 124).c(tr, 70, tr + 12, 46, tr + 38, 46).c(tr + 62, 46, tr + 80, 66, tr + 91, 104).l(tr + 102, 101).c(tr + 86, 24, tr + 50, -OS, tr + 4, -OS).c(tx + 32, -OS, tx, 26, tx, 108).p()
G['t'] = U(tb, thanh(0, tr + 86))

# ---- s
to = soft([(136, XO, 180), (0, 396, 270), (112, 222, 322), (202, 112, 270), (126, 7, 180)], g2=8)
bo = soft([(132, -OS, 0), (278, 122, 90), (166, 296, 142), (76, 410, 90), (146, X - 8, 0)], g2=8)
s_ = K(136, XO).s(to).om(0, 162).l(0, VAI).c(*back(132, -OS, 0, VAI)).s(bo); xt, yt = s_.e
G['s'] = P(*s_.q, *turn(K(262, X - VAI).mo(364, xt, yt).q), back(136, XO, 262, X - VAI))

# ---- nét chéo
OUT, INN = 54, 86
q, e = vee(48, -LO, X, .288, .278, dv, dt)
G['v'] = U(q, foot(e[0], X, -1, -1, OUT, .288), foot(e[1], X, 1, -1, INN - 6, .288), foot(e[2], X, -1, -1, INN, -.278), foot(e[3], X, 1, -1, OUT + 6, -.278))
m1, m2_ = .252, .240; q, e = vee(48, -LO, X, m1, m2_, dv, dt); dx = e[3] - e[1] + 34; a2 = e[0] + dx
q1 = D(q, P((a2, X), (a2 + m1 * 300, X - 300), (a2 + 400, X - 300), (a2 + 400, X + 9), (a2, X + 9)))
G['w'] = U(q1, mv(q, dx), foot(e[0], X, -1, -1, OUT, m1), foot(e[1], X, 1, -1, 68, m1), foot(a2, X, -1, -1, 58, m1), foot(e[1] + dx, X, 1, -1, 68, m1), foot(e[2] + dx, X, -1, -1, 72, -m2_), foot(e[3] + dx, X, 1, -1, OUT + 6, -m2_))
# y: nét mảnh đi thẳng qua chân dòng, tới chỗ uốn mới nở, cuối đuôi cắt mảnh như móc f
q, e = vee(48, 0, X, .288, .278, dv, dt); re = e[3]; my = .278; bx = re - my * X; wt = hwid(dt, my); a = hwid(dv, .288); yv = -21
R_ = lambda y: re - my * (X - y); L_ = lambda y: R_(y) - wt                                    # hai mép của nét mảnh; yv = chỗ mép trái nét đậm gặp nó
th = D(P((48, X), (48 + a, X), (48 + a + .288 * (X + 40), -40), (48 + .288 * (X + 40), -40)), P((R_(X), X), (R_(-60), -60), (999, -60), (999, X)), P((L_(yv) - 1, yv), (L_(-60), -60), (-99, -60), (-99, yv)))
yt_ = K(R_(X), X).l(R_(-30), -30).c(R_(-30) - 32, -145, bx - 94, -202, bx - 168, -202).c(bx - 218, -202, bx - 254, -178, bx - 278, -130).l(bx - 268, -124).c(bx - 248, -150, bx - 226, -162, bx - 200, -162).c(bx - 130, -162, L_(-16) - 34, -118, L_(-16), -16).l(L_(X), X).p()
G['y'] = U(th, yt_, foot(e[0], X, -1, -1, OUT, .288), foot(e[1], X, 1, -1, INN - 6, .288), foot(e[2], X, -1, -1, INN, -my), foot(e[3], X, 1, -1, OUT + 6, -my))
a, c = hwid(dv, .52), hwid(dt, .5)
G['x'] = U(cross(0, X, 257, ((302, -.50), (38, -.52)), ((54, .51), (314, .485)), a, c), foot(38, X, -1, -1, 42, .52), foot(38 + a, X, 1, -1, 74, .52), foot(314, X, -1, -1, 80, -.485), foot(314 + c, X, 1, -1, 50, -.485),
          foot(54, 0, -1, 1, 52, .51), foot(54 + c, 0, 1, 1, 80, .51), foot(302, 0, -1, 1, 76, -.50), foot(302 + a, 0, 1, 1, 42, -.50))
zt = 334; z = .47; wz = hwid(dv, z)
G['z'] = U(slant(0, 0, X, (zt - wz) / X, dv), box(110, X - H, zt - 16, X), wing(12, X, X - H, 140, 372), box(16, 0, 240, H), wing(zt + 14, 0, H, 216, 158))
kx = .80; wk = hwid(dt, kx); lx = .46; wl = hwid(dv, lx); at = 322; x0 = 312
arm = D(slant(at - kx * 380, X - 380, X, kx, dt), box(-300, 0, b - 6, X)); ln = lambda y: at - (X - y) * kx + wk / 2
leg = D(slant(x0, 0, 420, -lx, dv), P((ln(-50), -50), (ln(X), X), (-400, X), (-400, -50)))
G['k'] = U(st(A0, TOP, foot_=(sl, IN)), arm, leg, foot(at, X, -1, -1, 88, -kx), foot(at + wk, X, 1, -1, 44, -kx), foot(x0, 0, -1, 1, 52, -lx), foot(x0 + wl, 0, 1, 1, 48, -lx))
