"""Kiểm: vuốt nhọn có chỉ đụng vào chân và móc không; crossbar, tay, thân có còn nguyên không.  python3 kiem.py"""
import numpy as np
import sheet, build, geom
from parts import TAGS
from fontTools.ttLib import TTFont
import unicodedata as ud, os
S, SZ, X0, Y0 = .5, (520, 620), 70, 400
g0 = sheet.goc_glyphs(); src = {**build.caps.G, **build.lower.G, **build.figs.G}; bad = 0; n = 0; touched = []; same = []
for k, g in src.items():
    a = np.array(sheet.poly(SZ, g0[k], X0, Y0, S)); b = np.array(sheet.poly(SZ, [c.tolist() for c in geom.flat(g, 24)], X0, Y0, S)); d = a ^ b; n += 1
    (touched if d.sum() > 25 else same).append(k)
    for kind, p in TAGS.get(k, []):
        if kind in ('thanh', 'tay'):
            m = np.array(sheet.poly(SZ, [c.tolist() for c in geom.flat(p, 24)], X0, Y0, S)); c_ = m.copy(); m[1:-1, 1:-1] = c_[1:-1, 1:-1] & c_[:-2, 1:-1] & c_[2:, 1:-1] & c_[1:-1, :-2] & c_[1:-1, 2:]; o = np.zeros_like(m)          # bỏ viền một điểm ảnh: chỗ đó chỉ là làm tròn
            for kk, q in TAGS[k]:
                if kk in ('chan', 'canh', 'co', 'moc'): o |= np.array(sheet.poly(SZ, [c.tolist() for c in geom.flat(q, 24)], X0, Y0, S))
            e = int((d & m & ~o).sum())
            if e > 6: bad += 1; print('ĐỔI', k, kind, e)
print(n, 'chữ; thanh và tay bị đổi:', bad); print('không đổi gì so với bản y mẫu:', ' '.join(same))
f = TTFont(sheet.FT); cm = f.getBestCmap(); need = [ud.normalize('NFC', b + c) for b in 'aăâeêioôơuưyAĂÂEÊIOÔƠUƯY' for c in ['', '\u0300', '\u0301', '\u0309', '\u0303', '\u0323']] + list('đĐ₫')
print('chữ Việt thiếu:', [c for c in need if ord(c) not in cm] or 'không')
print('chữ i j ị thiếu chấm trên:', [c for c, k in (('i', 2), ('j', 2), ('ị', 3)) if len([*build.GL[f.getBestCmap()[ord(c)]].contours]) != k] or 'không')
