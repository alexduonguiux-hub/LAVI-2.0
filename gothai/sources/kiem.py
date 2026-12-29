"""Kiểm hình và bảng mã của font đã dựng.  python3 kiem.py"""
import math, os, unicodedata as ud
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
import geom, build, sheet
f = TTFont(sheet.FT); gs = f.getGlyphSet(); cm = f.getBestCmap(); bad = 0
need = [ud.normalize('NFC', b + c) for b in 'aăâeêioôơuưyAĂÂEÊIOÔƠUƯY' for c in ['', '\u0300', '\u0301', '\u0309', '\u0303', '\u0323']] + list('đĐ₫') + list(build.PUNCT)
print('chữ thiếu:', [c for c in need if ord(c) not in cm] or 'không')
HOLES = {**dict.fromkeys('ADOPQRabdeopq', 1), 'B': 2, 'g': 2, **dict.fromkeys(('zero', 'four', 'six', 'nine', 'ohorn', 'Ohorn', 'dcroat', 'Dcroat', 'dong'), 1), 'eight': 2, 'ampersand': 2, 'at': 1, 'Q': 2, 'numbersign': 1, 'degree': 1, 'percent': 2, 'dollar': 2, 'uni00E5': 2, 'uni00C5': 2, 'uni00F8': 2, 'uni00D8': 2, 'uni0153': 2, 'uni00E6': 2, 'uni00C6': 1, 'uni0152': 1, 'ringcomb': 1}
for n in f.getGlyphOrder():
    p = RecordingPen(); gs[n].draw(p); cur = None; short = 0
    for v, q in p.value:
        if v == 'moveTo': cur = q[0]
        elif v in ('lineTo', 'curveTo'):
            if math.dist(cur, q[-1]) < 3: short += 1
            cur = q[-1]
    g = build.GL.get(n)
    if g is None or n == '.notdef': continue
    area = [c.area if hasattr(c, 'area') else 0 for c in g.contours]; cs = geom.flat(g, 20); a = [0.5 * sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(c, [*c[1:], c[0]])) for c in cs]
    big = max(a, key=abs); hole = sum(1 for z in a if z * big < 0); tiny = [round(abs(z)) for z in a if abs(z) < 400]; want = HOLES.get(n, HOLES.get(build.BASEOF.get(n, (n, n))[1], 0) if n in build.BASEOF else 0)
    if hole != want or tiny or short: bad += 1; print(n, chr({b: a for a, b in cm.items()}.get(n, 32)), 'lỗ', hole, 'cần', want, 'mẩu', tiny, 'đoạn ngắn', short)
for c, k in (('i', 2), ('j', 2), ('ị', 3), ('í', 2), ('ĩ', 2)):          # chấm trên còn ở i j ị, nhường chỗ cho dấu ở í ì ỉ ĩ
    m = len([*build.GL[cm[ord(c)]].contours])
    if m != k: bad += 1; print(c, 'mảnh', m, 'cần', k)
print('chữ có cờ:', bad)
