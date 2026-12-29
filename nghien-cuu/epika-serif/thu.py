"""Dựng thử vài chữ KHÔNG có trong ảnh (n h u o l t H O) chỉ từ các số trong RULES.md, để xem luật có đứng được không.
Không đồ nét nào từ ảnh. Chạy: python3 thu.py → thu.svg"""
CAP, X, TOP = 700, 514, 767                  # hoa, thường, đầu chữ l (mặt cờ). Vòng vượt 14, mũi cờ vượt 16
V, v = 96, 86                                # thân hoa (suy ra), thân thường (đo)
VO, vo = 104, 90                             # sườn vòng
MUI, MANH, THANH = 11, 19, 21                # đầu nét, đỉnh vòng, thanh ngang
CHAN, HO, SAU = 51, 61, 57                   # chân mỗi bên, chân bên hở, vết cắn cao
OS = 14
K = {'elip': .5523, 'vong': .60, 'chan': .66, 'co': .77}      # tay nắm: 55% elip thật, 60% vòng, 66% vết cắn chân, 77% vết cắn dưới cờ


class Net:
    def __init__(s, x, y): s.d = [f'M{x:.1f} {-y:.1f}']; s.p = (x, y)
    def l(s, x, y): s.d.append(f'L{x:.1f} {-y:.1f}'); s.p = (x, y); return s
    def c(s, a, b, c, d, x, y): s.d.append(f'C{a:.1f} {-b:.1f} {c:.1f} {-d:.1f} {x:.1f} {-y:.1f}'); s.p = (x, y); return s
    def ngang(s, x, y, k, j=None):           # một phần tư cung, rời điểm đầu theo phương ngang
        a, b = s.p; j = k if j is None else j; return s.c(a + (x - a) * k, b, x, y - (y - b) * j, x, y)
    def dung(s, x, y, k, j=None):            # rời điểm đầu theo phương đứng
        a, b = s.p; j = k if j is None else j; return s.c(a, b + (y - b) * k, x - (x - a) * j, y, x, y)
    def z(s): return ' '.join(s.d) + 'Z'


def chan(x, side, y=0, up=1, L=CHAN, h=SAU):
    """Chân: đầu cắt vuông dày MUI, vết cắn cong tới thân. up=-1: chân trên của chữ hoa"""
    n = Net(x - side * 20, y).l(x + side * L, y).l(x + side * L, y + up * MUI); return n.ngang(x, y + up * (MUI + h), K['chan']).l(x - side * 20, y + up * (MUI + h)).z()


def co(x, y, w=v):
    """Cờ đầu thân: mặt trên nằm ngang rồi hất lên 16, mũi vát 45° cạnh 6, sườn phải loe 8"""
    n = Net(x - CHAN, y - MUI).l(x - CHAN, y).l(x - CHAN + 22, y).c(x - CHAN + 78, y, x + w - 34, y + 3, x + w + 2, y + 16).l(x + w + 8, y + 10)
    return n.c(x + w + 2, y - 26, x + w, y - 70, x + w, y - 121).l(x, y - 121).l(x, y - MUI - 77).dung(x - CHAN, y - MUI, K['co']).z()


def hop(x0, y0, x1, y1): return Net(x0, y0).l(x1, y0).l(x1, y1).l(x0, y1).z()


def vong(cx, cy, rx, ry, w, t):
    o = lambda a, b, k, s: Net(cx, cy + b).ngang(cx + s * a, cy, k).dung(cx, cy - b, k).ngang(cx - s * a, cy, k).dung(cx, cy + b, k).z()
    return o(rx, ry, K['vong'], 1) + o(rx - w, ry - t, .62, -1)


def vom(x, x2, y=X):
    """Vòm n h: rời thân ở .79 x, gốc mảnh 17, nặng dần ra vai, xuống thân phải"""
    r = x2 + v; a = x + v
    return (Net(a - 6, y - 107).l(a - 2, y - 107).c(a + 22, y - 40, a + 62, y + OS, a + .62 * (r - a) - 6, y + OS).c(r - 30, y + OS, r, y - 62, r, y - 175).l(r, 60).l(x2, 60).l(x2, y - 185)
            .c(x2, y - 92, x2 - 22, y - 47, x2 - 58, y - 47).c(x2 - 100, y - 47, a + 14, y - 90, a, y - 146).l(a - 6, y - 146).z())


def n_(top=X, kia=160):
    x = CHAN; x2 = x + v + kia
    return [hop(x, 0, x + v, top - 104), co(x, top), chan(x, -1), chan(x + v, 1, L=CHAN - 6), vom(x, x2), hop(x2, 0, x2 + v, 90), chan(x2, -1, L=CHAN - 6), chan(x2 + v, 1)], x2 + v + CHAN


def u_(kia=160):
    x = CHAN; x2 = x + v + kia; r = x2 + v
    q = (Net(x, X - 104).l(x + v, X - 104).l(x + v, 178).c(x + v, 92, x + v + 20, 46, x + v + 56, 46).c(x + v + 96, 46, x2 - 14, 84, x2, 134).l(x2 + 6, 134).l(x2 + 6, 100)
         .l(x2 + 2, 100).c(x2 - 22, 36, x2 - 60, -OS, x + .40 * (x2 - x) + 2, -OS).c(x + 32, -OS, x, 56, x, 170).z())
    return [q, co(x, X), co(x2, X), hop(x2, 0, r, X - 104), chan(r, 1)], r + CHAN


def l_(): return [hop(CHAN, 0, CHAN + v, TOP - 104), co(CHAN, TOP), chan(CHAN, -1), chan(CHAN + v, 1)], 2 * CHAN + v
def o_(w=370): return [vong(w / 2, X / 2, w / 2, X / 2 + OS, vo, MANH)], w


def t_():
    x = 50; b = X + 4                        # thanh như f: trái 50, phải 80, đầu phải nở xuống 5
    than = Net(x, b).c(x + 34, b + 14, x + v - 26, b + 60, x + v - 11, b + 112).l(x + v, b + 112).l(x + v, 128).c(x + v, 72, x + v + 12, 48, x + v + 36, 48).c(x + v + 60, 48, x + v + 78, 66, x + v + 88, 98).l(x + v + 98, 94)
    than.c(x + v + 82, 24, x + v + 48, -OS, x + v + 4, -OS).c(x + 32, -OS, x, 26, x, 108)
    return [than.z(), hop(0, b - THANH, x + 10, b), Net(x + v - 4, b).l(x + v + 84, b).l(x + v + 84, b - THANH - 5).c(x + v + 50, b - THANH - 1, x + v + 24, b - THANH, x + v - 4, b - THANH).z()], x + v + 98


def H_(kia=212, L=60):
    x = L; x2 = x + V + kia; q = [hop(x, 0, x + V, CAP), hop(x2, 0, x2 + V, CAP), hop(x + V - 4, 350, x2 + 4, 350 + THANH)]
    for a in (x, x2):
        for y, up in ((0, 1), (CAP, -1)): q += [chan(a, -1, y, up, L), chan(a + V, 1, y, up, L)]
    return q, x2 + V + L


def O_(w=495): return [vong(w / 2, CAP / 2, w / 2, CAP / 2 + OS, VO, 24)], w


LE = {'n': (16, 16), 'h': (16, 16), 'u': (16, 16), 'l': (16, 16), 'o': (30, 30), 't': (12, 8), 'H': (18, 18), 'O': (34, 34)}
CHU = {'n': n_, 'h': lambda: n_(TOP), 'u': u_, 'l': l_, 'o': o_, 't': t_, 'H': H_, 'O': O_}


def dong(s, x=0, y=0, k=1.):
    out = ''; t = 0
    for c in s:
        if c == ' ': t += 190; continue
        q, w = CHU[c](); a, b = LE[c]; out += f'<g transform="translate({t + a:.1f},0)">' + ''.join(f'<path d="{d}"/>' for d in q) + '</g>'; t += a + w + b
    return f'<g transform="translate({x},{y}) scale({k})">{out}</g>', t * k


if __name__ == '__main__':
    a = dong('nholtuHO', 60, 900)[0] + dong('hunt lotto Hollo tunnhoO', 60, 1330, .36)[0] + dong('hunt lotto Hollo tunnhoO not out hollotuno', 60, 1500, .18)[0]
    open('thu.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3660 1560"><rect width="100%" height="100%" fill="#fff"/>{a}</svg>')
