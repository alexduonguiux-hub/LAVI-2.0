"""Lề, kerning, xuất font: OTF, TTF, WOFF2.  python3 build.py"""
import os, sys, math, unicodedata as ud
import numpy as np
from scipy.spatial import cKDTree
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont
import geom
with geom.remembered('gothai'):
    import caps, lower, figs, marks
from parts import *

FAMILY, VERSION = 'Got Hai', '0.100'
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT') or os.path.join(HERE, '..', 'fonts')
UPM, ASCENT, DESCENT = 1000, 1030, -290
PUNCT = dict(zip('0123456789&@!?.,:;()\'"-/+=', 'zero one two three four five six seven eight nine ampersand at exclam question period comma colon semicolon parenleft parenright quotesingle quotedbl hyphen slash plus equal'.split()))
PUNCT.update({'–': 'endash', '—': 'emdash', '‘': 'quoteleft', '’': 'quoteright', '“': 'quotedblleft', '”': 'quotedblright', '·': 'periodcentered', '…': 'ellipsis', '→': 'arrowright', '←': 'arrowleft', 'ı': 'dotlessi', 'ȷ': 'dotlessj', '•': 'bullet', '¡': 'exclamdown', '¿': 'questiondown', '‚': 'quotesinglbase', '„': 'quotedblbase', '_': 'underscore', '‹': 'guilsinglleft', '›': 'guilsinglright', '«': 'guillemotleft', '»': 'guillemotright', '\\': 'backslash', '|': 'bar', '[': 'bracketleft', ']': 'bracketright', '−': 'minus', '×': 'multiply', '÷': 'divide', '<': 'less', '>': 'greater', '#': 'numbersign', '*': 'asterisk', '°': 'degree', '%': 'percent', '$': 'dollar'})

# ---------------------------------------------------------------- lề
SER, RND = 12, 29                   # mũi chân tới mép; sườn vòng tới mép
LEFT = {**{c: SER for c in 'ABDEFHIKLMNPRUVWXYbhiklmnpruvwxyjJ'}, **{c: RND for c in 'CGOQcdeoqg'}, 'S': 32, 's': 29, 'a': 26, 'f': 12, 't': 12, 'T': 22, 'Z': 20, 'z': 20}
RIGHT = {**{c: SER for c in 'AGHIJKMNRUVWXYahiklmnduqvwxyk'}, **{c: RND for c in 'BDOPQbops'}, 'S': 30, 's': 27, **{c: 22 for c in 'CEFLTZcez'}, 'r': 16, 'f': 4, 'g': 6, 'j': 40, 't': 6, 'Q': 6}
SIDE = {'figure': 26, '0': 30, '8': 28, '4': 14, '5': 18, '7': 14, '1': 16, 'punct': 26, 'horn': (None, 10)}

GL, ADV, LSB, UNI, BASEOF = {}, {}, {}, {}, {}


def box_(p): b = p.bounds; return b[0], b[2]


def put(name, p, l, r, ink=None):
    a, b = ink or box_(p); GL[name] = mv(p, l - a); LSB[name] = l - a; ADV[name] = round(b - a + l + r)


JINK = (box_(lower.G['dotlessi'])[0], lower.b); CINK = {'J': (0, box_(caps.G['J'])[1]), 'Q': box_(caps.G['O'])}          # j J Q: lề tính theo thân, đuôi chồm ra ngoài
for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ': put(ch, caps.G[ch], LEFT[ch], RIGHT[ch] if ch != 'Q' else RND, CINK.get(ch)); UNI[ord(ch)] = ch
for ch in 'abcdefghijklmnopqrstuvwxyz':
    ink = box_(lower.G['dotlessi']) if ch == 'i' else JINK if ch == 'j' else None
    put(ch, lower.G[ch], LEFT[ch], RIGHT[ch], ink); UNI[ord(ch)] = ch
put('dotlessi', lower.G['dotlessi'], LEFT['i'], RIGHT['i']); put('dotlessj', lower.G['dotlessj'], LEFT['j'], RIGHT['j'], JINK)
for ch, n in PUNCT.items():
    if n in figs.G: s = SIDE.get(ch, SIDE['figure']) if ch.isdigit() else SIDE['punct']; put(n, figs.G[n], s, s)
    UNI[ord(ch)] = n
RI = {'uni%04X' % ord(c) for c in 'œæßÆŒ'}
for n, p in marks.G.items():
    if n in marks.TT: continue
    b, r = marks.OF[n]; src = {**caps.G, **lower.G}
    core = marks.G[r] if 'horn' in r or r == 'dcroat' else p if n in RI else src[marks.BASE.get(b, b)]; a, z = box_(core)
    if b == 'i': a, z = box_(lower.G['dotlessi'])
    if r == 'dcroat': z = box_(lower.G['d'])[1]
    if b == 'D' : a = box_(caps.G['D'])[0]
    put(n, p, LEFT[b], 10 if 'horn' in r else RIGHT[r] if n in RI else RIGHT[b], (a, z)); BASEOF[n] = (b, r)
for u, n in marks.CODE.items(): UNI[u] = n
for n, c in (('sterling', '£'), ('Euro', '€'), ('yen', '¥'), ('dong', '₫')): put(n, marks.TT[n], 20, 20); UNI[ord(c)] = n
UNI[0x20] = UNI[0xA0] = 'space'; ADV['space'] = 200; GL['space'] = None
nd = D(box(50, 0, 390, CAP), box(90, 40, 350, CAP - 40)); GL['.notdef'] = nd; ADV['.notdef'] = 440
CMB = {}; GAP_ = marks.GAPL + 10
for u, m in marks.CMB.items():
    n = m + 'comb'; UNI[ord(u)] = n; ADV[n] = 0; CMB[u] = n
    GL[n] = mv(marks.M[m], -215, X + GAP_ if m != 'dot' else -120) if m != 'horn' else mv(sung_ := marks.sung(278, X, *marks.SGT, dan=24), -372)

# ---------------------------------------------------------------- kerning: khoảng trắng giữa hai chữ
STEP = 5; YS = np.arange(DESC, CAP + 130, STEP)


def profile(n):
    """Mép phải và mép trái của mực ở từng độ cao, tính từ hai cạnh của ô chữ."""
    R, L_ = np.full(len(YS), np.inf), np.full(len(YS), np.inf); segs = []
    for c in geom.flat(GL[n], 16):
        q = np.vstack([c, c[:1]]); segs.append(np.hstack([q[:-1], q[1:]]))
    s = np.vstack(segs); y0, y1 = np.minimum(s[:, 1], s[:, 3]), np.maximum(s[:, 1], s[:, 3])
    for i, y in enumerate(YS + .5):
        k = (y0 <= y) & (y1 >= y) & (y1 > y0)
        if k.any(): x = s[k, 0] + (y - s[k, 1]) / (s[k, 3] - s[k, 1]) * (s[k, 2] - s[k, 0]); L_[i], R[i] = x.min(), ADV[n] - x.max()
    return L_, R


CLAMP = 120; prof, edge = {}, {}


def white(a, b, y0, y1):
    """Khoảng trắng trung bình, mỗi hàng không tính quá CLAMP mỗi bên: khoảng sâu hơn thì mắt không cộng thêm."""
    k = (YS >= y0) & (YS <= y1); return float(np.mean(np.minimum(prof[a][1][k], CLAMP) + np.minimum(prof[b][0][k], CLAMP)))


def pts_(n):
    """Điểm dọc viền, cách nhau không quá 6 đơn vị, gồm cả mọi đỉnh nhọn."""
    o = []
    for c in geom.flat(GL[n], 16):
        q = np.vstack([c, c[:1]])
        for a, b in zip(q[:-1], q[1:]): k = max(1, int(np.hypot(*(b - a)) / 6)); o.append(a + (b - a) * np.arange(k)[:, None] / k)
    return np.vstack(o)


def near(a, b, v=0, top=9999):
    """Khe thật giữa hai chữ khi chữ sau dịch v."""
    A, B = edge[a][0], edge[b][1]; A = A[A[:, 1] < top]; return float(B.query(A - [ADV[a] + v, 0])[0].min())


UP, LO = [c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'] + ['Ohorn', 'Uhorn'], [c for c in 'abcdefghijklmnopqrstuvwxyz'] + ['ohorn', 'uhorn', 'dcroat']
FIG = [PUNCT[c] for c in '0123456789']; END = ['period', 'comma', 'quoteright', 'quotedblright', 'hyphen']
FLOOR = 24                    # khe hẹp nhất cho phép, mũi tới mũi


def kern():
    for n in UP + LO + FIG + END + ['quoteleft', 'quotedblleft', 'exclam', 'question', 'colon', 'semicolon', 'parenleft', 'parenright']: prof[n] = profile(n); p = pts_(n); edge[n] = (p, cKDTree(p))
    # chuẩn trắng là hai vòng đứng cạnh nhau, đúng cách mẫu xếp: vòng–vòng 35, chân–vòng lùa về 0, chân–chân dừng ở FLOOR
    t = {'uu': white('O', 'O', 0, CAP) + 2, 'll': white('o', 'o', 0, X) + 2, 'ul': white('O', 'o', 0, X) + 2, 'ff': white('zero', 'zero', 0, CAP) + 2}
    K_ = {}
    def one(a, b, z, tgt, k=.72, lo=-110, hi=24):
        w = white(a, b, *z) - tgt; v = -k * w if w > 6 else (-.5 * (w + 16) if w < -16 else 0); v = min(hi, max(lo, v))
        h_ = a in ('ohorn', 'uhorn', 'Ohorn')          # sừng là một mũi hẹp ở trên cao: đứng gần hơn hai chân 8 được; phần dưới sừng vẫn giữ FLOOR
        for _ in range(8):
            d = near(a, b, v) if not h_ else min(near(a, b, v) + 2, near(a, b, v, 420))
            if d >= FLOOR - .5: break
            v += max(1.5, (FLOOR - d) * .8)
        v = int(round(v / 2) * 2); K_[a, b] = v if abs(v) >= 4 else 0
    for a in UP:
        for b in UP: one(a, b, (0, CAP), t['uu'])
        for b in LO: one(a, b, (0, X), t['ul'], .75)
    for a in LO:
        for b in LO: one(a, b, (0, X), t['ll'], .74, -50)
        for b in UP: one(a, b, (0, X), t['ul'], .5, -60)
    for a in FIG:
        for b in FIG: one(a, b, (0, CAP), t['ff'], .5, -40)
    for a in UP + LO + FIG:
        for b in ('period', 'comma'): one(a, b, (0, 160), 130, .7, -90)
        for b in ('quoteright', 'quotedblright'): one(a, b, (480, 720), 130, .5, -70)
        for b in ('hyphen',): one(a, b, (200, 320), 130, .5, -50)
        for b in ('exclam', 'question', 'colon', 'semicolon', 'parenright'): one(a, b, (0, X), 1e4, 0, 0, 0)
    for b in UP + LO:
        for a in ('quoteleft', 'quotedblleft', 'quoteright', 'parenleft', 'hyphen'):
            z = (200, 320) if a == 'hyphen' else (480, 720) if a != 'parenleft' else (0, X); one(a, b, z, 130, .5 if a != 'parenleft' else 0, -80)
    for (a, b), v in list(K_.items()):
        if not v: K_.pop((a, b))
    return K_


def features(K_):
    """Lớp phải: chữ trước. Lớp trái: chữ sau. Chữ có dấu theo chữ gốc, chữ có sừng có lớp phải riêng."""
    f = []; rc, lc = {}, {}
    for n in list(UP) + list(LO): rc[n], lc[n] = [n], [n]
    for n, (b, r) in BASEOF.items():
        if n not in rc[r]: rc[r].append(n)
        if n not in lc[b]: lc[b].append(n)
    for n in ('ohorn', 'uhorn', 'Ohorn', 'Uhorn'): lc[marks.OF[n][0]] += [x for x in lc.pop(n) if x not in lc[marks.OF[n][0]]]
    rc['i'].append('dotlessi'); lc['i'].append('dotlessi'); rc['j'].append('dotlessj'); lc['j'].append('dotlessj')
    f.append('languagesystem DFLT dflt; languagesystem latn dflt; languagesystem latn VIT;')
    for n in rc: f.append('@R_%s = [%s];' % (n, ' '.join(rc[n])))
    for n in lc: f.append('@L_%s = [%s];' % (n, ' '.join(lc[n])))
    seqs = []
    for n, ch in marks.SEQ.items():
        d = ud.normalize('NFD', ch); b = d[0]; ms = [CMB[c] for c in d[1:]]
        half = {ud.normalize('NFC', b + c): [x for x in d[1:] if x != c] for c in d[1:] if len(ud.normalize('NFC', b + c)) == 1}
        seqs.append((ms, 'sub %s %s by %s;' % (UNI[ord(b)], ' '.join(ms), n)))
        if len(ms) == 2:
            seqs.append((ms, 'sub %s %s by %s;' % (UNI[ord(b)], ' '.join(ms[::-1]), n)))
            for h, rest in half.items():
                if ord(h) in UNI: seqs.append((ms[1:], 'sub %s %s by %s;' % (UNI[ord(h)], CMB[rest[0]], n)))
    for b in 'ouOU': seqs.append(([1], 'sub %s horncomb by %shorn;' % (b, b)))
    f.append('feature ccmp {\n' + '\n'.join(sorted({s for _, s in seqs}, key=lambda s: -len(s.split(' by ')[0].split()))) + '\n} ccmp;')
    g = ['feature kern {']
    for (a, b), v in sorted(K_.items()):
        A = '@R_' + a if a in rc else '[%s]' % a; B_ = ('@L_' + b) if b in lc else None if b in ('ohorn', 'uhorn', 'Ohorn', 'Uhorn') else '[%s]' % b
        if B_: g.append('pos %s %s %d;' % (A, B_, v))
    for a in UP:                               # dấu chồm sang chữ hoa đứng trước, như ĩ sau N V: nới riêng cặp đó, không quá 26 so với cặp không dấu
        for n, (b, r) in BASEOF.items():
            if b not in LO: continue
            if n not in edge: edge[n] = (pts_(n), cKDTree(pts_(n)))
            v0 = v = K_.get((a, b), 0); d = near(a, n, v)
            while d < FLOOR - 7 and v < v0 + 26: v += 2; d = near(a, n, v)
            if v > v0 + 1: g.insert(1, 'enum pos @R_%s %s %d;' % (a, n, v))
    g.append('} kern;'); f.append('\n'.join(g)); return '\n'.join(f)


# ---------------------------------------------------------------- xuất
def draw(p, pen):
    for c in p.contours:
        for v_, q in c.segments:
            q = [(round(x), round(y)) for x, y in q]
            if v_ == 'moveTo': pen.moveTo(q[0]); cur = q[0]
            elif v_ == 'lineTo':
                if q[0] != cur: pen.lineTo(q[0]); cur = q[0]
            elif v_ == 'curveTo': pen.curveTo(*q); cur = q[-1]
            elif v_ == 'qCurveTo': a, b = q; pen.curveTo((round(cur[0] + (a[0] - cur[0]) * 2 / 3), round(cur[1] + (a[1] - cur[1]) * 2 / 3)), (round(b[0] + (a[0] - b[0]) * 2 / 3), round(b[1] + (a[1] - b[1]) * 2 / 3)), b); cur = b
            elif v_ in ('closePath', 'endPath'): pen.closePath()


def tidy(p):
    """Bỏ mẩu ngắn hơn 1.2 đơn vị và điểm nằm giữa một đoạn thẳng do phép hợp để lại."""
    import pathops
    r = pathops.Path(); pen = r.getPen()
    for c in p.contours:
        q = []; cur = None
        for v_, z in c.segments:
            if v_ in ('closePath', 'endPath'): continue
            z = [tuple(map(float, w)) for w in z]
            if v_ == 'moveTo': q.append(z[-1:]); cur = z[-1]; continue
            if math.dist(cur, z[-1]) < (3.2 if len(z) == 1 else 1.2) and len(q) > 1: continue
            q.append(z); cur = z[-1]
        if len(q) > 2 and math.dist(q[-1][-1], q[0][0]) < 1.2: q[-1] = q[-1][:-1] + [q[0][0]]
        ch = True
        while ch:
            ch = False; n = len(q)
            for i in range(1, n):
                a, b = q[i - 1][-1], q[i][-1]; nx = q[i + 1] if i + 1 < n else [q[0][0]]
                if len(q[i]) == 1 and len(nx) == 1 and nx[0] != b:
                    d = abs((b[0] - a[0]) * (nx[0][1] - a[1]) - (b[1] - a[1]) * (nx[0][0] - a[0])) / max(math.dist(a, nx[0]), 1e-6); dot = (b[0] - a[0]) * (nx[0][0] - b[0]) + (b[1] - a[1]) * (nx[0][1] - b[1])
                    if d < .35 and dot > 0: q.pop(i); ch = True; break
        pen.moveTo(q[0][0])
        for z in q[1:]: pen.lineTo(z[0]) if len(z) == 1 else pen.curveTo(*z) if len(z) == 3 else pen.qCurveTo(*z)
        pen.closePath()
    return r


def export():
    order = ['.notdef', 'space'] + [n for n in GL if n not in ('.notdef', 'space')]
    for n in order:
        if GL[n] is not None: GL[n] = tidy(GL[n])
    fea = features(kern()); names = dict(familyName=FAMILY, styleName='Regular', uniqueFontIdentifier='%s;%s' % (VERSION, FAMILY.replace(' ', '')), fullName=FAMILY + ' Regular', psName=FAMILY.replace(' ', '') + '-Regular', version='Version ' + VERSION)
    os.makedirs(OUT, exist_ok=True)
    for kind in ('otf', 'ttf'):
        fb = FontBuilder(UPM, isTTF=kind == 'ttf'); fb.setupGlyphOrder(order); fb.setupCharacterMap(UNI); gl = {}
        for n in order:
            if kind == 'otf': pen = T2CharStringPen(ADV[n], None); GL[n] is not None and draw(GL[n], pen); gl[n] = pen.getCharString()
            else: tp = TTGlyphPen(None); GL[n] is not None and draw(GL[n], Cu2QuPen(tp, .6, reverse_direction=True)); gl[n] = tp.glyph()
        if kind == 'otf': fb.setupCFF(names['psName'], {'FullName': names['fullName']}, gl, {})
        else: fb.setupGlyf(gl)
        lsb = {n: (round(GL[n].bounds[0]) if GL[n] is not None else 0) for n in order}
        fb.setupHorizontalMetrics({n: (ADV[n], lsb[n]) for n in order}); fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT); fb.setupNameTable(names)
        fb.setupOS2(sTypoAscender=ASCENT, sTypoDescender=DESCENT, sTypoLineGap=0, version=4, usWinAscent=ASCENT + 30, usWinDescent=-DESCENT + 10, sxHeight=X, sCapHeight=CAP, usWeightClass=400, usWidthClass=4, fsSelection=0x40 | 0x80, achVendID='DIZA'); fb.setupPost(); fb.font['head'].fontRevision = float(VERSION)
        addOpenTypeFeaturesFromString(fb.font, fea); path = os.path.join(OUT, '%s.%s' % (names['psName'], kind)); fb.save(path)
        if kind == 'ttf': f = TTFont(path); f.flavor = 'woff2'; f.save(path[:-3] + 'woff2')
    print(len(order), 'glyph,', fea.count('pos '), 'cặp kern'); return fea


if __name__ == '__main__': export()
