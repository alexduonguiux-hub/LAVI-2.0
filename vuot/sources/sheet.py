"""Vẽ hình duyệt từ font đã dựng.  python3 sheet.py"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops
import geom, build
from parts import TAGS
HERE = os.path.dirname(os.path.abspath(__file__)); PV = os.path.join(HERE, '..', 'preview'); FT = os.path.join(HERE, '..', 'fonts', 'VuotTem-Regular.otf')
LAB = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'


def mask(p, size, x, y, s):
    m = Image.new('1', size, 0)
    for c in geom.flat(p, 24):
        t = Image.new('1', size, 0); ImageDraw.Draw(t).polygon([(x + a * s, y - b * s) for a, b in c], fill=1); m = ImageChops.logical_xor(m, t)
    return m


def parts_sheet(out, rows, s=.30, A=3):
    col = {'chan': (232, 74, 28), 'co': (232, 74, 28), 'moc': (200, 30, 120), 'canh': (240, 160, 0), 'thanh': (22, 110, 230), 'tay': (120, 180, 245)}
    W = max(sum(build.ADV[n] + 46 for n in r) for r in rows) * s + 60; hh = 1060 * s; im = Image.new('RGB', (int(W * A), int((hh * len(rows) + 64) * A)), 'white')
    for i, r in enumerate(rows):
        x = 30 * A; y = int((hh * i + 830 * s + 6) * A)
        for n in r:
            g = build.GL[n]; m = mask(g, im.size, x, y, s * A); im.paste((26, 26, 26), mask=m); src = {'i': 'dotlessi', 'j': 'dotlessj'}.get(n, n)
            for k in ('tay', 'thanh', 'canh', 'moc', 'co', 'chan'):
                for kk, p in TAGS.get(src, []):
                    if kk == k: im.paste(col[k], mask=ImageChops.logical_and(m, mask(geom.mv(p, build.LSB[n]), im.size, x, y, s * A)))
            x += (build.ADV[n] + 46) * s * A
    d = ImageDraw.Draw(im); f = ImageFont.truetype(LAB, 17 * A); x = 30 * A; y = im.size[1] - 46 * A
    for c, t in ((col['chan'], 'Chân ngang, chân đầu thân: vuốt nhọn'), (col['canh'], 'Chân đứng ở đầu tay: vuốt nhọn'), (col['moc'], 'Móc ở chân: vuốt nhọn'), (col['thanh'], 'Thanh ngang (crossbar): giữ nguyên'), (col['tay'], 'Tay chữ: giữ nguyên'), ((26, 26, 26), 'Thân, vòng, đầu nét: giữ nguyên')):
        d.rectangle([x, y, x + 20 * A, y + 20 * A], fill=c); d.text((x + 28 * A, y - 1 * A), t, font=f, fill=(20, 20, 20)); x += d.textlength(t, font=f) + 58 * A
    im.resize((im.size[0] // A * 2 // 2, im.size[1] // A), Image.LANCZOS).save(out); print(out, im.size[0] // A)


def goc_glyphs():
    """Bản dựng chân gốc của mọi chữ, lấy ở một tiến trình riêng (GOC=1)."""
    import subprocess, pickle
    code = "import pickle,sys,geom,caps,lower,figs; sys.stdout.buffer.write(pickle.dumps({k:[c.tolist() for c in geom.flat(g,24)] for G in (caps.G,lower.G,figs.G) for k,g in G.items()}))"
    return pickle.loads(subprocess.run([sys.executable, '-c', code], cwd=HERE, env={**os.environ, 'GOC': '1'}, capture_output=True, check=True).stdout)


def poly(size, cs, x, y, s):
    m = Image.new('1', size, 0)
    for c in cs:
        t = Image.new('1', size, 0); ImageDraw.Draw(t).polygon([(x + a * s, y - b * s) for a, b in c], fill=1); m = ImageChops.logical_xor(m, t)
    return m


def before_after(out, text, s=.62, A=3):
    """Hàng trên: chân gốc. Hàng dưới: chân vuốt, phần mực bớt đi tô nhạt."""
    g0 = goc_glyphs(); ns = N(text); W = sum(build.ADV[n] + 60 for n in ns) * s + 40; h = 1010 * s; im = Image.new('RGB', (int(W * A), int(2 * h * A)), 'white'); x = 40 * s * A
    src = {**build.caps.G, **build.lower.G, **build.figs.G}
    for n in ns:
        a = poly(im.size, g0[n], x, 770 * s * A, s * A); im.paste((26, 26, 26), mask=a); y = (h + 760 * s) * A
        o = poly(im.size, g0[n], x, y, s * A); b = poly(im.size, [c.tolist() for c in geom.flat(src[n], 24)], x, y, s * A); im.paste((255, 186, 160), mask=o); im.paste((26, 26, 26), mask=b); x += (build.ADV[n] + 60) * s * A
    im.resize((im.size[0] // A, im.size[1] // A), Image.LANCZOS).save(out); print(out, im.size[0] // A)


def specimen(out, rows, ink=(18, 30, 24), paper=(196, 224, 206), W=1500, A=2):
    """rows = (chữ, cỡ, giãn dòng). Chữ được shape bằng harfbuzz để kerning và ccmp chạy thật."""
    im = Image.new('RGB', (W * A, int(sum(r[2] for r in rows) + 110) * A), paper); d = ImageDraw.Draw(im); y = 40
    for t, z, lh in rows:
        f = ImageFont.truetype(FT, z * A, layout_engine=ImageFont.Layout.BASIC if not ImageFont.core.HAVE_RAQM else ImageFont.Layout.RAQM); y += lh; d.text((60 * A, y * A), t, font=f, fill=ink, anchor='ls')
    im.save(out); print(out, im.size, 'raqm', ImageFont.core.HAVE_RAQM)


N = lambda t: [build.UNI[ord(c)] for c in t]
if __name__ == '__main__':
    os.makedirs(PV, exist_ok=True); parts_sheet(os.path.join(PV, 'bo-phan.png'), [N('ABCDEFGHIJKLM'), N('NOPQRSTUVWXYZ'), N('abcdefghijklmnop'), N('qrstuvwxyzđĐ'), N('0123456789&@!?')], s=.24)
    before_after(os.path.join(PV, 'truoc-sau.png'), 'HEaftlngR')
    specimen(os.path.join(PV, 'mau-chu.png'), [('Vuốt Tem', 330, 290), ('ABCDEFGHIJKLM', 158, 210), ('NOPQRSTUVWXYZ', 158, 170), ('abcdefghijklmnop', 158, 170), ('qrstuvwxyz đơư', 158, 170), ('0123456789 &@!?', 158, 178), ('Thư đi đường thuỷ, tem dán mép răng cưa', 76, 140), ('Bưu cục Sài Gòn mở cửa lúc 7 giờ 30, nhận cả gói 25.000₫', 54, 84), ('Ấm ầm ẩn ẫm ậm ắt ằng ẳng ẵm ặt ế ề ể ễ ệ ố ồ ổ ỗ ộ ớ ờ ở ỡ ợ ứ ừ ử ữ ự', 44, 72)])
