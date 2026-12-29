"""Độ xám từng chữ trong dòng thật: xếp chữ có kerning, làm mờ như nheo mắt, đọc từng chữ sáng (−) hay tối (+) hơn cả dòng, %.
python3 xam.py [font ...]     không ghi tên thì đo font vừa dựng"""
import os, random, sys
import numpy as np, uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image, ImageChops, ImageDraw
from pathops import Path
from scipy.ndimage import gaussian_filter
SETS = {'thường': ('abcdefghijklmnopqrstuvwxyz', 'noiaeut'), 'hoa': ('ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'NOIAEUT'), 'số': ('0123456789', '0123456789')}
PX = 60                                              # chiều cao x, điểm ảnh


class Flat(BasePen):
    def __init__(s): super().__init__(None); s.o = []; s.t = np.linspace(0, 1, 11)[1:, None]
    def _moveTo(s, p): s.o.append([np.array(p, float)[None]])
    def _lineTo(s, p): s.o[-1].append(np.array(p, float)[None])
    def _curveToOne(s, a, b, c): z, a, b, c = (np.array(q, float) for q in (s._getCurrentPoint(), a, b, c)); t = s.t; s.o[-1].append((1 - t) ** 3 * z + 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t * t * b + t ** 3 * c)


def text(cs, near):
    r = random.Random(4); q = list(cs * 6); r.shuffle(q); return ''.join(a + c for c in cs for a in near) + ''.join(q)


def run(path):
    f = TTFont(path); X, H = f['OS/2'].sxHeight, f['OS/2'].sCapHeight; S = PX / X; cm, gs = f.getBestCmap(), f.getGlyphSet(); fnt = hb.Font(hb.Face(hb.Blob.from_file_path(path))); im = {}; out = {}
    for k, (cs, nb) in SETS.items():
        s = text(cs, nb); buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties(); hb.shape(fnt, buf, {'liga': False}); x = 80 / S; pos = []
        for g, p in zip(buf.glyph_infos, buf.glyph_positions): pos.append((s[g.cluster], x, p.x_advance)); x += p.x_advance
        base, h = int(1.75 * PX), int(2.4 * PX); A = np.zeros((h, int(x * S) + 160), np.float32)
        for c, x0, _ in pos:
            if c not in im:
                p = Path(); gs[cm[ord(c)]].draw(p.getPen(glyphSet=gs)); p.simplify(); b = p.bounds; w = int((b[2] - b[0]) * S) + 8; m = Image.new('1', (w * 2, h * 2), 0); fl = Flat(); p.draw(fl)
                for q in fl.o: t = Image.new('1', m.size, 0); ImageDraw.Draw(t).polygon([((4 + (u - b[0]) * S) * 2, (base - v * S) * 2) for u, v in np.vstack(q)], fill=1); m = ImageChops.logical_xor(m, t)
                im[c] = np.array(m, np.float32).reshape(h, 2, w, 2).mean((1, 3)), b[0]
            a, l = im[c]; i = round((x0 + l) * S) - 4; A[:, i:i + a.shape[1]] = np.maximum(A[:, i:i + a.shape[1]], a)
        g = gaussian_filter(A[base - int((X if k == 'thường' else H) * S):base].mean(0), .4 * PX); d = {}
        for c, x0, w in pos: d.setdefault(c, []).append(g[int(x0 * S):int((x0 + w) * S)].mean())
        d = {c: float(np.mean(z)) for c, z in d.items()}; m = np.mean(list(d.values())); out[k] = {c: 100 * (d[c] / m - 1) for c in cs}
    return out


for p in sys.argv[1:] or [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'DaoTro-Regular.otf')]:
    for k, d in run(p).items(): print('%-26s %-6s lệch %4.1f |' % (os.path.basename(p)[:26], k, np.std(list(d.values()))), ' '.join('%s%+.0f' % (c, d[c]) for c in sorted(d, key=lambda c: -abs(d[c])) if abs(d[c]) >= 4))
