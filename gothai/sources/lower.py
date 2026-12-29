"""Chữ thường. Sườn vòng là phần tư ellipse; đỉnh và đáy đặt ở chỗ hai bên cong bằng nhau (dinh); chỗ nối vào thân là cung gần tròn (ke)."""
from parts import *
G = {}
A0 = sl; b = A0 + v; KIA = 144; x2 = b + KIA; r2 = x2 + v; Y1, Y0 = X + os_, -os_
TR = (KIA - KH) / 2            # chân bên trong lòng: hai mũi chừa đúng một khe
E0 = {(0, 2)}


def vom(a, l, r, y=0):
    """Vòm n h m: mảnh ở chỗ bật khỏi thân, dày ngay từ đỉnh, đổ xuống thành thân."""
    w = r - a; g = goc(w * .53, Y1 - 402, .80); return (K(a - 12, 350).l(a - 12, 402 - 12 * math.tan(math.radians(g)), a, 402).to(g, (a + w * .53, Y1, 0), (r, 318, 270), k1=0).l(r, y, l, y, l, 296)
                       .to(90, (a + w * .375, 442, 180), (a, 362, 180 + goc(w * .375, 80, .80)), k0=0).l(a - 12, 350).p())


st = lambda x, top=X, doc=0, y=0: U(than(x, y, top - 60), dau(x, v, top, sl, doc))
nn = U(vom(b, x2, r2), chan(x2, 0, v, TR, sl)); G['n'] = U(st(A0), chan(A0, 0, v, sl, TR), nn); G['h'] = U(st(A0, TOP, 30), chan(A0, 0, v, sl, TR), nn)
G['dotlessi'] = U(st(A0), chan(A0, 0, v, sl, sl - 6)); G['i'] = U(G['dotlessi'], disc(A0 + v / 2 - 14, 654, 122)); G['l'] = U(st(A0, TOP, 30), chan(A0, 0, v, sl, sl - 6))
def longo(x0, y0, x1, y1, j=.63): x, y = (x0 + x1) / 2, (y0 + y1) / 2; return K(x, y0).hv(x1, y, j, KN).vh(x, y1, KN, j).hv(x0, y, j, KN).vh(x, y0, KN, j).p()


OW = 362; G['o'] = D(oval(0, Y0, OW, Y1), longo(vo, Y0 + co_, OW - vo, Y1 - co_))
# vòng nhìn sang trái (d q u c e a): đáy nặng, đỉnh mảnh; vòng nhìn sang phải (b p): đỉnh nặng, đáy mảnh
xd = 250; rd = xd + v; YN = 78                            # YN = chỗ bụng gặp thân, cũng là chỗ gót bắt đầu vạt
LC = .645                                                 # đầu lòng hẹp bầu thêm: tay nắm ngang dài hơn tay nắm đứng
QN = .84                                                  # cung nối duỗi hơn cung tròn chừng này


def bung(l, y0=Y0, y1=Y1, nang=56, yt=448):
    """Bụng d q: chỗ gặp thân ở trên mảnh, đáy nặng rồi mảnh dần lên thân. l = cạnh trái thân."""
    ym = 238; c1 = dinh(l, y1 - ym, y1 - yt, .98); c0 = dinh(l, ym - y0, YN - 6 - y0, .97)
    o = K(l + 12, yt).l(l, yt).ke(180 - goc(l - c1, y1 - yt, QN), c1, y1, 180).hv(0, ym).vh(c0, y0).ke(0, l, YN - 6, goc(l - c0, YN - 6 - y0, QN)).l(l + 12, 96)
    w = l - vo + 2; x0 = vo - 2; d1 = x0 + w * .53; d0 = x0 + dinh(w, ym - y0 - nang, YN + 30 - y0 - nang, .90); i = K(l, 330).vh(d1, y1 - 30, KN, .62).hv(x0, ym + 6, LC, KN).vh(d0, y0 + nang, KN, .61).ke(0, l, YN + 30, goc(l - d0, YN + 30 - y0 - nang, QN)); return D(o.p(), i.p())


got = lambda x, y=YN - 6: U(P((x, 130), (x, y), (x + 24, 0), (x + v, 0), (x + v, 130)), chan(x, 0, v, 0, sl - 6))      # gót d u: chỉ vươn phải, góc trái vạt chéo từ chỗ bụng gặp thân
G['d'] = U(bung(xd), than(xd, 100, TOP - 60), dau(xd, v, TOP, sl - 6, 30), got(xd))
KU = 150; u2 = b + KU; c0 = A0 + dinh(u2 - A0, 180, YN - 6 - Y0, .97); c1 = b + dinh(KU, 128, YN + 32 - 50, .88)
G['u'] = U(st(A0, y=300), dau(u2, v, X, TR + 18), than(u2, 100, X - 60), got(u2),
           K(A0, 320).l(A0, 172).vh(c0, Y0).ke(0, u2, YN - 6, goc(u2 - c0, YN - 6 - Y0, QN)).l(u2 + 12, 100, u2 + 12, 126, u2, YN + 32).ke(180 + goc(u2 - c1, YN + 32 - 50, QN), c1, 50, 180).hv(b, 180).l(b, 320).p())
bw = 250; w = bw - vo + 2


def bungb(yn, c0=None):
    """Bụng b p: mảnh ở chỗ bật khỏi thân, nặng ở vai phải."""
    c1 = b + bw - dinh(bw, 246, Y1 - 398, .94); return K(b - 12, 380).l(b, 398).ke(goc(c1 - b, Y1 - 398, QN), c1, Y1, 0).hv(b + bw, 246)


c1, d1, d0 = b + bw - dinh(bw + 26, 254, 58, .97), b + w - dinh(w, 206, 74, .90), b + w * .47
long_b = K(b, 362).ke(goc(d1 - b, 74, QN), d1, 436, 0).hv(b + w, 230, .61, KN).vh(d0, Y0 + 32, KN, LC).hv(b, 172, .62, KN).p()
G['b'] = U(than(A0, 60, TOP - 60), dau(A0, v, TOP, sl, 30), P((A0, 80), (A0, 0), (A0 + 12, 0), (b - 22, 44), (b, 80)),
           D(bungb(0).vh(c1, Y0).ke(180, b - 26, 50, 180 - goc(c1 - b + 26, 58, QN)).l(b - 26, 130).p(), long_b))
cp = b + bw - dinh(bw, 254, 34, .97)
G['p'] = U(st(A0, y=DESC), chan(A0, DESC, v, sl, sl - 6), D(bungb(0).vh(cp, Y0).ke(180, b, 26, 180 - goc(cp - b, 34, QN)).l(b - 12, 26).p(), long_b))
ew = 326; eb = 264; x0 = vo - 1; c0 = dinh(ew, 248, 116, .98); c1 = x0 + dinh(ew - 9 - x0, 184, 115 - 55, .92)
G['e'] = D(K(ew, eb).t(91, ew * .52, Y1, 180, .58, .56).hv(0, 240).vh(c0, Y0).ke(0, ew, 108, goc(ew - c0, 116, QN)).l(ew - 9, 115).ke(180 + goc(ew - 9 - c1, 60, QN), c1, 55, 180).hv(x0, 240).l(x0, eb).p(),
           I(K(x0, 240).vh(ew * .505, Y1 - 28, KN, .67).hv(ew - 84, 246, .67, KN).p(), box(0, eb + h, ew, 999)))
MC = 276; cw = 318; cx = 306; c0 = dinh(cw, 248, 122, .98); c1 = x0 + dinh(cw - 9 - x0, 184, 66, .92)
G['c'] = K(cx - 12, MC).l(cx, MC, cx, 456).ke(180 - goc(cx - 168, Y1 - 456, .95), 168, Y1, 180).hv(0, 242).vh(c0, Y0).ke(0, cw, 114, goc(cw - c0, 122, QN)).l(cw - 9, 121).ke(180 + goc(cw - 9 - c1, 66, QN), c1, 55, 180).hv(x0, 246).vh(178, Y1 - 29).t(0, cx - 12, MC, 281, .64, .56).p()
NA, NG, NF, NH = 346, 202, .52, .74          # bụng a: gặp thân ở độ cao này, đổ xéo xuống theo hướng này rồi cong dần vào sườn
ax = 212; ar = ax + v; c1, c0 = 150, 126; yb = 138; x0 = vo - 9; o0 = dinh(ax, yb + 8, 74, .98); i0 = x0 + dinh(ax - x0, 98, 54, .94)
G['a'] = U(K(ar, 80).l(ar, 336).vh(c1, Y1, .58).ke(180, 14, 382, 180 + goc(c1 - 14, Y1 - 382, .93)).l(22, 374).ke(goc(c0 - 22, 60, .95), c0, 434, 0).hv(ax, 322).l(ax, 80).p(),
           D(K(ax + 12, NA + 6).l(ax, NA).t(NG, 0, yb, 270, NF, NH).vh(o0, Y0).ke(0, ax, 66, goc(ax - o0, 74, QN)).l(ax + 12, 84).p(),
             K(ax, NA - 33).t(NG + 3, x0, yb + 4, 270, NF, NH).vh(i0, 44).ke(0, ax, 98, goc(ax - i0, 54, QN)).p()),
           K(ar, 90).l(ax, 90, ax, 70).vh(ax + 56, Y0).ke(0, ar + 42, 44, goc(ar - ax - 14, 52, .88)).l(ar + 34, 51).to(218, (ar + 20, 42, 180), (ar, 78, 90), k1=0).p())
sw = 290; S1, S0 = 290, 206
G['s'] = (K(sw - 14, S1).l(sw - 3, S1, sw - 2, 457).to(155, (sw * .50, Y1, 180), (0, 366, 270), (sw * .46, 198, 330), (sw - 66, 112, 270), (sw * .47, Y0 + 27, 180), (15, S0, 100), free={(3, 2), (2, 1), (4, 1)})
          .l(4, S0, 3, 27).to(335, (sw * .50, Y0, 0), (sw + 2, 124, 90), (sw * .54, 294, 150), (68, 382, 90), (sw * .53, Y1 - 27, 0), (sw - 14, S1, 280), free={(3, 2), (2, 1), (4, 1)}).p())
gx, gw, g0 = 12, 302, 154; ge = gx + gw; gb = (gx, g0, ge, Y1)
# vòng dưới khép kín: nét nối đậm nhất ở trên, sườn phải vừa, đáy mảnh, sườn trái dày lại rồi thuôn mảnh tới chỗ nhập vào nét nối
# râu: cùng dáng cánh r, bật mảnh từ vai bụng rồi nở tới nhát cắt xiên
RA = (434, 60, 74, 497, 357, 65, 441, 173, 407, 247)
def rau_(y0, a0, x1, y1, a1, x2, y2, a2, y3, a3): return K(ge - 52, y0).to(a0, (ge + x1, y1, a1)).l(ge + x2, y2).to(a2, (ge - 34, y3, a3)).l(ge - 60, y3).p()
rau = rau_(*RA)
long_g = lambda: K(132, -5).to(0, (290, -106, 270), (173, DESC + 25, 180), (62, -108, 90), (132, -5, 0), free={(1, 1), (3, 1)}).p()
G['g'] = D(U(oval(*gb), rau,
           K(96, 210).l(80, 180).to(205, (6, 94, 270), (62, 19, 326)).to(222, (-4, -106, 270), (172, DESC - 3, 0), (354, -90, 90), (196, 67, 171), (62, 120, 90), (110, 166, 34), free={(3, 1), (1, 1)}).l(130, 210).p()),
           longo(gx + 86, g0 + 26, ge - 86, Y1 - 26), long_g())
fx = 72; fr = fx + v
G['f'] = U(than(fx, 0, 520), chan(fx, 0, v, sl - 2, sl), box(0, X - h, fr + 104, X),
           K(fx, 500).l(fx, 552).vh(fx + 146, CAP + 12, .59).ke(0, fx + 254, 642, 360 - goc(108, 70, QN)).l(fx + 196, 604).to(108, (fx + 134, CAP - 14, 180), (fr, 566, 270), k1=0).l(fr, 500).p())
tx = 72; tr = tx + v; c0 = tx + dinh(tr + 104 - tx, 150, 78, .92); c1 = tr + dinh(95, 82, 30, .88)
G['t'] = U(K(0, X - h).l(0, X - 14).to(18, (tr - 9, 620, 64)).l(tr, 620, tr, 440, tx, 440, tx, X - h).p(), box(tr - 8, X - h, tr + 98, X),
           K(tx, 450).l(tx, 142).vh(c0, Y0).ke(0, tr + 104, 70, goc(tr + 104 - c0, 78, .80)).l(tr + 95, 76).ke(180 + goc(tr + 95 - c1, 30, .86), c1, 46, 180).hv(tr, 128).l(tr, 450).p())
rr = b + 142
G['r'] = U(st(A0), chan(A0, 0, v, sl, sl - 6), K(b - 10, 250).l(b, 250, b, 370).to(goc(150, 122, .84), (rr + 9, Y1 - 3, 2)).l(rr - 4, 398).to(170, (b, 250, 270), k1=0).p())
# y: thân đậm đứng trên nét mảnh; nét mảnh chạy tiếp thành đuôi, nở dần tới nhát cắt xiên
yl, ym_, yt = 80, .296, .273; hw_ = geom.hw(v + 1, ym_ * X, X); xt = lambda y: 236 + yt * (y + 26)
G['y'] = U(I(P((yl, X), (yl + hw_, X), (yl + hw_ + ym_ * 600, X - 600), (yl + ym_ * 600, X - 600)), P((0, X), (xt(X) + 5, X), (xt(-120) + 5, -120), (0, -120))), P((xt(X), X), (xt(X) + 29, X), (xt(-10) + 29, -10), (xt(-10), -10)),
           chanx(yl, yl + hw_, X, ym_, 78, 66, -1), chanx(xt(X), xt(X) + 29, X, -yt, 72, 66, -1),
           K(xt(0), 0).l(xt(0) + 29, 0).to(180 + math.degrees(math.atan2(1, yt)), (104, DESC + 38, 180), (22, -166, 151), k0=0).l(35, -80).to(329, (124, -112, 0), (xt(-26), -26, 68)).p())
# z
zw, zh = 306, geom.hw(vo + 2, 212, X); G['z'] = U(I(P((0, 0), (zh, 0), (zw, X), (zw - zh, X)), box(0, 0, zw, X)), mo(24, zw - zh / 2, X, X - 198, -1, h, 96, up=1), mo(zw - 16, zh / 2, 0, 198, 1, h, 96, up=-1))
# ---- j k m q v w x
from caps import moc, tay_chan, cheo, xx
jt = moc(A0, v, 24, A0 - 96, -216, 11, 200, 34, .58); G['dotlessj'] = U(than(A0, 60, X - 60), dau(A0), jt); G['j'] = U(G['dotlessj'], disc(A0 + v / 2 - 14, 654, 122))
_k, kx, kh = tay_chan(b + 10, 262, X, .64, .50, 29, v + 1, 0, 0, 62); G['k'] = U(st(A0, TOP, 30), chan(A0, 0, v, sl, sl - 14), _k, chanx(kx, kx + kh, X, -.64, 84, 62, -1))
KM = 134; TM = (KM - KH) / 2; m2 = b + KM; m3 = m2 + v + KM
G['m'] = U(st(A0), chan(A0, 0, v, sl, TM), vom(b, m2, m2 + v), chan(m2, 0, v, TM, TM), vom(m2 + v - 7, m3, m3 + v), chan(m3, 0, v, TM, sl))
G['q'] = U(bung(xd), P((xd, 300), (xd, 448), (xd + 54, X + 2), (rd, X + 2), (rd, 300)), than(xd, DESC, 320), chan(xd, DESC, v, sl - 6, sl))
d_, t_, q1, q2, q3, z_ = cheo(80, X, .292, .276, v + 1, 29, 30); G['v'] = U(d_, t_, chanx(80, q1, X, .292, 78, 66, -1), chanx(q2, q3, X, -.276, 72, 66, -1))
mw, nw = .262, .240; d1_, t1_, q1, q2, q3, z_ = cheo(80, X, mw, nw, v, 29, 28); x8 = q2 - 22; d2_, t2_, p1, p2, p3, _ = cheo(x8, X, mw, nw, v, 29, 28); g_ = q2 - nw * X
G['w'] = U(d1_, t1_, I(d2_, P((g_, 0), (q2, X), (2000, X), (2000, 0))), t2_, chanx(80, q1, X, mw, 78, 62, -1), chanx(p2, p3, X, -nw, 70, 66, -1))
G['x'] = xx(X, 80, .40, v + 1, 84, 29, (78, 66, 68, 78), 6, 3)
