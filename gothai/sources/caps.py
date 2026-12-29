"""Chữ hoa."""
from parts import *
G = {}
A0 = SL; b = A0 + V; Y1, Y0 = CAP + OS, -OS
KH_ = 200; TR = (KH_ - KH) / 2 - 2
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
sw = 372
G['S'] = (K(sw - 23, 500).l(sw - 10, 500, sw - 12, 660).to(154, (sw * .50, Y1, 180), (0, 530, 270), (sw * .46, 292, 325), (sw - 82, 160, 270), (sw * .48, Y0 + 26, 180), (17, 220, 101), free={(3, 2), (2, 1), (4, 1)})
          .l(4, 220, 6, 38).to(334, (sw * .50, Y0, 0), (sw, 178, 90), (sw * .54, 414, 145), (82, 548, 90), (sw * .52, Y1 - 26, 0), (sw - 23, 500, 281), free={(3, 2), (2, 1), (4, 1)}).p())
# G C
cx = 442; cr = 262; gx = 366; ge = gx + V
G['G'] = U(K(cx - 13, 490).l(cx, 490, cx, 664).ke(180 - goc(cx - cr, Y1 - 664, .95), cr, Y1, 180).hv(0, 350).vh(cr - 4, Y0).ke(0, ge, 62, goc(ge - cr + 4, 72, .95)).l(ge, 280, gx, 280, gx, 52).ke(180 + goc(gx - 268, 36, .9), 268, 16, 180).hv(VO, 350).vh(272, Y1 - CO - 1).t(0, cx - 13, 490, 283, .62, .56).p(), than(gx, 250, 343, V), chan(gx, 343, V, 104, 76, -1))
