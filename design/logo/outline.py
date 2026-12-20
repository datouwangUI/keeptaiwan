# 「想留下的台灣」標準字：從開源粗體字型取外框，再改造成有個性的標準字。
# 可調的地方（都在 STYLES）：
#   squash  壓扁：高度乘上這個比例（0.78 = 高度剩 78%）
#   bold    加粗：外框再描一圈的粗細（字型單位，1000 = 一個字高）
#   counter 方框處理：'keep' 保留原樣、'slit' 填滿後切一道細縫、'dot' 填滿後挖一個圓點
# 字型授權：Noto Sans TC、Noto Serif TC、Chiron GoRound TC 都是 SIL Open Font License，可修改。
import island as IS
import sys, subprocess, tempfile, os
from collections import deque
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen

TEXT = '想留下的台灣'

def contours(rec):
    """把一個字的筆畫拆成一個一個封閉外框。"""
    out, cur = [], []
    for op, args in rec.value:
        cur.append((op, args))
        if op in ('closePath', 'endPath'):
            out.append(cur); cur = []
    return out

def replay(ops, pen):
    for op, args in ops:
        getattr(pen, op)(*args)

def info(ops):
    a, b = AreaPen(), BoundsPen(None)
    replay(ops, a); replay(ops, b)
    return a.value, b.bounds

def render(svg, vb):
    """把 SVG 畫成黑白圖片，回傳像素和比例尺。"""
    from PIL import Image
    vx, vy, vw, vh = vb
    with tempfile.TemporaryDirectory() as d:
        open(f'{d}/a.svg', 'w').write(svg)
        subprocess.run(['rsvg-convert', '-w', str(int(vw)), '-b', 'white', f'{d}/a.svg', '-o', f'{d}/a.png'], check=True)
        im = Image.open(f'{d}/a.png').convert('L')
    return im.load(), im.size, im.size[0] / vw

def find_counters(px, size, k, vb):
    """找出被筆畫完全包住的空白區域（方框）。回傳 SVG 座標的 (x0, y0, x1, y1, 方正程度)。"""
    vx, vy = vb[0], vb[1]
    w, h = size
    seen = bytearray(w * h)
    def flood(sx, sy):
        q, n, x0, y0, x1, y1 = deque([(sx, sy)]), 0, sx, sy, sx, sy
        seen[sy * w + sx] = 1
        while q:
            x, y = q.popleft(); n += 1
            x0, x1, y0, y1 = min(x0, x), max(x1, x), min(y0, y), max(y1, y)
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx] and px[nx, ny] > 128:
                    seen[ny * w + nx] = 1; q.append((nx, ny))
        return n, x0, y0, x1 + 1, y1 + 1
    flood(0, 0)   # 字外面的空白
    out = []
    for y in range(h):
        for x in range(w):
            if not seen[y * w + x] and px[x, y] > 128:
                n, x0, y0, x1, y1 = flood(x, y)
                out.append((x0 / k + vx, y0 / k + vy, x1 / k + vx, y1 / k + vy, n / ((x1 - x0) * (y1 - y0))))
    return out

def find_bar(px, size, k, vb, gx0, gx1, which):
    """找出一個字裡最長的橫畫（最上面或最下面那一條）。回傳 SVG 座標的 (x0, y0, x1, y1)。"""
    vx, vy = vb[0], vb[1]
    w, h = size
    c0, c1 = int((gx0 - vx) * k), int((gx1 - vx) * k)
    rows = []
    for y in range(h):
        best = run = 0; bx = sx = 0
        for x in range(c0, min(c1, w)):
            if px[x, y] < 128:
                if run == 0: sx = x
                run += 1
                if run > best: best, bx = run, sx
            else:
                run = 0
        if best >= 0.6 * (c1 - c0):
            rows.append((y, bx, bx + best))
    if not rows:
        return None
    groups, cur = [], [rows[0]]
    for r in rows[1:]:
        if r[0] == cur[-1][0] + 1: cur.append(r)
        else: groups.append(cur); cur = [r]
    groups.append(cur)
    g = groups[0] if which == 'top' else groups[-1]
    x0 = max(r[1] for r in g); x1 = min(r[2] for r in g)
    return (x0 / k + vx, g[0][0] / k + vy, x1 / k + vx, (g[-1][0] + 1) / k + vy)

def shape(kind, v, dx):
    """自己畫的墨塊或切口：rect (x0, y0, x1, y1)、circle (cx, cy, r)、poly (x, y, x, y, ...)。"""
    if kind == 'rect':
        x0, y0, x1, y1 = v
        return f'<rect x="{x0 + dx:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}"/>'
    if kind == 'circle':
        return f'<circle cx="{v[0] + dx:.0f}" cy="{v[1]:.0f}" r="{v[2]:.0f}"/>'
    pts = ' '.join(f'{v[i] + dx:.0f},{v[i + 1]:.0f}' for i in range(0, len(v), 2))
    return f'<polygon points="{pts}"/>'

def build(font_path, squash=0.78, bold=14, counter='keep', extend=None, track=40, pad=80, label=True,
          min_side=20, slit=20, dot=30, uid='a', glyph_bold=None, replace=None, island=None, island_halo=34):
    """island：把某個字裡的圓點換成台灣島的形狀，例如 {'灣': 110} = 「灣」裡的方框挖一個 110 高的台灣。
    replace：把某個字的一部分換成自己畫的墨塊，例如 {'灣': spec}，spec 見 variants.py 的 wan()。
    extend：要拉長的橫畫，例如 {'下': ('top', 90, 90)} = 「下」最上面的橫畫左右各拉長 90。"""
    f = TTFont(font_path)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    asc, desc = f['hhea'].ascent, f['hhea'].descent
    paths, spans, x = [], {}, 0
    ink_extra, cut_extra = [], []
    for ch in TEXT:
        g = gs[cmap[ord(ch)]]
        pen = SVGPathPen(None)
        if replace and ch in replace:
            sp = replace[ch]
            rec = RecordingPen()
            g.draw(TransformPen(rec, (1, 0, 0, -squash, 0, asc * squash)))
            rx0, ry0, rx1, ry1 = sp['drop']
            for c in contours(rec):   # 拿掉落在 drop 範圍裡的筆畫
                _, (a0, b0, a1, b1) = info(c)
                if not (rx0 <= (a0 + a1) / 2 <= rx1 and ry0 <= (b0 + b1) / 2 <= ry1):
                    replay(c, TransformPen(pen, (1, 0, 0, 1, x, 0)))
            for kind, *v in sp['ink']:
                ink_extra.append(shape(kind, v, x))
            for kind, *v in sp['cut']:
                cut_extra.append(shape(kind, v, x))
        else:
            g.draw(TransformPen(pen, (1, 0, 0, -squash, x, asc * squash)))
        paths.append((ch, pen.getCommands()))
        spans[ch] = (x, x + g.width)
        x += g.width + track
    w, h = x - track, (asc - desc) * squash
    vbt = (-pad, -pad, w + pad * 2, h + pad * 2)
    vb = ' '.join(f'{v:.0f}' for v in vbt)
    fills, cuts = list(ink_extra), list(cut_extra)
    if counter != 'keep' or extend:
        plain = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><g fill="#000" stroke="#000" stroke-width="0" '
                 f'stroke-linejoin="round">' + ''.join(f'<path d="{d}"/>' for _, d in paths) + '</g></svg>')
        px, size, k = render(plain, vbt)
        inset = bold / 2   # 細縫兩端縮進，加粗之後縫不會切穿外框
        if counter != 'keep':
            found = [c for c in find_counters(px, size, k, vbt) if c[4] >= 0.8 and min(c[2] - c[0], c[3] - c[1]) >= min_side]
            isl = {}
            for ch, hgt in (island or {}).items():   # 每個指定的字，取裡面最大的方框放台灣
                inside = [c for c in found if spans[ch][0] <= (c[0] + c[2]) / 2 <= spans[ch][1]]
                if inside:
                    # 選最靠近「言」的口的那個方框（字寬 60%、高度約 500 的位置）
                    tx, ty = spans[ch][0] + 0.6 * (spans[ch][1] - spans[ch][0]), 500 * squash / 0.72
                    isl[min(inside, key=lambda c: abs((c[0] + c[2]) / 2 - tx) + abs((c[1] + c[3]) / 2 - ty))] = hgt
            for x0, y0, x1, y1, fr in found:
                cw, chh = x1 - x0, y1 - y0
                if (x0, y0, x1, y1, fr) in isl:
                    fills.append(f'<rect x="{x0 - 4:.0f}" y="{y0 - 4:.0f}" width="{cw + 8:.0f}" height="{chh + 8:.0f}"/>')
                    pts = ' '.join(f'{a:.1f},{b:.1f}' for a, b in IS.outline((x0 + x1) / 2, (y0 + y1) / 2, isl[(x0, y0, x1, y1, fr)]))
                    cuts.append(f'<polygon points="{pts}" stroke="#000" stroke-width="3" stroke-linejoin="round"/>')
                    # 島的四周先鋪一圈實心墨，周圍的筆畫空隙才不會跟島連在一起，島的輪廓才看得清楚
                    fills.append(f'<polygon points="{pts}" stroke-width="{island_halo * 2}"/>')
                    continue
                fills.append(f'<rect x="{x0 - 4:.0f}" y="{y0 - 4:.0f}" width="{cw + 8:.0f}" height="{chh + 8:.0f}"/>')
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                mode = counter if counter != 'mix' else ('slit' if max(cw, chh) > 2.2 * min(cw, chh) else 'dot')
                if mode == 'dot':
                    r = dot
                    cuts.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}"/>')
                else:   # 細縫：沿著方框比較長的方向切一道
                    t = slit
                    if cw >= chh:
                        cuts.append(f'<rect x="{x0 + inset:.0f}" y="{cy - t / 2:.0f}" width="{cw - inset * 2:.0f}" height="{t:.0f}"/>')
                    else:
                        cuts.append(f'<rect x="{cx - t / 2:.0f}" y="{y0 + inset:.0f}" width="{t:.0f}" height="{chh - inset * 2:.0f}"/>')
        for ch, (which, el, er) in (extend or {}).items():
            bar = find_bar(px, size, k, vbt, *spans[ch], which)
            if bar:
                x0, y0, x1, y1 = bar
                fills.append(f'<rect x="{x0 - el:.0f}" y="{y0:.0f}" width="{x1 - x0 + el + er:.0f}" height="{y1 - y0:.0f}"/>')
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" '
            + ('role="img" aria-label="想留下的台灣">' if label else 'aria-hidden="true">'))
    mid = f'cut-{uid}'
    mask = ''
    if cuts:
        mask = (f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="{vbt[0]}" y="{vbt[1]}" width="{vbt[2]:.0f}" height="{vbt[3]:.0f}">'
                f'<rect x="{vbt[0]}" y="{vbt[1]}" width="{vbt[2]:.0f}" height="{vbt[3]:.0f}" fill="#fff"/>'
                f'<g fill="#000">{"".join(cuts)}</g></mask></defs>')
    gb = glyph_bold or {}   # 個別字的加粗，例如筆畫很密的「灣」要少加一點，不然會糊
    body = ''.join(f'<path id="{uid}-{ch}" d="{d}"' + (f' stroke-width="{gb[ch]}"' if ch in gb else '') + '/>'
                   for ch, d in paths) + ''.join(fills)
    m = f' mask="url(#{mid})"' if cuts else ''
    # 填色和描邊都用 currentColor：換色只改文字顏色。stroke-width 就是「加粗」的旋鈕
    return (f'{head}{mask}<g class="ink"{m}><g fill="currentColor" stroke="currentColor" '
            f'stroke-width="{bold}" stroke-linejoin="round">{body}</g></g></svg>')
