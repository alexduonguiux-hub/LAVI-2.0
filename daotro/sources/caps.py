"""Chữ hoa."""
from parts import *
G = {}
A0 = SL                       # mép trái của thân đầu tiên


def lobe(x, y0, y1, xo, w, rx, t=MT):
    """Bụng B D P R: nửa vòng ngoài và lòng."""
    cy = (y0 + y1) / 2; c = xo - rx; xi = xo - w; ci = c + 6
    return K(x, y0).l(c, y0).hv(xo, cy).vh(c, y1).l(x, y1).p(), K(x - 1, y0 + t).l(ci, y0 + t).hv(xi, cy, KL).vh(ci, y1 - t, KL).l(x - 1, y1 - t).p()


F2 = (SL, SL); b = A0 + V
G['H'] = U(stem(A0, 0, CAP, foot_=F2, head=F2), stem(b + 222, 0, CAP, foot_=F2, head=F2), box(b - 4, 342, b + 226, 342 + H))
G['I'] = stem(A0, 0, CAP, foot_=F2, head=F2)
G['T'] = U(stem(192, 0, CAP - 4, foot_=(100, 100)), box(150, CAP - H, 330, CAP), wing(0, CAP, CAP - H, 168, 496), wing(480, CAP, CAP - H, 312, 496))
G['E'] = U(stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, 0)), box(b - 4, CAP - H, 320, CAP), wing(456, CAP, CAP - H, 300, 504), box(b - 4, 0, 320, H), wing(474, 0, H, 300, 214), box(b - 4, 346, 270, 346 + H), wing(340, 356, 346, 262, 246), wing(340, 356, 346 + H, 262, 467))
G['F'] = U(stem(A0, 0, CAP, foot_=(SL, SO), head=(SL, 0)), box(b - 4, CAP - H, 320, CAP), wing(456, CAP, CAP - H, 300, 504), box(b - 4, 328, 270, 328 + H), wing(342, 338, 328, 262, 228), wing(342, 338, 328 + H, 262, 449))
G['L'] = U(stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, SO)), box(b - 4, 0, 300, H), wing(462, 0, H, 278, 244))

OW = 476
G['O'] = ring(0, -OS, OW, CAP + OS, VO, MT)
o, i = lobe(b - 4, 0, CAP, 514, VO, 262); G['D'] = U(D(o, i), stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, 0)))
o, i = lobe(b - 4, 296, CAP, 462, 99, 196); G['P'] = U(D(o, i), stem(A0, 0, CAP, foot_=(SL, SO), head=(SL, 0)))
o1, i1 = lobe(b - 4, 350, CAP, 440, 94, 172); o2, i2 = lobe(b - 4, 0, 350 + MT, 474, 101, 190); G['B'] = U(D(U(o1, o2), i1, i2), stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, 0)))
o, i = lobe(b - 4, 320, CAP, 456, 97, 190)
# R: chân rơi từ bụng thành thân, đuôi mảnh dần rồi cắt vuông, cùng đuôi với a t
leg = K(236, 320).l(262, 320).c(322, 320, 340, 276, 340, 210).l(340, 118).c(340, 34, 380, -OS, 440, -OS).c(500, -OS, 536, 24, 552, 104).l(541, 107).c(522, 58, 500, 38, 474, 38).c(446, 38, 436, 66, 436, 118).l(436, 206).c(436, 280, 404, 326, 330, 342).l(236, 342).p()
G['R'] = U(D(o, i), leg, stem(A0, 0, CAP, foot_=(SL, 74), head=(SL, 0)))

ub = K(A0, CAP).l(A0, 214).vh(309, -OS, .60).hv(506, 214, .60).l(506, CAP, 506 - VT, CAP, 506 - VT, 220).vh(328, 34, KL).hv(b, 220, KL).l(b, CAP).p()
UB = U(ub, foot(A0, CAP, -1, -1), foot(b, CAP, 1, -1), foot(506 - VT, CAP, -1, -1)); G['U'] = U(UB, foot(506, CAP, 1, -1))
G['J'] = U(K(188 + V, CAP).l(188 + V, 150).c(188 + V, 40, 224, -OS, 130, -OS).c(66, -OS, 16, 24, 0, 100).l(11, 104).c(30, 56, 62, 32, 104, 32).c(162, 32, 188, 70, 188, 160).l(188, CAP).p(), foot(188, CAP, -1, -1, 118), foot(188 + V, CAP, 1, -1))

# ---- C G S: đầu trên là mỏ, đuôi C cắt vuông như e
TI = CAP + OS - MT - 2; mid = CAP / 2
G['C'] = (K(424, 158).c(402, 48, 338, -OS, 244, -OS).hv(0, mid).vh(238, CAP + OS).c(*vai(238, CAP + OS, 408, CAP - VAI)).mo(488, 246, TI).hv(VO - 1, mid, KL).vh(272, 30, KL).c(340, 30, 390, 84, 413, 163).p())
G['G'] = U(K(356, 60).c(330, 10, 290, -OS, 238, -OS).hv(0, mid).vh(238, CAP + OS).c(*vai(238, CAP + OS, 410, CAP - VAI)).mo(488, 246, TI).hv(VO, mid, KL).vh(250, 14, KL).c(300, 14, 334, 48, 356, 104).l(380, 104, 380, 60).p(), box(356, 0, 356 + V, 318), foot(356, 318, -1, -1, 88), foot(356 + V, 318, 1, -1, 58))

to = soft([(170, CAP + OS, 180), (0, 536, 270), (138, 304, 322), (257, 152, 270), (158, 13, 180)], g2=8)
bo = soft([(168, -OS, 0), (344, 166, 90), (206, 398, 142), (86, 556, 90), (180, TI, 0)], g2=8)
s_ = K(170, CAP + OS).s(to).om(0, 222).l(0, VAI).c(*back(168, -OS, 0, VAI)).s(bo); xt, yt = s_.e
G['S'] = P(*s_.q, *turn(K(328, CAP - VAI).mo(488, xt, yt).q), back(170, CAP + OS, 328, CAP - VAI))

# ---- nét chéo
OUT, INN = 66, 100             # chân nét chéo: phía ngoài, phía trong
q, e = vee(60, -LO, CAP, .272, .262, DV, DT)
G['V'] = U(q, foot(e[0], CAP, -1, -1, OUT, .272), foot(e[1], CAP, 1, -1, INN - 6, .272), foot(e[2], CAP, -1, -1, INN, -.262), foot(e[3], CAP, 1, -1, OUT + 6, -.262))
q, e = vee(60, -LO, CAP, .262, .272, DT, DV); r = e[3] + 60; q = T(q, 1, 0, 0, -1, 0, CAP)                         # A: hai nét của V lật xuống
yb = 210; G['A'] = U(q, box(e[0] + .262 * yb + 10, yb, e[3] - .272 * yb - 30, yb + H), foot(e[0], 0, -1, 1, OUT + 6, .262), foot(e[1], 0, 1, 1, INN, .262), foot(e[2], 0, -1, 1, INN - 6, -.272), foot(e[3], 0, 1, 1, OUT, -.272))
m1, m2 = .238, .226; q, e = vee(60, -LO, CAP, m1, m2, DV, DT); dx = e[3] - e[1] + 40; a2 = e[0] + dx
q1 = D(q, P((a2, CAP), (a2 + m1 * 300, CAP - 300), (a2 + 400, CAP - 300), (a2 + 400, CAP + 9), (a2, CAP + 9)))
G['W'] = U(q1, mv(q, dx), foot(e[0], CAP, -1, -1, OUT, m1), foot(e[1], CAP, 1, -1, 84, m1), foot(a2, CAP, -1, -1, 74, m1), foot(e[1] + dx, CAP, 1, -1, 84, m1), foot(e[2] + dx, CAP, -1, -1, 84, -m2), foot(e[3] + dx, CAP, 1, -1, OUT + 6, -m2))
xr = 474; n = (xr - NHON - A0) / (CAP + LO)
G['N'] = U(stem(A0, 0, CAP, VT, foot_=F2, head=(SL, 0)), I(slant(xr - NHON, -LO, CAP, -n, DV), box(A0, -LO, xr, CAP)), box(xr - VT, -LO, xr, CAP), foot(xr - VT, CAP, -1, -1), foot(xr, CAP, 1, -1))
mm, m2 = .262, .252; q, e = vee(A0, -LO, CAP, mm, m2, DV - 2, DT); xs = e[3] - 8
G['M'] = U(q, stem(A0, 0, CAP, VT, foot_=(SL, 78), head=(SL, 0)), stem(xs, 0, CAP, V, foot_=(SL, SL), head=(0, SL)), box(e[2], CAP - 26, xs + 6, CAP))
kx = .72; wk = hwid(DT, kx); lx = .47; wl = hwid(DV, lx); at = 392                 # K: tay mảnh, chân đậm mọc từ tay
arm = D(slant(at - kx * 500, 200, CAP, kx, DT), box(-300, 0, b - 6, CAP)); ln = lambda y: at - (CAP - y) * kx + wk / 2; x0 = 398
leg = D(slant(x0, 0, 540, -lx, DV), P((ln(-50), -50), (ln(CAP), CAP), (-400, CAP), (-400, -50)))
G['K'] = U(stem(A0, 0, CAP, foot_=F2, head=F2), arm, leg, foot(at, CAP, -1, -1, 80, -kx), foot(at + wk, CAP, 1, -1, 52, -kx), foot(x0, 0, -1, 1, 84, -lx), foot(x0 + wl, 0, 1, 1, 60, -lx))
a, c = hwid(DV, .47), hwid(DT, .46)
G['X'] = U(cross(0, CAP, 350, ((370, -.462), (42, -.474)), ((60, .466), (396, .446)), a, c), foot(42, CAP, -1, -1, 50, .474), foot(42 + a, CAP, 1, -1, 96, .474), foot(396, CAP, -1, -1, 96, -.446), foot(396 + c, CAP, 1, -1, 58, -.446),
          foot(60, 0, -1, 1, 62, .466), foot(60 + c, 0, 1, 1, 98, .466), foot(370, 0, -1, 1, 92, -.462), foot(370 + a, 0, 1, 1, 50, -.462))
y1, y2 = .418, .402; a, c = hwid(DV, y1), hwid(DT, y2); yj = 280; sx = 218; l0 = sx - y1 * (CAP - yj); rr = sx + V + y2 * (CAP - yj)
G['Y'] = U(P((l0, CAP), (l0 + a, CAP), (sx + V, yj + 14), (sx + V, yj - 40), (sx, yj - 40), (sx, yj)), P((rr - c, CAP), (rr, CAP), (sx + V, yj), (sx + V, yj - 40), (sx + 60, yj - 40), (sx + V - c, yj)), stem(sx, 0, yj, foot_=(92, 92)),
          foot(l0, CAP, -1, -1, OUT, y1), foot(l0 + a, CAP, 1, -1, INN, y1), foot(rr - c, CAP, -1, -1, INN, -y2), foot(rr, CAP, 1, -1, OUT + 6, -y2))
zt = 440; wz = hwid(DV, .47); z = (zt - wz) / (CAP - 0) ; wz = hwid(DV, z)
G['Z'] = U(slant(0, 0, CAP, (zt - wz) / CAP, DV), box(130, CAP - H, zt - 20, CAP), wing(14, CAP, CAP - H, 180, 504), box(20, 0, 320, H), wing(zt + 14, 0, H, 284, 214))
# ---- Q: đuôi rời đáy vòng, nở giữa rồi thon về nhát cắt
G['Q'] = U(G['O'], K(232, -OS + 4).c(266, -22, 284, -56, 310, -96).c(338, -138, 374, -166, 424, -166).c(476, -166, 516, -138, 540, -90).l(530, -84).c(508, -106, 486, -114, 462, -112).c(416, -108, 392, -76, 366, -42).c(344, -14, 326, 0, 292, 13).l(262, 4).l(240, 2).p())
