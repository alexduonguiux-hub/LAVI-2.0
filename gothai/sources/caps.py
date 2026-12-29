"""Chữ hoa."""
from parts import *
G = {}
A0 = SL; b = A0 + V; Y1, Y0 = CAP + OS, -OS
QC = .86; KH_ = 200; TR = (KH_ - KH) / 2 - 2
dung = lambda x, w=V: than(x, 0, CAP, w)
hai = lambda x, l=SL, r=SL, w=V: U(dung(x, w), chan(x, 0, w, l, r), chan(x, CAP, w, l, r, -1))      # thân đủ chân trên dưới
x2 = b + KH_; G['H'] = U(hai(A0, r=TR), hai(x2, l=TR), box(b - 9, 338, x2 + 9, 338 + H)); G['I'] = hai(A0)
OW = 506; G['O'] = ring(0, Y0, OW, Y1, VO, CO)
# A: hai nét chéo, đỉnh cắt bằng
apx, dx0, dxr = 244, 176, 186; mh = H + 3
VC = V + 2; hr = geom.hw(VC, dxr, CAP); hl = geom.hw(mh, dx0, CAP); ap1 = apx + 36
xl = apx - dx0; xr = ap1 + dxr
_a = U(P((xl, 0), (apx, CAP), (apx + hl, CAP), (xl + hl, 0)), I(P((xr - hr, 0), (ap1 - hr, CAP), (ap1, CAP), (xr, 0)), P((xl, 0), (apx, CAP), (900, CAP), (900, 0))), box(xl + 70, 232, xr - hr - 30, 232 + H + 1),
       chanx(xl, xl + hl, 0, dx0 / CAP, 76, 84), chanx(xr - hr, xr, 0, -dxr / CAP, 84, 64)); G['A'] = mv(_a, 76 - xl)


def bungh(x, r, yd, yt, xs, k=.58):
    """Bụng chữ hoa bên phải thân: hai đoạn ngang rồi cung tròn. x = trong thân, r = sườn, xs = chỗ bắt đầu cong."""
    ym = (yd + yt) / 2; return K(x, yd).l(xs, yd).hv(r, ym, k).vh(xs, yt, k).l(x, yt)


# B: bụng trên nhỏ, bụng dưới lớn; eo gặp nhau ở một mũi nhọn
B1, B2, YW, NB = b + 266, b + 292, 362, b + 168; W_ = VO - 1; o1 = b + 122; y1 = 526; y2 = 180
tren = K(b - 20, 340).l(b - 20, CAP, o1, CAP).hv(B1, y1).to(270, (NB, YW, 199)).l(NB - 30, 340).p()
duoi = K(b - 20, 380).l(NB - 30, 380, NB, YW).to(-14, (B2, y2 + 6, 270)).vh(o1 + 4, 0).l(b - 20, 0).p()
G['B'] = U(dung(A0), chan(A0, 0, V, SL, 0), chan(A0, CAP, V, SL, 0, -1), D(U(tren, duoi), bungh(b, B1 - W_, YW + 13, CAP - H, b + 70, .60).p(), bungh(b, B2 - W_ - 2, H, YW - 13, b + 76, .60).p()))
# R
R1 = b + 270; yr = 330; tr_ = K(b - 20, yr).l(b - 20, CAP, o1, CAP).hv(R1, 514).to(270, (b + 150, yr + 4, 194)).l(b + 100, yr).p(); lx, ld = b + 62, 138; hr = geom.hw(V + 1, ld, yr + 14)
m = -ld / (yr + 14); xb = lx + ld; tip = xb + hr + 66
chanr = K(xb + hr * .4, 120).l(xb, 0, tip - RT, 0).c(tip - RT * .4, 0, tip, RT * .4, tip, RT).l(tip, TIP - RT).c(tip, TIP - RT * .4, tip - RT * .4, TIP, tip - RT, TIP).to(180, (xb + hr + m * 112, 112, 180 - math.degrees(math.atan2(1, -m)))).p()
G['R'] = U(dung(A0), chan(A0, 0, V, SL, SL - 16), chan(A0, CAP, V, SL, 0, -1), D(tr_, bungh(b, R1 - W_, yr + H, CAP - H, b + 76).p()), P((lx, yr + 14), (lx + hr, yr + 14), (xb + hr, 0), (xb, 0)), chanr)
# S
sw = 372; S1, S0 = 432, 288
G['S'] = (K(sw - 21, S1).l(sw - 9, S1, sw - 12, 662).to(154, (sw * .50, Y1, 180), (0, 530, 270), (sw * .46, 292, 325), (sw - 82, 160, 270), (sw * .48, Y0 + 26, 180), (16, S0, 98), free={(3, 2), (2, 1), (4, 1)})
          .l(4, S0, 6, 36).to(334, (sw * .50, Y0, 0), (sw, 178, 90), (sw * .54, 414, 145), (82, 548, 90), (sw * .52, Y1 - 26, 0), (sw - 21, S1, 278), free={(3, 2), (2, 1), (4, 1)}).p())
# G C
MG = 424; cx = 442; cr = 262; gx = 366; ge = gx + V
G['G'] = U(K(cx - 12, MG).l(cx, MG, cx, 664).ke(180 - goc(cx - cr, Y1 - 664, .95), cr, Y1, 180).hv(0, 350).vh(cr - 4, Y0).ke(0, ge, 62, goc(ge - cr + 4, 72, .95)).l(ge, 280, gx, 280, gx, 52).ke(180 + goc(gx - 268, 36, .9), 268, 16, 180).hv(VO, 350).vh(272, Y1 - CO - 1).t(0, cx - 12, MG, 278, .64, .56).p(), than(gx, 250, 343, V), chan(gx, 343, V, 104, 76, -1))
# C
cw, cx = 442, 426; c0 = dinh(cw, 360, 160, .98); c1 = VO + dinh(cw - 10 - VO, 304, 112, .92)
G['C'] = K(cx - 12, MG).l(cx, MG, cx, 662).ke(180 - goc(cx - 250, Y1 - 662, .95), 250, Y1, 180).hv(0, 350).vh(c0, Y0).ke(0, cw, 150, goc(cw - c0, 160, QC)).l(cw - 10, 157).ke(180 + goc(cw - 10 - c1, 112, QC), c1, 45, 180).hv(VO, 350).vh(262, Y1 - CO - 1).t(0, cx - 12, MG, 278, .64, .56).p()
# E F L T Z: thanh ngang mang mỏ đứng
MO = 234                      # mỏ cao chừng này (mẫu 182)
the = lambda r=0: U(dung(A0), chan(A0, 0, V, SL, r), chan(A0, CAP, V, SL, 0, -1))
giua = lambda x: U(mo(x, b - 9, 356 + H / 2, 356 - 112, 1, H, 76, loe=0), mo(x, b - 9, 356 - H / 2, 356 + 112, 1, H, 76, up=-1, loe=0))
G['E'] = U(the(), mo(b + 240, b - 9, CAP, CAP - MO, 1, H, 142), mo(b + 250, b - 9, 0, MO + 8, 1, H, 152, up=-1), giua(b + 168))
G['F'] = U(the(SL - 8), mo(b + 236, b - 9, CAP, CAP - MO, 1, H, 142), giua(b + 164))
G['L'] = U(hai(A0, r=0), chan(A0, CAP, V, 0, SL - 14, -1), mo(b + 226, b - 9, 0, MO + 14, 1, H, 152, up=-1))
tw = 220; G['T'] = U(dung(tw - V / 2), chan(tw - V / 2, 0, V, SL - 8, SL - 8), mo(2 * tw, tw, CAP, CAP - MO, 1, H, 142), mo(0, tw, CAP, CAP - MO, -1, H, 142))
zw = 404; zh = geom.hw(V + 4, zw - 112, CAP); G['Z'] = U(P((0, 0), (zh, 0), (zw, CAP), (zw - zh, CAP)), mo(26, zw - zh / 2, CAP, CAP - MO - 8, -1, H, 146), mo(zw - 14, zh / 2, 0, MO + 8, 1, H, 146, up=-1))


# ---- D P U J
D1 = b + 312; G['D'] = U(dung(A0), chan(A0, 0, V, SL, 0), chan(A0, CAP, V, SL, 0, -1), D(K(b - 20, 0).l(b - 20, CAP, b + 34, CAP).hv(D1, 350).vh(b + 34, 0).p(), bungh(b, D1 - VO, H, CAP - H, b + 26, .60).p()))
P1 = b + 268; yp = 286; G['P'] = U(dung(A0), chan(A0, 0, V, SL, SL - 6), chan(A0, CAP, V, SL, 0, -1), D(K(b - 20, yp).l(b - 20, CAP, b + 72, CAP).hv(P1, (yp + CAP) / 2).vh(b + 72, yp).p(), bungh(b, P1 - W_, yp + H, CAP - H, b + 52, .60).p()))
U2 = b + 222; ur = U2 + VT; UR = ur; TU = (222 - KH) / 2 - 2
UB = U(chan(A0, CAP, V, SL, TU, -1), K(A0, CAP).l(A0, 236).vh((A0 + ur) / 2 - 6, Y0).hv(ur, 252).l(ur, CAP, U2, CAP, U2, 246).vh((b + U2) / 2 + 2, 36, KN, .62).hv(b, 236, .62, KN).l(b, CAP).p(), chan(U2, CAP, VT, TU, 0, -1))
G['U'] = U(UB, chan(U2, CAP, VT, 0, SL, -1))


def moc(x, w, y0, xt, yb, dt=12, a=188, b_=20, q=.60):
    """Đuôi J j: thân đổ xuống, thuôn dần một hơi sang trái tới mũi mảnh. y0 = chỗ bắt đầu cong, xt = mũi, yb = đáy."""
    r = x + w; return K(r, y0 + 40).l(r, y0).t(270, xt + 6, yb, a, .56, .60).l(xt, yb + dt).t(b_, x, y0 + 26, 90, q, .62).l(x, y0 + 40).p()


G['J'] = U(than(A0, 150, CAP, V), chan(A0, CAP, V, SL, SL, -1), moc(A0, V, 118, A0 - 136, -146))


def chan_r(xl, w, m, l=66, y=112):
    """Chân nét chéo đậm R K k &: mép trái đi thẳng tới dòng, mép phải cong dần ra một mũi chân. xl = mép trái ở dòng, w = bề ngang của nét, m = dx / dy."""
    t = xl + w + l; return K(xl + w * .4 + m * (y + 8), y + 8).l(xl, 0, t - RT, 0).c(t - RT * .4, 0, t, RT * .4, t, RT).l(t, TIP - RT).c(t, TIP - RT * .4, t - RT * .4, TIP, t - RT, TIP).to(180, (xl + w + m * y, y, 180 - math.degrees(math.atan2(1, -m)))).p()


def tay_chan(xa, ya, top, ma, ml, wa, wl, l, r, tail=66):
    """K k: tay mảnh và chân đậm gặp nhau ở một mũi (xa, ya) sát thân."""
    ha, hl = wa * math.hypot(1, ma), wl * math.hypot(1, ml); t = (hl - ha) / (ma + ml); x = xa + ma * (top - ya); z = xa + ml * ya
    tay = P((xa, ya), (x, top), (x + ha, top), (xa + ha + ma * t, ya + t)); ch = P((xa, ya), (xa + ha + ma * t, ya + t), (z + hl, 0), (z, 0)); return U(tay, ch, chan_r(z, hl, -ml, tail)), x, ha


_k, kx, kh = tay_chan(b + 14, 350, CAP, .62, .50, 30, V + 2, 0, 0); G['K'] = U(hai(A0, r=SL - 12), _k, chanx(kx, kx + kh, CAP, -.62, 100, 62, -1))
# M N: thân mảnh bên trái, nét chéo đậm; đáy cắt bằng
a0 = A0; a1 = A0 + VT; x4 = a1 + 336; xa = a1 + 166; ys = 604; m1, m2 = (xa - a1) / ys, (x4 - xa - 20) / ys; h1, h2 = (V + 2) * math.hypot(1, m1), 31 * math.hypot(1, m2)
G['M'] = U(than(a0, 0, CAP, VT), chan(a0, 0, VT, SL, SL - 4), chan(a0, CAP, VT, SL, 0, -1), I(U(P((xa, 0), (xa - m1 * CAP, CAP), (xa - m1 * CAP + h1, CAP), (xa + h1, 0)), box(a0, 640, a0 + VT, CAP)), P((a0, CAP), (900, CAP), (xa + 20 + m2 * CAP, CAP), (xa + 20, 0), (xa, 0), (a0, 600))),
           I(P((xa + 20, 0), (xa + 20 - h2, 0), (xa + 20 - h2 + m2 * CAP, CAP), (xa + 20 + m2 * CAP, CAP)), P((xa, 0), (xa, CAP), (900, CAP), (900, 0))), than(x4, 0, CAP, V), chan(x4, 0, V, SL - 4, SL), chan(x4, CAP, V, 0, SL, -1))
nx = a1 + 266; nm = (nx - 2 - a1) / 592; nh = (V + 2) * math.hypot(1, nm)
G['N'] = U(than(a0, 0, CAP, VT), chan(a0, 0, VT, SL, SL - 4), chan(a0, CAP, VT, SL, 0, -1), I(P((nx - 2, 0), (nx - 2 - nm * CAP, CAP), (nx - 2 - nm * CAP + nh, CAP), (nx - 2 + nh, 0)), box(a0, 0, nx + VT, CAP)), than(nx, 0, CAP, VT), chan(nx, CAP, VT, SL - 4, SL, -1))


def cheo(x, top, m1, m2, w1, w2, day):
    """Một cặp nét chéo chụm xuống: x = mép trái nét đậm ở đỉnh. Trả về hình, mép phải nét đậm ở đỉnh, mép trái và phải nét mảnh ở đỉnh, đáy trái."""
    q1, q2 = w1 * math.hypot(1, m1), w2 * math.hypot(1, m2); z = x + m1 * top; e = z + day
    d = I(P((x, top), (x + q1, top), (z + q1, 0), (z, 0)), P((-900, top), (e + m2 * top, top), (e, 0), (-900, 0))); t = P((e - q2, 0), (e, 0), (e + m2 * top, top), (e - q2 + m2 * top, top))
    return d, I(t, P((x, top), (2000, top), (2000, 0), (z, 0))), x + q1, e - q2 + m2 * top, e + m2 * top, z


d_, t_, q1, q2, q3, z_ = cheo(84, CAP, .276, .260, V + 2, H + 4, 34); G['V'] = U(d_, t_, chanx(84, q1, CAP, .276, 84, 76, -1), chanx(q2, q3, CAP, -.260, 82, 72, -1))
# W: nét mảnh giữa chạm vào nét đậm thứ hai
mw, nw, KW = .250, .238, 276; d1_, t1_, q1, q2, q3, z_ = cheo(84, CAP, mw, nw, V + 1, H + 4, 32); d2_, t2_, p1, p2, p3, _ = cheo(84 + KW, CAP, mw, nw, V + 1, H + 4, 32); y_ = (q3 - 84 - KW) / (mw + nw); ye = CAP - y_
G['W'] = U(d1_, I(t1_, P((-99, 0), (84 + KW + mw * CAP, 0), (84 + KW, CAP), (-99, CAP))), d2_, t2_, chanx(84, q1, CAP, mw, 84, 66, -1), chanx(84 + KW, p1, CAP, mw, 82, 70, -1), chanx(p2, p3, CAP, -nw, 80, 72, -1))


def xx(top, x, m, w, x0, w2, l, dy=8, lech=4):
    """X x: nét đậm liền; nét mảnh hai nửa lệch nhau chút ít cho mắt đọc thành một đường. Mọi tên theo mép trái."""
    q = w * math.hypot(1, m); z = x + m * top; cx_, cy_ = x + m * top / 2 + q / 2, top / 2 + dy; a = x0; mm = 0
    for _ in range(20): u = w2 * math.hypot(1, mm); mm = (cx_ - a - u / 2) / cy_
    tx_ = a + mm * top; giua_ = lambda y: x + m * (top - y) + q / 2
    d = P((x, top), (x + q, top), (z + q, 0), (z, 0)); lo = I(P((a - lech, 0), (a + u - lech, 0), (tx_ + u - lech, top), (tx_ - lech, top)), P((-900, 0), (giua_(0), 0), (giua_(top), top), (-900, top))); hi = I(P((a + lech, 0), (a + u + lech, 0), (tx_ + u + lech, top), (tx_ + lech, top)), P((2000, 0), (giua_(0), 0), (giua_(top), top), (2000, top)))
    return U(d, lo, hi, chanx(x, x + q, top, m, l[0], l[1], -1), chanx(z, z + q, 0, -m, l[1], l[0] - 16), chanx(a - lech, a + u - lech, 0, mm, l[2], l[3]), chanx(tx_ + lech, tx_ + u + lech, top, -mm, l[3], l[2], -1))


G['X'] = xx(CAP, 84, .39, V + 2, 88, H + 4, (84, 76, 72, 88))
# Y
ym, yj = .345, 288; ys = 84 + ym * (CAP - yj); y1_ = (V + 2) * math.hypot(1, ym); y2_ = (H + 5) * math.hypot(1, .35); ye = ys + V + .35 * (CAP - yj)
G['Y'] = U(than(ys, 0, yj, V), chan(ys, 0, V, SL - 6, SL - 6), I(P((84, CAP), (84 + y1_, CAP), (ys + y1_, yj), (ys, yj)), P((0, CAP), (ye, CAP), (ys + V, yj), (0, yj))), I(P((ye - y2_, CAP), (ye, CAP), (ys + V, yj), (ys + V - y2_, yj)), P((ys, 0), (ys, yj), (84, CAP), (900, CAP), (900, 0))),
           chanx(84, 84 + y1_, CAP, ym, 84, 74, -1), chanx(ye - y2_, ye, CAP, -.35, 86, 70, -1))
# Q: O thêm một đuôi khởi mảnh trong lòng, uốn qua đáy rồi nở ra bên phải
q_ = lambda: net([(156, 60, 88), (228, 184, 0), (372, 18, 299), (506, -146, 0), (588, -78, 60)], (22, 24, 48, 50, 9))
G['Q'] = U(G['O'], q_())
