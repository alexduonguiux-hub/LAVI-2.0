"""Xem nhanh, chưa cần dựng font.  python3 nhin.py ra.png "chữ" ["chữ" ...]   |   python3 nhin.py -z ra.png chữ:x,y,nửa_khung ..."""
import sys, importlib
from fontTools.pens.svgPathPen import SVGPathPen
import subprocess, os
G = {}
for m in ('caps', 'lower', 'figs', 'marks'):
    try: G.update(importlib.import_module(m).G)
    except ModuleNotFoundError as e:
        if e.name != m: raise
from marks import CODE
NAME = dict(zip('0123456789&@!?.,:;()/+=-', 'zero one two three four five six seven eight nine ampersand at exclam question period comma colon semicolon parenleft parenright slash plus equal hyphen'.split()))
import tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); get = lambda c: G[NAME.get(c, c)] if c in G or c in NAME else G[CODE[ord(c)]]
def path(g): p = SVGPathPen(None); g.draw(p); return p.getCommands()
def ra(svg, out, w, h):
    t = os.path.join(tempfile.mkdtemp(), 'nhin.svg'); open(t, 'w').write(svg); subprocess.run(['node', os.path.join(HERE, 'svg.js'), t, os.path.abspath(out), str(w), str(h)])
if sys.argv[1] == '-z':
    q = sys.argv[3:]; n = min(5, len(q)); t = 380; s = ''
    for i, a in enumerate(q):
        c, z = a.split(':') if a[0] != ':' else (':', a[2:]); x, y, r = map(float, z.split(',')); s += f'<svg x="{i % n * t}" y="{i // n * t}" width="{t - 8}" height="{t - 8}" viewBox="{x - r} {-y - r} {2 * r} {2 * r}"><rect x="-2000" y="-2000" width="4000" height="4000" fill="#f3efe6"/><path transform="scale(1,-1)" d="{path(get(c))}" fill="#222"/></svg>'
    w, h = n * t, ((len(q) - 1) // n + 1) * t; ra(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{s}</svg>', sys.argv[2], w, h); sys.exit()
s = ''; y = 0; W = 0
for row in sys.argv[2:]:
    x = 40; y += 1080
    for c in row:
        if c == ' ': x += 200; continue
        g = get(c); b = g.bounds; s += f'<path transform="translate({x - b[0]:.0f},{y - 250}) scale(1,-1)" d="{path(g)}"/>'; x += b[2] - b[0] + 34
    W = max(W, x)
ra(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + 20:.0f} {y + 40}"><rect width="100%" height="100%" fill="#fff"/>{s}</svg>', sys.argv[1], 1950, int(1950 * (y + 40) / (W + 20)))
