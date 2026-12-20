# 「想留下的台灣」標準字產生器（四個版本）
# 每個字畫在 100×80 的格子裡（扁）。筆畫是線條，顏色用 currentColor，換色只要改文字顏色。
# 改字形：改 glyphs() 裡的座標。改粗細：改 STYLES 裡的 W、HK（橫畫倍數）、VK（直畫倍數）。
import sys

CELL_W, CELL_H, GAP, PAD = 100, 80, 14, 16

STYLES = {
    'A': dict(name='方正粗黑', W=13, HK=1.0, VK=1.0, cap='square', join='miter', dotcap='round'),
    'B': dict(name='圓潤厚實', W=15, HK=1.0, VK=1.0, cap='round', join='round', dotcap='round'),
    'C': dict(name='橫粗豎細', W=11, HK=1.3, VK=0.65, cap='square', join='miter', dotcap='square'),
    'D': dict(name='延伸筆畫', W=13, HK=1.0, VK=1.0, cap='square', join='miter', dotcap='round'),
    'E': dict(name='極粗墨塊', W=21, HK=1.0, VK=1.0, cap='butt', join='round', dotcap='round'),
    'F': dict(name='墨塊圓點', W=21, HK=1.0, VK=1.0, cap='butt', join='round', dotcap='round'),
    'G': dict(name='刀刻斜角', W=21, HK=1.0, VK=1.0, cap='butt', join='miter', dotcap='butt', chamfer=7),
}

def H(y, x1, x2, w=1.0): return ('H', f'M{x1} {y} H{x2}', w)
def V(x, y1, y2, w=1.0): return ('V', f'M{x} {y1} V{y2}', w)
def L(x1, y1, x2, y2, w=1.0): return ('L', f'M{x1} {y1} L{x2} {y2}', w)
def P(d, w=1.0): return ('P', d, w)
def DOT(x1, y1, x2, y2, w=0.85): return ('DOT', f'M{x1} {y1} L{x2} {y2}', w)
def SLIT(d, w=4.5): return ('SLIT', d, w)        # E 版用：在墨塊上切出細縫（實際寬度，不乘粗細）
def HOLE(cx, cy, r): return ('HOLE', (cx, cy, r), 0)     # 在墨塊上挖圓點
def BLOCK(x1, y1, x2, y2): return ('BLOCK', f'M{x1} {(y1 + y2) / 2} H{x2}', (y2 - y1))   # 實心方塊（實際高度）

def heavy(dots=False):
    g = {}
    g['想'] = [
        H(10, 0, 40), V(20, 0, 46), L(17, 24, 3, 42, .8), DOT(27, 28, 37, 38, .7),
        BLOCK(48, 0, 98, 50), *( [HOLE(73, 15, 6), HOLE(73, 35, 6)] if dots else [SLIT('M57 17 H89'), SLIT('M57 33 H89')] ),
        DOT(4, 62, 8, 73, .65), P('M24 60 V69 Q24 79 35 79 H80 Q94 79 98 63', .8),
        DOT(52, 57, 58, 66, .7),
    ]
    g['留'] = [
        P('M18 2 L9 24 H42', .75), DOT(27, 11, 34, 15, .4),
        P('M54 7 H96 V20 Q96 30 86 30', .75), L(78, 9, 62, 30, .65),
        BLOCK(8, 40, 92, 82), *( [HOLE(30, 52, 5.5), HOLE(70, 52, 5.5), HOLE(30, 70, 5.5), HOLE(70, 70, 5.5)] if dots else [SLIT('M50 46 V76'), SLIT('M15 61 H85')] ),
    ]
    g['下'] = [
        H(10, -12, 112), V(46, 10, 82, 1.15), DOT(62, 34, 78, 50, 1.0),
    ]
    g['的'] = [
        DOT(26, 0, 20, 10, .8), BLOCK(2, 16, 42, 82), *( [HOLE(22, 37, 6), HOLE(22, 61, 6)] if dots else [SLIT('M10 39 H34'), SLIT('M10 59 H34')] ),
        L(66, 2, 54, 24, .85), P('M58 15 H96 V64 Q96 82 78 82 H64', .95), DOT(66, 38, 76, 54, .85),
    ]
    g['台'] = [
        P('M52 0 L26 32 H78', .95), DOT(66, 14, 82, 30, .9),
        BLOCK(12, 42, 88, 82), *( [HOLE(50, 62, 8)] if dots else [SLIT('M22 62 H78', 5)] ),
        H(80, -4, 104, .3),
    ]
    g['灣'] = [
        DOT(6, 2, 14, 10, .75), DOT(2, 24, 10, 32, .75), L(3, 78, 14, 52, .75),
        BLOCK(26, 0, 48, 38), SLIT('M37 5 L31 13 H43 L33 22'), SLIT('M37 22 V38'),
        BLOCK(52, 0, 76, 38), SLIT('M57 13 H71'), SLIT('M57 26 H71'),
        BLOCK(80, 0, 102, 38), SLIT('M91 5 L85 13 H97 L87 22'), SLIT('M91 22 V38'),
        BLOCK(28, 44, 96, 82), SLIT('M28 56 H86'), SLIT('M38 70 H96'),
        H(80, 96, 110, .4),
    ]
    return g

def glyphs(v):
    ext = v == 'D'   # D：刻意拉長幾筆、尾巴往外甩
    g = {}
    g['想'] = [
        H(12, 4, 36), V(20, 4, 46), L(18, 22, 6, 40, .9), DOT(25, 24, 34, 33),
        V(52, 6, 44), V(92, 6, 44), H(6, 52, 92), H(25, 52, 92, .8), H(44, 52, 92),
        DOT(5, 60, 9, 70),
        P('M24 58 V68 Q24 75 31 75 H90 Q102 75 106 60' if ext else 'M24 58 V68 Q24 75 31 75 H74 Q82 75 84 67'),
        DOT(48, 58, 54, 65), DOT(70, 58, 76, 66) if ext else DOT(91, 59, 96, 69),
    ]
    g['留'] = [
        P('M16 6 L8 24 H38'), DOT(24, 13, 33, 18, .7),
        P('M58 6 H92 V20 Q92 27 85 27'), L(76, 10, 62, 27, .85),
        V(18, 42, 74), V(82, 42, 74), V(50, 42, 74, .85),
        H(42, 18, 82), H(58, 18, 82, .8), H(74, 10 if ext else 18, 90 if ext else 82),
    ]
    g['下'] = [
        H(8, -2 if ext else 6, 102 if ext else 94), V(44, 8, 74), DOT(56, 30, 72, 46, 1.0),
    ]
    g['的'] = [
        DOT(25, 2, 19, 11), V(8, 19, 74), V(36, 19, 74), H(19, 8, 36), H(46, 8, 36, .8), H(74, 8, 36),
        L(64, 4, 55, 22, .9),
        P('M62 16 H92 V66 Q92 78 78 78 H58' if ext else 'M62 16 H92 V66 Q92 75 83 75 H76'),
        DOT(65, 38, 75, 52, .95),
    ]
    g['台'] = [
        P('M48 6 L30 28 H70'), DOT(64, 16, 78, 30, .95),
        V(24, 44, 74), V(76, 44, 74), H(44, 24, 76), H(74, 12 if ext else 24, 88 if ext else 76),
    ]
    g['灣'] = [
        DOT(5, 4, 13, 11), DOT(2, 26, 10, 33), L(4, 74, 13, 52, .85),
        P('M38 3 L32 12 H43 L34 21 H44', .62), V(39, 21, 36, .62),
        H(4, 55, 73, .62), H(15, 57, 71, .55), H(26, 57, 71, .55), H(36, 57, 71, .62),
        P('M89 3 L83 12 H94 L85 21 H95', .62), V(90, 21, 36, .62),
        P('M32 46 H90 V56 H37 V65 H92 V69 Q92 80 104 80 H112' if ext else 'M32 46 H90 V56 H37 V65 H92 V69 Q92 76 84 76 H79', .78),
    ]
    return g

def build(v, text='想留下的台灣', title=True):
    s = STYLES[v]
    G = heavy(dots=(v == 'F')) if v in 'EFG' else glyphs(v)
    n = len(text)
    vw = n * CELL_W + (n - 1) * GAP + PAD * 2
    vh = CELL_H + PAD * 2
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" '
    head += 'role="img" aria-label="想留下的台灣">' if title else 'aria-hidden="true">'
    out = [head, f'<g class="ink" fill="none" stroke="currentColor" stroke-linecap="{s["cap"]}" stroke-linejoin="{s["join"]}">']
    for i, ch in enumerate(text):
        slits = [e for e in G[ch] if e[0] in ('SLIT', 'HOLE')]
        mid = f'm{v}{i}'
        if slits:
            out.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-30" y="-20" width="170" height="120">'
                       f'<rect x="-30" y="-20" width="170" height="120" fill="#fff"/>'
                       + ''.join(f'<circle cx="{d[0]}" cy="{d[1]}" r="{d[2]}" fill="#000"/>' if k == 'HOLE' else
                                 f'<path d="{d}" stroke="#000" stroke-width="{w + (1 if s.get("chamfer") else 0)}" stroke-linecap="butt" stroke-linejoin="miter" fill="none"/>' for k, d, w in slits)
                       + '</mask>')
        out.append(f'<g id="{v}-{ch}" transform="translate({PAD + i * (CELL_W + GAP)} {PAD})"' + (f' mask="url(#{mid})"' if slits else '') + '>')
        for kind, d, k in G[ch]:
            if kind in ('SLIT', 'HOLE'): continue
            if kind == 'BLOCK':
                c = s.get('chamfer')
                if c:   # 左上、右下切斜角，像刀刻
                    x1, y = map(float, d[1:].split(' H')[0].split()); x2 = float(d.split(' H')[1]); h = k / 2
                    out.append(f'<path d="M{x1 + c} {y - h} H{x2} V{y + h - c} L{x2 - c} {y + h} H{x1} V{y - h + c} Z" fill="currentColor" stroke="none"/>')
                else:
                    out.append(f'<path d="{d}" stroke-width="{k}" stroke-linecap="butt"/>')
                continue
            w = s['W'] * k * (s['HK'] if kind == 'H' else s['VK'] if kind == 'V' else 1)
            cap = f' stroke-linecap="{s["dotcap"]}"' if kind == 'DOT' else ''
            out.append(f'<path d="{d}" stroke-width="{w:.1f}"{cap}/>')
        out.append('</g>')
    out.append('</g></svg>')
    return '\n'.join(out)

INK_FILTER = '''<filter id="ink" x="-3%" y="-10%" width="106%" height="120%">
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="2.2" xChannelSelector="R" yChannelSelector="G" result="r"/>
<feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="3" seed="9" result="s"/>
<feColorMatrix in="s" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  24 0 0 0 -18.2" result="h"/>
<feComposite in="r" in2="h" operator="out"/>
</filter>'''

if __name__ == '__main__':
    for v in STYLES:
        open(f'{sys.argv[1]}/logo-{v}.svg', 'w').write(build(v))
