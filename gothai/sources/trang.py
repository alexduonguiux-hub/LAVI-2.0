"""Dựng trang gõ thử từ font đã xuất: ../preview/index.html, một file, mở thẳng được.  python3 trang.py"""
import base64, hashlib, json, os, unicodedata as ud
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, '..', 'fonts', 'GotHai-Regular'); f = TTFont(F + '.otf'); gs = f.getGlyphSet(); GL = {}
for u, n in sorted(f.getBestCmap().items()):
    if n in ('space',) or n.endswith('comb') or n in GL: continue
    p = RecordingPen(); gs[n].draw(p); GL[n] = [chr(u), gs[n].width, ''.join({'moveTo': 'M', 'lineTo': 'L', 'curveTo': 'C', 'closePath': 'Z', 'endPath': 'Z'}[v] + ' '.join('%g %g' % z for z in q) for v, q in p.value)]
VN = set('ăâđêôơưĂÂĐÊÔƠƯ') | {ud.normalize('NFC', b + t) for b in 'aăâeêioôơuưyAĂÂEÊIOÔƠUƯY' for t in '\u0300\u0301\u0309\u0303\u0323'}
def nhom(c):
    if c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ': return 'Chữ hoa'
    if c in 'abcdefghijklmnopqrstuvwxyz': return 'Chữ thường'
    if c in '0123456789': return 'Số'
    if c in VN: return 'Tiếng Việt, chữ hoa' if c.isupper() else 'Tiếng Việt, chữ thường'
    if c.isalpha() and c not in 'ªº': return 'Latin khác'
    return 'Tiền tệ, phép tính, mũi tên' if ud.category(c) in ('Sc', 'Sm', 'So') or c in '#%°' else 'Dấu câu'
ten = ['Chữ hoa', 'Chữ thường', 'Số', 'Tiếng Việt, chữ thường', 'Tiếng Việt, chữ hoa', 'Dấu câu', 'Tiền tệ, phép tính, mũi tên', 'Latin khác']; g = {t: [] for t in ten}
al = 'aăâeêioôơuưyđ'; key = lambda n: (lambda c: (next((i for i, b in enumerate(al) if ud.normalize('NFD', c.lower()).startswith(ud.normalize('NFD', b)) and set(ud.normalize('NFD', b)[1:]) == {m for m in ud.normalize('NFD', c.lower())[1:] if m in '\u0302\u0306\u031b'}), 99) if c in VN else 0, ord(c)))(GL[n][0])
for n in GL: g[nhom(GL[n][0])].append(n)
ban = '%.3f · %s' % (f['head'].fontRevision, hashlib.sha1(open(F + '.woff2', 'rb').read()).hexdigest()[:4])
out = open(os.path.join(H, 'trang.html'), encoding='utf8').read().replace('%%BAN%%', ban).replace('%%SO%%', str(len(f.getGlyphOrder()))).replace('%%FONT%%', base64.b64encode(open(F + '.woff2', 'rb').read()).decode()).replace('%%GLYPHS%%', json.dumps(GL, ensure_ascii=False, separators=(',', ':')).replace('],"', '],\n"')).replace('%%GROUPS%%', json.dumps([[t, sorted(g[t], key=key)] for t in ten], ensure_ascii=False))
os.makedirs(os.path.join(H, '..', 'preview'), exist_ok=True); open(os.path.join(H, '..', 'preview', 'index.html'), 'w', encoding='utf8').write(out); print(ban, len(out) // 1024, 'KB', {t: len(v) for t, v in g.items()})
