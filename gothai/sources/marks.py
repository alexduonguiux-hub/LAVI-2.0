"""Dấu: nêm có đầu cắt, mảnh ở gốc."""
from parts import *
import lower
M = {'acute': P((-46, 8), (-34, 0), (74, 116), (18, 140))}; M['grave'] = T(M['acute'], -1, 0, 0, 1)
M['circumflex'] = P((-124, 10), (-26, 126), (26, 126), (124, 10), (114, 0), (0, 82), (-114, 0)); M['dot'] = disc(0, 0, 104)
G = {}; L = lower.G; y = X + 62
G['á'] = U(L['a'], mv(M['acute'], 160, y)); G['ó'] = U(L['o'], mv(M['acute'], 190, y)); G['ạ'] = U(L['a'], mv(M['dot'], 150, -120)); G['ế'] = U(L['e'], mv(M['circumflex'], 168, y), mv(M['acute'], 306, y + 84)); G['ồ'] = U(L['o'], mv(M['circumflex'], 181, y), mv(M['grave'], 44, y + 84))
G['à'] = U(L['a'], mv(M['grave'], 142, y))
G['ê'] = U(L['e'], mv(M['circumflex'], 168, y))
