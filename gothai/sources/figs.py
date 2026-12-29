"""Số, dấu câu, ký hiệu. Số cao bằng chữ hoa; thanh ngang của 2 3 5 7 đậm gần bằng thân."""
from parts import *
import caps, lower as W
from caps import chan_r, tay_chan
G = {}
VF, VR, B = 90, 99, 80         # thân, sườn vòng, thanh nặng của số
Y1, Y0 = CAP + OS, -OS; CI = CO + 2
G['zero'] = ring(0, Y0, 402, Y1, VR, CI)
# 1: cờ là một lưỡi dài, mép trên võng nhẹ
G['one'] = U(than(118, 0, 620, VF), chan(118, 0, VF, 98, 96), K(118, 560).l(208, 560, 208, CAP, 184, CAP).c(136, 656, 74, 622, 3, 606).c(1, 605, 0, 604, 0, 602).l(0, 597).c(0, 595, 1, 594, 3, 594).l(118, 594).p())
# 2: đầu là đuôi thon như a, cổ đổ xéo nở dần, chân nặng mang một mỏ
G['two'] = (K(0, 528).to(70, (176, Y1, 0), (340, 536, 270), (84, B, 226), free={(2, 1)}).l(234, B).t(0, 354, 196, 72, .62, .52).l(365, 193, 338, 0, 0, 0, 0, 30)
            .to(49, (243, 516, 90), (152, Y1 - 62, 180), (8, 520, 247), free={(1, 1)}, k0=0).p())
# 3: đầu bằng, thanh nặng có mỏ, chéo mảnh xuống eo, bụng tròn, đuôi thon
c3 = 362 - dinh(362, 216, 182, .98); i3 = 263 - dinh(254, 158, 127, .92)
G['three'] = (K(26, CAP).l(352, CAP, 352, 676, 160, 402).ke(goc(46, 12, .9), 206, 414, 0).hv(362, 206).vh(c3, Y0).ke(180, 0, 172, 180 - goc(c3, 182, .88)).l(9, 177).ke(360 - goc(i3 - 9, 127, .88), i3, 50, 0).hv(263, 214).vh(168, 388).ke(180, 131, 378, 180 + goc(37, 10, .9)).l(118, 392, 278, CAP - B, 124, CAP - B)
              .t(180, 32, 512, 266, .62, .52).l(21, 512).p())
# 4: khép kín, đỉnh cắt bằng, chân đủ hai bên
f4 = 250; y4, t4 = 156, 56; m4 = .487; h4 = 31 * math.hypot(1, m4); ln = lambda y: (y - 196) * m4
G['four'] = U(than(f4, 0, CAP, VF), chan(f4, 0, VF, 92, 90), box(9, y4, f4 + VF + 84, y4 + t4), P((0, y4), (ln(196), 196), (ln(CAP), CAP), (f4 + VF, CAP), (f4 + VF, CAP - 9), (f4, CAP - 9), (f4, 196 + (f4 - h4) / m4), (ln(196) + h4, 196), (h4, y4)))
# 5
c5, t5 = 358 - dinh(358, 240, 172, .98), 358 - dinh(305, 216, 54, .97); i5, j5 = 259 - dinh(250, 186, 122, .92), 259 - dinh(213, 172, 50, .95)
G['five'] = (K(64, CAP).l(352, CAP, 341, CAP - B, 84, CAP - B, 53, 392).ke(goc(t5 - 53, 54, .86), t5, 446, 0).hv(358, 230).vh(c5, Y0).ke(180, 0, 162, 180 - goc(c5, 172, .88)).l(9, 168).ke(360 - goc(i5 - 9, 122, .88), i5, 46, 0).hv(259, 232).vh(j5, 404).ke(180, 46, 354, 180 + goc(j5 - 46, 50, .84)).l(30, 360).p())
# 6 9: lưng là một nét từ mũi mảnh trên phải xuống sườn trái
c6 = 386 - dinh(292, 222, 82, .97); i6 = 287 - dinh(190, 176, 70, .95)
g6 = lambda: K(320, CAP + 4).to(190, (0, 296, 270), k1=.86).vh(196, Y0).hv(386, 214).vh(c6, 436).ke(180, 94, 354, 180 + goc(c6 - 94, 82, .84)).to(84, (322, CAP - 7, 12)).p()
l6 = lambda: K(97, 318).ke(goc(i6 - 97, 70, .84), i6, 388, 0).hv(287, 212).vh(194, 16).hv(95, 236).l(95, 262).p()
G['six'] = D(g6(), l6()); G['nine'] = T(G['six'], -1, 0, 0, -1, 386, CAP)
# 7
G['seven'] = K(24, CAP).l(368, CAP).to(236, (180, 0, 266)).l(79, 0).to(83, (304, CAP - B, 56)).l(122, CAP - B).t(180, 12, 512, 258, .62, .52).l(1, 512).p()
# 8: một sống đậm chạy từ trên trái xuống dưới phải, hai chỗ vắt chéo mảnh
o8 = K(262, 382).to(20, (358, 540, 90), (194, Y1, 180), (16, 520, 270), (118, 344, 325), free={(1, 1), (3, 1)}).to(198, (0, 170, 270), (195, Y0, 0), (384, 188, 90), (262, 382, 152), free={(1, 1), (3, 1)}).p()
u8 = K(233, 390).to(46, (358 - 74, 548, 90), (190, Y1 - CI, 180), (86, 562, 270), (233, 390, 330), free={(1, 1), (3, 1)}).p()
l8 = K(141, 332).to(331, (306, 152, 270), (194, 16, 180), (74, 172, 90), (141, 332, 50), free={(1, 1), (3, 1)}).p()
G['eight'] = D(o8, u8, l8)

# ---------------------------------------------------------------- dấu câu
DT = 116; r = DT / 2; pd = disc(r, r - 8, DT)
G['period'] = pd; G['colon'] = U(pd, mv(pd, 0, 356)); G['periodcentered'] = mv(pd, 0, 220); G['ellipsis'] = U(pd, mv(pd, 218), mv(pd, 436)); G['bullet'] = disc(74, 330, 148)
G['exclam'] = U(P((1, CAP), (DT - 1, CAP), (r + 10, 196), (r - 10, 196)), pd); G['exclamdown'] = T(G['exclam'], 1, 0, 0, -1, 0, X)
G['question'] = U(K(20, 506).l(9, 506, -2, 658).to(25, (150, Y1, 0), (318, 552, 270), (168, 270, 270), (178, 200, 288), free={(2, 1)}).l(168, 197).to(112, (124, 288, 90), (222, 552, 90), (144, Y1 - CI, 180), (20, 506, 260), free={(2, 1)}).p(), mv(pd, 156 - r))
G['questiondown'] = T(G['question'], -1, 0, 0, -1, 318, X)
cm = K(r, DT - 8).hv(DT, r - 6, .5523).to(270, (24, -120, 205), k0=0).l(18, -110).to(34, (70, -36, 90), (r, -6, 180), k0=0, free={(1, 0)}).hv(0, r - 8, .5523).vh(r, DT - 8, .5523).p()
G['comma'] = cm; G['semicolon'] = U(cm, mv(pd, 0, 356)); G['quoteright'] = mv(cm, 0, CAP - DT + 12); G['quoteleft'] = T(G['quoteright'], -1, 0, 0, -1, DT, 2 * CAP - 112); G['quotesinglbase'] = cm; G['quotedblbase'] = U(cm, mv(cm, 156))
for a in ('quoteright', 'quoteleft'): G[a.replace('quote', 'quotedbl')] = U(G[a], mv(G[a], 156))
q1 = P((0, CAP), (84, CAP), (49, 452), (35, 452)); G['quotesingle'] = q1; G['quotedbl'] = U(q1, mv(q1, 134))
G['hyphen'] = box(0, 212, 208, 212 + 40); G['endash'] = box(0, 219, 420, 219 + H); G['emdash'] = box(0, 219, 800, 219 + H); G['underscore'] = box(0, -120, 460, -120 + H)
gl_ = lambda x: U(K(x, 246).l(x + 112, 404, x + 126, 396).c(x + 104, 340, x + 88, 294, x + 84, 246).c(x + 88, 198, x + 104, 152, x + 126, 96).l(x + 112, 88).p())
G['guilsinglleft'] = gl_(0); G['guillemotleft'] = U(gl_(0), gl_(126)); G['guilsinglright'] = T(G['guilsinglleft'], -1, 0, 0, 1, 126, 0); G['guillemotright'] = T(G['guillemotleft'], -1, 0, 0, 1, 252, 0)
G['slash'] = P((0, -110), (30, -110), (322, 780), (292, 780)); G['backslash'] = T(G['slash'], -1, 0, 0, 1, 322, 0); G['bar'] = box(0, -200, 28, 800)
pl = K(204, 768).c(62, 668, 0, 500, 0, 312).c(0, 124, 62, -44, 204, -144).l(210, -135).c(122, -32, 92, 130, 92, 312).c(92, 494, 122, 656, 210, 759).p(); G['parenleft'] = pl; G['parenright'] = T(pl, -1, 0, 0, 1, 210, 0)
bl = U(box(0, -140, 60, 764), box(0, -140, 168, -114), box(0, 738, 168, 764)); G['bracketleft'] = bl; G['bracketright'] = T(bl, -1, 0, 0, 1, 168, 0)
e2 = 354; y2 = 366
def cong(*b): return U(*b)
G['plus'] = U(box(0, 337, 380, 337 + H), box(177, 160, 177 + H, 540)); G['minus'] = box(0, 337, 380, 337 + H); G['equal'] = U(box(0, 270, 380, 270 + H), box(0, 404, 380, 404 + H))
G['multiply'] = U(*[P((190 + a * 134 - 9, 350 - 134 + 9 * 0), (190 + a * 134 + 9, 350 - 134), (190 - a * 134 + 9, 350 + 134), (190 - a * 134 - 9, 350 + 134)) for a in (1, -1)]); G['multiply'] = U(*[P((190 - 134, 350 - s * 134 - 9 * 0 - 18 * (s < 0) * 0), (190 - 134 + 19, 350 - s * 153), (190 + 153, 350 + s * 134), (190 + 134, 350 + s * 153), (190 - 153, 350 - s * 134)) for s in (1, -1)])
G['divide'] = U(G['minus'], disc(190, 500, 86), disc(190, 200, 86)); G['less'] = P((0, 358), (360, 540), (360, 511), (58, 350), (360, 189), (360, 160), (0, 342)); G['greater'] = T(G['less'], -1, 0, 0, 1, 360, 0)
G['numbersign'] = U(P((58, 0), (86, 0), (190, CAP), (162, CAP)), P((272, 0), (300, 0), (404, CAP), (376, CAP)), box(0, 220, 440, 220 + H), box(24, 452, 464, 452 + H))
G['asterisk'] = U(*[T(P((-6, 0), (6, 0), (22, 132), (-22, 132)), math.cos(a), math.sin(a), -math.sin(a), math.cos(a), 128, CAP - 126) for a in [math.radians(72 * i) for i in range(5)]], disc(128, CAP - 126, 22)); G['degree'] = ring(0, CAP - 190, 176, CAP + OS - 14, 30, 22, .5523)
z0 = ring(0, 372, 196, CAP + 6, 52, 17); G['percent'] = U(z0, mv(z0, 384, -378), P((128, -8), (156, -8), (452, CAP + 8), (424, CAP + 8)))
ar = K(620, 350).c(536, 366, 462, 424, 424, 516).l(411, 511).c(428, 446, 448, 402, 476, 363).l(476, 337).c(448, 298, 428, 254, 411, 189).l(424, 184).c(462, 276, 536, 334, 620, 350).p()
G['arrowright'] = U(box(0, 337, 570, 363), ar); G['arrowleft'] = T(G['arrowright'], -1, 0, 0, 1, 620, 0)
# &: vòng số 8 hở, chân chéo đậm như R, tay mảnh mang chân
m_ = .66; hw_ = V * math.hypot(1, m_); xl = 372; L = lambda y: (xl - m_ * y, y); R = lambda y: (xl + hw_ - m_ * y, y); ga = 270 + math.degrees(math.atan(m_))      # L R: hai mép của nét chéo ở độ cao y
my = .34; tay = lambda y: 400 + my * (y - 150); gt = math.degrees(math.atan2(1, my)); WT, YT = 33, 384      # tay phải: vòng dưới chạy xuyên qua nét chéo rồi đi thẳng lên, một hơi
o_a = lambda: K(*R(384)).to(28, (362, 558, 90), (206, Y1, 180), (48, 554, 270), (*L(372), ga), free={(1, 1), (3, 1)}).p()
u_a = lambda: K(*R(410)).to(48, (282, 562, 90), (206, Y1 - CI, 180), (122, 566, 270), (*R(410), ga), free={(1, 1), (3, 1)}).p()
d_a = lambda: (K(*L(364)).to(204, (0, 174, 270), (182, Y0, 0), (tay(230) + WT, 230, gt), k1=0, free={(1, 1)}).l(tay(YT) + WT, YT, tay(YT), YT, tay(230), 230)
               .to(180 + gt, (206, 32, 180), (94, 188, 90), (*L(340), 52), k0=0, free={(2, 1)}).p())
G['ampersand'] = U(D(o_a(), u_a()), d_a(), P(L(0), R(0), R(396), L(373)), chan_r(xl, hw_, -m_, 58), chanx(tay(YT), tay(YT) + WT, YT, -my, 92, 62, -1, hb=80))
# tiền tệ
G['dollar'] = U(caps.G['S'], *[I(P((128, -110), (158, -110), (246, 800), (216, 800)), b) for b in (box(0, 660, 900, 900), box(0, -200, 900, 60))], P((128, -110), (158, -110), (246, 800), (216, 800)))
# @: chữ a đứng trong một vòng mảnh, đuôi a chạy thẳng vào vòng
_a = D(W.G['a'], box(W.ax - 1, -40, 420, 62))
G['at'] = T(U(_a, net([(W.ax + v / 2, 96, 270), (366, 6, 0), (566, 290, 90), (166, 694, 180), (-206, 236, 270), (176, -200, 0), (430, -142, 28)], (v, 30, 27, 25, 34, 26, 12))), .94, 0, 0, .94, 0, 20)
