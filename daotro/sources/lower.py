"""Chữ thường."""
from parts import *
G = {}; F = (sl, sl); XO = X + OS
A0 = sl; b = A0 + v; KIA = 174                       # mép trái thân đầu, mép phải của nó, lòng n
IN = 68                                              # chân phía trong lòng n h m


def st(x, top=X, foot_=F, w=v): return U(stem(x, 0, top - FLAG, w, foot_=foot_), flag(x, top, w))


def arch(a, x2, y=X):
    """Vòm n h m: rời thân ở .79 x, gốc mảnh, nặng dần ra vai rồi xuống thân. a = mép phải thân trước, x2 = mép trái thân sau."""
    r = x2 + v; return (K(a - 6, y - 107).l(a, y - 107).c(a + 24, y - 40, a + 64, y + OS, a + .62 * (r - a) - 6, y + OS).c(r - 30, y + OS, r, y - 62, r, y - 175).l(r, 60, x2, 60, x2, y - 185)
                        .c(x2, y - 88, x2 - 24, y - 39, x2 - 60, y - 39).c(x2 - 106, y - 39, a + 14, y - 88, a, y - 146).l(a - 6, y - 146).p())


x2 = b + KIA
nn = U(arch(b, x2), stem(x2, 0, 80, v, foot_=(IN, sl)))
G['n'] = U(st(A0, foot_=(sl, IN)), nn); G['h'] = U(st(A0, TOP, foot_=(sl, IN)), nn)
km = KIA - 6; m2 = b + km; m3 = m2 + v + km
G['m'] = U(st(A0, foot_=(sl, IN)), arch(b, m2), stem(m2, 0, 80, v, foot_=(IN, IN)), arch(m2 + v, m3), stem(m3, 0, 80, v, foot_=(IN, sl)))
G['l'] = st(A0, TOP); G['dotlessi'] = st(A0); dot = disc(A0 + v / 2 + 2, 684); G['i'] = U(G['dotlessi'], dot)
jt = duoi(A0, b, 0, DESC - OS, -4, -94, 108, mt + 8).l(A0, 100, b, 100).p()          # đuôi j: mỏ quay lên, cùng mỏ với y J 9
G['dotlessj'] = U(jt, box(A0, 90, b, X - FLAG), flag(A0, X)); G['j'] = U(G['dotlessj'], dot)
# r: nhánh mọc như vòm n, đầu là mỏ dựng đứng
rx = b + 134
ear = K(b - 6, X - 107).l(b, X - 107).c(b + 22, X - 34, b + 58, XO, b + 98, XO).c(b + 110, XO, b + 120, X + 11, rx, X + 7).l(rx, X - 134, rx - MUI, X - 134).c(rx - 16, X - 90, rx - 34, X - 60, rx - 58, X - 60).c(b + 40, X - 60, b + 14, X - 100, b, X - 146).l(b - 6, X - 146).p()
G['r'] = U(st(A0, foot_=(sl, so)), ear)
ub = (K(A0, X - FLAG - 4).l(b, X - FLAG - 4, b, 182).c(b, 90, b + 20, 39, b + 60, 39).c(b + 106, 39, x2 - 14, 84, x2, 138).l(x2 + 6, 138, x2 + 6, 102, x2, 102).c(x2 - 24, 36, x2 - 62, -OS, A0 + .40 * (x2 - A0) + 2, -OS).c(A0 + 32, -OS, A0, 56, A0, 172).p())
u_body = U(ub, flag(A0, X), box(x2, 0, x2 + v, X - FLAG), foot(x2 + v, 0, 1, 1, sl)); G['u'] = U(u_body, flag(x2, X))

OW = 378
G['o'] = ring(0, -OS, OW, XO, vo, mt)
BW = 268                                             # bụng b d p q: từ mép thân tới sườn ngoài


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
G['c'] = K(330, 136).c(312, 44, 264, -OS, 194, -OS).hv(0, X / 2).vh(190, XO).c(*vai(190, XO, 316, X - VAI)).mo(366, 194, X - 8).hv(vo, X / 2, KL).vh(218, 38, KL).c(268, 38, 302, 80, 319, 141).p()
eb = 268                                             # đáy thanh e: thanh nằm ngang, dày đều
eo = K(350, 134).c(330, 44, 276, -OS, 200, -OS).hv(0, X / 2).vh(184, XO).hv(350, eb, .62, .60).l(vo, eb, vo, X / 2).vh(232, 38, KL).c(283, 38, 320, 80, 339, 139).p()
G['e'] = D(eo, K(vo, eb + H).l(266, eb + H).c(266, 420, 233, XO - mt, 184, XO - mt).hv(vo, eb + H, KL).p())

# ---- a: mỏ của c quay trái; bụng thấp, rời thân bằng một nét mảnh gần nằm ngang ở .58 x rồi tròn một hơi; đuôi như t
ax = 206; ar = ax + v; ta = mt + 3; ya = 298; xa_ = 140; xm = 22
hd = (K(xm, X - VAI).c(*back(xa_, XO, xm, X - VAI)).s(soft([(xa_, XO, 0), (ar, 330, 270)], k1=0)).l(ar, 90, ax, 90, ax, 330)
      .s(soft([(ax, 330, 90), (xa_ - 2, XO - ta, 180)], k0=0)).c(xm + MUI + 1 + (xa_ - 2 - xm - MUI - 1) * .40, XO - ta, xm + MUI + 1 + 9, X - 128 + 72, xm + MUI + 1, X - 128).l(xm, X - 128).p())
bl = D(K(ax + 8, ya).l(ax, ya).s(soft([(ax, ya, 184), (0, 130, 270), (98, -OS, 0), (ax, 78, 52)], free=((1, 1), (2, 0)), g2=30., way_=1)).l(ax + 8, 86).p(),
       K(ax, ya - H).s(soft([(ax, ya - H, 186), (v + 2, 140, 270), (134, mt + 10, 0), (ax, 114, 56)], free=((1, 1), (2, 0)), g2=30., way_=1)).p())
tl = (K(ax, 110).l(ax, 70).s(soft([(ax, 70, 270), (ar + 2, -OS, 0), (ar + 88, 74, 66)], free=((1, 0),), way_=1)).l(ar + 77, 79)
      .s(soft([(ar + 77, 79, 246), (ar + 34, 32, 180), (ar, 96, 90)], free=((1, 0),), way_=-1)).l(ar, 110).p())
G['a'] = U(hd, tl, bl)

# ---- g: bụng, tai, rồi MỘT nét chạy liền: rời bụng mảnh, nở ở sườn trái, vắt ngang là đoạn nặng, vòng xuống thành vòng dưới
gx, grx, gry = 184, 156, 164; gt = XO - 2 * gry; gr = 396; gv, gs = 66, 70; g1 = gv - gs; gl_ = 30; gk = .58
gb, gl = oval(gx - grx, gt, gx + grx, XO), oval(gx - grx + 85, gt + mt, gx + grx - 85, XO - mt, KL)
gq, gy = gx - .36 * grx, gt + gry * (1 - (1 - .36 ** 2) ** .5) + 10; gm = .49 * gr; GB = DESC - OS
g_o = soft([(gq, gy - 9, 199), (gl_ + 56, (gy + gv) / 2 + 6, 270), (.42 * gr, gv, 0), (.56 * gr, gv, 0), (gr, -74, 270)], g2=30.)
g_l = soft([(0, -98, 90), (.36 * gr, g1 + .3 * gs, 14)], g2=30.); g_i = soft([(gq, gy + 9, 201), (gl_, (gy + gv) / 2 - 10, 270), (.36 * gr, g1, 0)], g2=30.)
lo_ = K(gq, gy - 9).s(g_o).vh(gm, GB, gk).hv(0, -98, gk).s(g_l).s([c[::-1] for c in g_i[::-1]]).p()
hl = K(.42 * gr, g1).l(.54 * gr, g1).s(soft([(.54 * gr, g1, 0), (gr - 74, -90, 270)])).vh(gm, GB + mt, gk + .02).hv(62, -90, gk + .02).s(soft([(62, -90, 90), (.42 * gr, g1, 0)])).p()
er = K(236, 498).c(262, 520, 300, XO, 336, XO).c(362, XO, 384, X + 7, 404, X - 1).l(404, X - 84, 404 - MUI, X - 84).c(388, X - 48, 370, X - 25, 340, X - 25).c(314, X - 25, 296, X - 38, 274, X - 62).p()          # tai: mỏ của r thu nhỏ
G['g'] = U(D(U(gb, er), gl), D(lo_, gl, hl))

# ---- f t
fr = b + 162; fc = 204; FO = TOP + OS          # móc f: vòm mảnh ở đỉnh, đầu là mỏ của c
fh = K(A0, 540).l(A0, 584).vh(fc, FO, .62, .60).c(*vai(fc, FO, fr, FO - VAI - 4)).mo(FO - 142, fc + 14, FO - mt - 3).hv(b, 600, .58, .62).l(b, 540).p()
thanh = lambda x0, x1: box(x0, X + 4 - H, x1, X + 4)          # thanh f t: dày đều, đầu cắt vuông
G['f'] = U(stem(A0, 0, 560, v, foot_=(sl, so)), fh, thanh(A0 - 56, b + 90))
tx = 54; tr = tx + v
tb = K(tx, X + 2).c(tx + 36, X + 18, tr - 26, X + 62, tr - MUI, X + 112).l(tr, X + 112, tr, 124).c(tr, 70, tr + 12, 46, tr + 38, 46).c(tr + 62, 46, tr + 80, 66, tr + 91, 104).l(tr + 102, 101).c(tr + 86, 24, tr + 50, -OS, tr + 4, -OS).c(tx + 32, -OS, tx, 26, tx, 108).p()
G['t'] = U(tb, thanh(0, tr + 86))

# ---- s
to = soft([(136, XO, 180), (0, 396, 270), (113, 224, 322), (204, 112, 270), (126, 7, 180)], g2=8)
bo = soft([(132, -OS, 0), (278, 122, 90), (165, 293, 142), (74, 410, 90), (146, X - 8, 0)], g2=8)
s_ = K(136, XO).s(to).om(0, 162).l(0, VAI).c(*back(132, -OS, 0, VAI)).s(bo); xt, yt = s_.e
G['s'] = P(*s_.q, *turn(K(262, X - VAI).mo(364, xt, yt).q), back(136, XO, 262, X - VAI))

# ---- nét chéo
OUT, INN = 54, 86
q, e = vee(48, -LO, X, .272, .264, dv2, dt2)
G['v'] = U(q, foot(e[0], X, -1, -1, OUT, .272), foot(e[1], X, 1, -1, INN - 10, .272), foot(e[2], X, -1, -1, INN - 4, -.264), foot(e[3], X, 1, -1, OUT + 6, -.264))
m1, m2_ = .252, .240; q, e = vee(48, -LO, X, m1, m2_, dv, dt); dx = e[3] - e[1] + 34; a2 = e[0] + dx
q1 = D(q, P((a2, X), (a2 + m1 * 300, X - 300), (a2 + 400, X - 300), (a2 + 400, X + 9), (a2, X + 9)))
G['w'] = U(q1, mv(q, dx), foot(e[0], X, -1, -1, OUT, m1), foot(e[1], X, 1, -1, 68, m1), foot(a2, X, -1, -1, 58, m1), foot(e[1] + dx, X, 1, -1, 68, m1), foot(e[2] + dx, X, -1, -1, 72, -m2_), foot(e[3] + dx, X, 1, -1, OUT + 6, -m2_))
# y: nét mảnh đi thẳng, cuối đuôi là mỏ quay lên như j
q, e = vee(48, 0, X, .272, .264, dv2, dt2); re = e[3]; my = .264; bx = re - my * X; wt = hwid(dt2, my); a = hwid(dv2, 0.272); yv = -21
R_ = lambda y: re - my * (X - y); L_ = lambda y: R_(y) - wt                                    # hai mép của nét mảnh; yv = chỗ mép trái nét đậm gặp nó
th = D(P((48, X), (48 + a, X), (48 + a + 0.272 * (X + 40), -40), (48 + 0.272 * (X + 40), -40)), P((R_(X), X), (R_(-60), -60), (999, -60), (999, X)), P((L_(yv) - 1, yv), (L_(-60), -60), (-99, -60), (-99, yv)))
yt_ = duoi(L_(16), R_(16), 16, DESC - OS, 92, -22, 106, mt + 7, mu=90 - math.degrees(math.atan2(1, my))).l(L_(X), X, R_(X), X).p()          # nét mảnh đi thẳng qua chỗ gặp nét đậm rồi mới lượn
G['y'] = U(th, yt_, foot(e[0], X, -1, -1, OUT, 0.272), foot(e[1], X, 1, -1, INN - 6, 0.272), foot(e[2], X, -1, -1, INN, -my), foot(e[3], X, 1, -1, OUT + 6, -my))
mx = (38 - 302) / X; a, c = hwid(dv, mx), hwid(dt, .5)
G['x'] = U(cross(0, X, 257, ((302, mx), (38, mx)), ((54, .51), (314, .485)), a, c), foot(38, X, -1, -1, 42, -mx), foot(38 + a, X, 1, -1, 74, -mx), foot(314, X, -1, -1, 80, -.485), foot(314 + c, X, 1, -1, 50, -.485),
          foot(54, 0, -1, 1, 52, .51), foot(54 + c, 0, 1, 1, 80, .51), foot(302, 0, -1, 1, 76, mx), foot(302 + a, 0, 1, 1, 42, mx))
zt = 334; z = .47; wz = hwid(dv, z)
G['z'] = U(slant(0, 0, X, (zt - wz) / X, dv), box(110, X - H, zt - 16, X), wing(12, X, X - H, 140, 372), box(16, 0, 240, H), wing(zt + 14, 0, H, 216, 158))
kx = .76; wk = hwid(dt, kx); lx = .40; wl = hwid(dv, lx); at = 322; x0 = 335
arm = D(slant(at - kx * 380, X - 380, X, kx, dt), box(-300, 0, b - 6, X)); ln = lambda y: at - (X - y) * kx + wk / 2
leg = D(slant(x0, 0, 420, -lx, dv), P((ln(-50), -50), (ln(X), X), (-400, X), (-400, -50)))
G['k'] = U(st(A0, TOP, foot_=(sl, IN)), arm, leg, foot(at, X, -1, -1, 88, -kx), foot(at + wk, X, 1, -1, 44, -kx), foot(x0, 0, -1, 1, 52, -lx), foot(x0 + wl, 0, 1, 1, 48, -lx))
