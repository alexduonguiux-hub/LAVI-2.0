"""Xem nhanh.  python3 nhin.py ra.png "chữ" ["chữ" ...]   |   python3 nhin.py -z ra.png chữ:x,y,nửa_khung ..."""
import sys, importlib
import numpy as np
from PIL import Image, ImageDraw, ImageChops
import geom
G = {}
with geom.remembered('gothai'):
    for m in ('caps', 'lower', 'marks', 'figs'):
        try: G.update(importlib.import_module(m).G)
        except ModuleNotFoundError as e:
            if e.name != m: raise
TEN = dict(zip('0123456789&!?.,:;()/$%#*+', 'zero one two three four five six seven eight nine ampersand exclam question period comma colon semicolon parenleft parenright slash dollar percent numbersign asterisk plus'.split()))
get = lambda k: G[TEN.get(k, k)] if TEN.get(k, k) in G else G[importlib.import_module('marks').CODE.get(ord(k)) or {'€': 'Euro', '£': 'sterling', '¥': 'yen', '₫': 'dong', '@': 'at'}[k]]
A = 6


def ve(g, k, w, h, x, y):
    m = Image.new('1', (w * A, h * A), 0)
    for q in geom.flat(g, 48): t = Image.new('1', m.size, 0); ImageDraw.Draw(t).polygon([((x + u * k) * A, (y - z * k) * A) for u, z in q], fill=1); m = ImageChops.logical_xor(m, t)
    return ImageChops.invert(m.convert('L')).resize((w, h), Image.BOX)


if __name__ == '__main__':
    if sys.argv[1] == '-z':
        q = sys.argv[3:]; n = min(4, len(q)); t = 480; im = Image.new('L', (n * t, ((len(q) - 1) // n + 1) * t), 255)
        for i, a in enumerate(q): ch, z = a.rsplit(':', 1); x, y, r = map(float, z.split(',')); k = (t - 8) / 2 / r; im.paste(ve(get(ch), k, t - 8, t - 8, (r - x) * k, (r + y) * k).point(lambda p: 30 + p * 213 // 255), (i % n * t, i // n * t))
        im.save(sys.argv[2]); sys.exit()
    rows = sys.argv[2:]; wid = lambda ch: 180 if ch == ' ' else get(ch).bounds[2] - get(ch).bounds[0] + 30; W = max(sum(map(wid, r)) for r in rows) + 80; k = min(1950 / W, .85); h = int(1090 * k); im = Image.new('L', (1950, h * len(rows)), 255)
    for i, r in enumerate(rows):
        x = 40
        for ch in r:
            if ch != ' ': g = get(ch); q = g.bounds; w = int((q[2] - q[0]) * k) + 4; s = ve(g, k, w, h, 1 - q[0] * k, 830 * k); at = (int(x * k), i * h); im.paste(ImageChops.darker(im.crop((*at, at[0] + w, at[1] + h)), s), at)
            x += wid(ch)
    im.save(sys.argv[1])
