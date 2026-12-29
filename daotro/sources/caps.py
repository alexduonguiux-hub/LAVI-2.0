"""Chữ hoa."""
from parts import *
G = {}
A0 = SL                       # mép trái của thân đầu tiên


def lobe(x, y0, y1, xo, w, rx, t=MT):
    """Bụng B D P R: nửa vòng ngoài và lòng."""
    cy = (y0 + y1) / 2; c = xo - rx; xi = xo - w; ci = c + 6
    return K(x, y0).l(c, y0).hv(xo, cy).vh(c, y1).l(x, y1).p(), K(x - 1, y0 + t).l(ci, y0 + t).hv(xi, cy, KL).vh(ci, y1 - t, KL).l(x - 1, y1 - t).p()


F2 = (SL, SL); b = A0 + V
G['H'] = U(stem(A0, 0, CAP, foot_=F2, head=F2), stem(b + 238, 0, CAP, foot_=F2, head=F2), box(b - 4, 342, b + 242, 342 + H))
G['I'] = stem(A0, 0, CAP, foot_=F2, head=F2)
G['T'] = U(stem(192, 0, CAP - 4, foot_=(100, 100)), box(150, CAP - H, 330, CAP), wing(0, CAP, CAP - H, 168, 496), wing(480, CAP, CAP - H, 312, 496))
G['E'] = U(stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, 0)), box(b - 4, CAP - H, 320, CAP), wing(456, CAP, CAP - H, 300, 504), box(b - 4, 0, 320, H), wing(474, 0, H, 300, 214), box(b - 4, 346, 270, 346 + H), wing(340, 356, 346, 262, 246), wing(340, 356, 346 + H, 262, 467))
G['F'] = U(stem(A0, 0, CAP, foot_=(SL, SO), head=(SL, 0)), box(b - 4, CAP - H, 320, CAP), wing(456, CAP, CAP - H, 300, 504), box(b - 4, 328, 270, 328 + H), wing(342, 338, 328, 262, 228), wing(342, 338, 328 + H, 262, 449))
G['L'] = U(stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, SO)), box(b - 4, 0, 300, H), wing(462, 0, H, 278, 244))

OW = 492
G['O'] = ring(0, -OS, OW, CAP + OS, VO, MT)
o, i = lobe(b - 4, 0, CAP, 524, VO, 266); G['D'] = U(D(o, i), stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, 0)))
o, i = lobe(b - 4, 296, CAP, 462, 100, 196); G['P'] = U(D(o, i), stem(A0, 0, CAP, foot_=(SL, SO), head=(SL, 0)))
o1, i1 = lobe(b - 4, 350, CAP, 446, 92, 174); o2, i2 = lobe(b - 4, 0, 350 + MT, 482, 98, 194); G['B'] = U(D(U(o1, o2), i1, i2), stem(A0, 0, CAP, foot_=(SL, 0), head=(SL, 0)))
o, i = lobe(b - 4, 320, CAP, 464, 96, 194)
# R: chân rơi từ bụng thành thân, đuôi mảnh dần rồi cắt vuông, cùng đuôi với a t
leg = K(236, 320).l(268, 320).c(330, 320, 350, 276, 350, 210).l(350, 118).c(350, 34, 390, -OS, 448, -OS).c(508, -OS, 544, 24, 560, 104).l(549, 107).c(530, 58, 508, 38, 482, 38).c(454, 38, 444, 66, 444, 118).l(444, 206).c(444, 280, 412, 326, 338, 342).l(236, 342).p()
G['R'] = U(D(o, i), leg, stem(A0, 0, CAP, foot_=(SL, 74), head=(SL, 0)))

UR = 484; ub = K(A0, CAP).l(A0, 214).vh(298, -OS, .60).hv(UR, 214, .60).l(UR, CAP, UR - VT, CAP, UR - VT, 220).vh(316, 34, KL).hv(b, 220, KL).l(b, CAP).p()
UB = U(ub, foot(A0, CAP, -1, -1), foot(b, CAP, 1, -1), foot(UR - VT, CAP, -1, -1)); G['U'] = U(UB, foot(UR, CAP, 1, -1))
jx = 182; G['J'] = U(duoi(jx, jx + V, 210, -OS, 98, 0, 184, MT + 3).l(jx, 230, jx + V, 230).p(), stem(jx, 220, CAP, V, head=(SL, SL)))          # J đứng trên dòng, mỏ là mỏ dưới của S

# ---- C G S: đầu trên là mỏ, đuôi C cắt vuông như e
TI = CAP + OS - MT - 2; mid = CAP / 2
G['C'] = (K(436, 158).c(414, 48, 350, -OS, 252, -OS).hv(0, mid).vh(246, CAP + OS).c(*vai(246, CAP + OS, 420, CAP - VAI)).mo(488, 254, TI).hv(VO - 1, mid, KL).vh(280, 30, KL).c(350, 30, 402, 84, 425, 163).p())
G['G'] = U(K(368, 60).c(342, 10, 300, -OS, 246, -OS).hv(0, mid).vh(246, CAP + OS).c(*vai(246, CAP + OS, 420, CAP - VAI)).mo(488, 254, TI).hv(VO, mid, KL).vh(258, 14, KL).c(310, 14, 346, 48, 368, 104).l(392, 104, 392, 60).p(), box(368, 0, 368 + V, 318), foot(368, 318, -1, -1, 88), foot(368 + V, 318, 1, -1, 58))

to = soft([(170, CAP + OS, 180), (0, 536, 270), (142, 308, 322), (261, 152, 270), (158, 13, 180)], g2=8)
bo = soft([(168, -OS, 0), (344, 166, 90), (204, 392, 142), (83, 556, 90), (180, TI, 0)], g2=8)
s_ = K(170, CAP + OS).s(to).om(0, 222).l(0, VAI).c(*back(168, -OS, 0, VAI)).s(bo); xt, yt = s_.e
G['S'] = P(*s_.q, *turn(K(328, CAP - VAI).mo(488, xt, yt).q), back(170, CAP + OS, 328, CAP - VAI))

# ---- nét chéo
OUT, INN = 66, 100             # chân nét chéo: phía ngoài, phía trong
q, e = vee(60, -LO, CAP, .258, .248, DV2, DT2)
G['V'] = U(q, foot(e[0], CAP, -1, -1, OUT, .258), foot(e[1], CAP, 1, -1, INN - 12, .258), foot(e[2], CAP, -1, -1, INN - 6, -.248), foot(e[3], CAP, 1, -1, OUT + 6, -.248))
q, e = vee(60, -LO, CAP, .250, .260, DT2, DV2); r = e[3] + 60; q = T(q, 1, 0, 0, -1, 0, CAP)                         # A: hai nét của V lật xuống
yb = 210; G['A'] = U(q, box(e[0] + .250 * yb + 10, yb, e[3] - .260 * yb - 30, yb + H), foot(e[0], 0, -1, 1, OUT + 6, .250), foot(e[1], 0, 1, 1, INN - 6, .250), foot(e[2], 0, -1, 1, INN - 12, -.260), foot(e[3], 0, 1, 1, OUT, -.260))
m1, m2 = .238, .226; q, e = vee(60, -LO, CAP, m1, m2, DV, DT); dx = e[3] - e[1] + 40; a2 = e[0] + dx
q1 = D(q, P((a2, CAP), (a2 + m1 * 300, CAP - 300), (a2 + 400, CAP - 300), (a2 + 400, CAP + 9), (a2, CAP + 9)))
G['W'] = U(q1, mv(q, dx), foot(e[0], CAP, -1, -1, OUT, m1), foot(e[1], CAP, 1, -1, 84, m1), foot(a2, CAP, -1, -1, 74, m1), foot(e[1] + dx, CAP, 1, -1, 84, m1), foot(e[2] + dx, CAP, -1, -1, 84, -m2), foot(e[3] + dx, CAP, 1, -1, OUT + 6, -m2))
xr = 474; n = (xr - NHON - A0) / (CAP + LO)
G['N'] = U(stem(A0, 0, CAP, VT, foot_=F2, head=(SL, 0)), I(slant(xr - NHON, -LO, CAP, -n, DV), box(A0, -LO, xr, CAP)), box(xr - VT, -LO, xr, CAP), foot(xr - VT, CAP, -1, -1), foot(xr, CAP, 1, -1))
mm, m2 = .284, .274; q, e = vee(A0, -LO, CAP, mm, m2, DV - 2, DT); xs = e[3] - 8
G['M'] = U(q, stem(A0, 0, CAP, VT, foot_=(SL, 78), head=(SL, 0)), stem(xs, 0, CAP, V, foot_=(SL, SL), head=(0, SL)), box(e[2], CAP - 26, xs + 6, CAP))
kx = .68; wk = hwid(DT, kx); lx = .41; wl = hwid(DV, lx); at = 392                 # K: tay mảnh, chân đậm mọc từ tay
arm = D(slant(at - kx * 500, 200, CAP, kx, DT), box(-300, 0, b - 6, CAP)); ln = lambda y: at - (CAP - y) * kx + wk / 2; x0 = 419
leg = D(slant(x0, 0, 540, -lx, DV), P((ln(-50), -50), (ln(CAP), CAP), (-400, CAP), (-400, -50)))
G['K'] = U(stem(A0, 0, CAP, foot_=F2, head=F2), arm, leg, foot(at, CAP, -1, -1, 80, -kx), foot(at + wk, CAP, 1, -1, 52, -kx), foot(x0, 0, -1, 1, 84, -lx), foot(x0 + wl, 0, 1, 1, 60, -lx))
mx = (42 - 370) / CAP; a, c = hwid(DV, mx), hwid(DT, .46)
G['X'] = U(cross(0, CAP, 350, ((370, mx), (42, mx)), ((60, .466), (396, .446)), a, c), foot(42, CAP, -1, -1, 50, -mx), foot(42 + a, CAP, 1, -1, 96, -mx), foot(396, CAP, -1, -1, 96, -.446), foot(396 + c, CAP, 1, -1, 58, -.446),
          foot(60, 0, -1, 1, 62, .466), foot(60 + c, 0, 1, 1, 98, .466), foot(370, 0, -1, 1, 92, mx), foot(370 + a, 0, 1, 1, 50, mx))
y1, y2 = .400, .384; a, c = hwid(DV2, y1), hwid(DT2, y2); yj = 280; sx = 218; l0 = sx - y1 * (CAP - yj); rr = sx + V + y2 * (CAP - yj)
G['Y'] = U(P((l0, CAP), (l0 + a, CAP), (sx + V, yj + 14), (sx + V, yj - 40), (sx, yj - 40), (sx, yj)), P((rr - c, CAP), (rr, CAP), (sx + V, yj), (sx + V, yj - 40), (sx + 60, yj - 40), (sx + V - c, yj)), stem(sx, 0, yj, foot_=(92, 92)),
          foot(l0, CAP, -1, -1, OUT, y1), foot(l0 + a, CAP, 1, -1, INN, y1), foot(rr - c, CAP, -1, -1, INN, -y2), foot(rr, CAP, 1, -1, OUT + 6, -y2))
zt = 440; wz = hwid(DV, .47); z = (zt - wz) / (CAP - 0) ; wz = hwid(DV, z)
G['Z'] = U(slant(0, 0, CAP, (zt - wz) / CAP, DV), box(130, CAP - H, zt - 20, CAP), wing(14, CAP, CAP - H, 180, 504), box(20, 0, 320, H), wing(zt + 14, 0, H, 284, 214))
# ---- Q: đuôi rời đáy vòng, nở giữa rồi thon về nhát cắt
G['Q'] = U(G['O'], mv(K(232, -OS + 4).c(266, -22, 284, -56, 310, -96).c(338, -138, 374, -166, 424, -166).c(476, -166, 516, -138, 540, -90).l(530, -84).c(508, -106, 486, -114, 462, -112).c(416, -108, 392, -76, 366, -42).c(344, -14, 326, 0, 292, 13).l(262, 4).l(240, 2).p(), 8))
