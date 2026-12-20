# 產生分頁小圖示（favicon）和分享預覽圖（og:image）的候選版本
import re, subprocess
LOGO = open('logo.svg').read()
LIU = open('seal-liu.svg').read()
WAN = open('icon-wan.svg').read()
from island import outline as island_outline

def nest(svg, x, y, w=None, h=None, color='#000', extra=''):
    """把一個 SVG 放進另一個 SVG 的指定位置；只給寬或高，另一邊照比例。"""
    vb = [float(v) for v in svg.split('viewBox="')[1].split('"')[0].split()]
    if w is None: w = h * vb[2] / vb[3]
    if h is None: h = w * vb[3] / vb[2]
    inner = svg.split('>', 1)[1].rsplit('</svg>', 1)[0]
    return (f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{" ".join(map(str, vb))}" '
            f'style="color:{color}" {extra}>{inner}</svg>'), w, h

def seal(cx, cy, size, bg, fg, rot=-3, rx=None):
    rx = size * 0.08 if rx is None else rx
    g, w, h = nest(LIU, 0, 0, w=size * 0.66, color=fg)
    g = g.replace(f'x="0.0" y="0.0"', f'x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}"', 1)
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx - size / 2}" y="{cy - size / 2}" width="{size}" height="{size}" '
            f'rx="{rx:.1f}" fill="{bg}"/>{g}</g>')

FAV = {
 'f1': ('紅印章「留」', lambda: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{seal(32, 32, 60, "#bc3a26", "#f7f2e7", rot=0, rx=8)}</svg>'),
 'f2': ('紅印章台灣島', lambda: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="8" fill="#bc3a26"/>'
        + '<polygon fill="#f7f2e7" points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in island_outline(32, 32, 50)) + '"/></svg>'),
 'f3': ('標準字「灣」', lambda: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="8" fill="#20241f"/>'
        + nest(WAN, 7, 0, w=50, color='#f5f1e8')[0].replace('y="0.0"', f'y="{32 - 50 * 689 / 968 / 2:.1f}"', 1) + '</svg>'),
}

def og(bg, ink, muted, seal_bg, seal_fg, line):
    W, H = 1200, 630
    logo, lw, lh = nest(LOGO, 90, 0, w=870, color=ink)
    y = 245
    logo = logo.replace('y="0.0"', f'y="{y:.1f}"', 1)
    s = seal(90 + 870 + 30 + 52, y + lh / 2, 104, seal_bg, seal_fg)
    font = 'font-family="Noto Sans CJK TC, Noto Sans TC, PingFang TC, sans-serif"'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="{bg}"/>
<rect x="90" y="96" width="14" height="14" rx="7" fill="{seal_bg}"/>
<text x="120" y="110" {font} font-size="26" font-weight="500" letter-spacing="6" fill="{muted}">友善清單 — 台灣</text>
<line x1="90" y1="140" x2="{W - 90}" y2="140" stroke="{line}" stroke-width="2"/>
{logo}{s}
<text x="90" y="{y + lh + 92:.0f}" {font} font-size="40" font-weight="500" letter-spacing="4" fill="{ink}">買在地、挺友善，台灣的好店我們自己顧</text>
<text x="90" y="{H - 70}" {font} font-size="26" font-weight="400" letter-spacing="2" fill="{muted}">收錄 7,000+ 家台灣好店・datouwangui.github.io/keeptaiwan</text>
</svg>'''

OG = {
 'o1': ('米白紙色', dict(bg='#f5f1e8', ink='#20241f', muted='#555950', seal_bg='#bc3a26', seal_fg='#f7f2e7', line='#20241f')),
 'o2': ('深色', dict(bg='#12161d', ink='#eae4d6', muted='#a3a8ad', seal_bg='#d96a4e', seal_fg='#12161d', line='#2e3745')),
 'o3': ('印章紅', dict(bg='#bc3a26', ink='#f7f2e7', muted='#f2d6c9', seal_bg='#20241f', seal_fg='#f7f2e7', line='#f2d6c9')),
}

if __name__ == '__main__':
    import sys
    out = sys.argv[1]
    for k, (name, f) in FAV.items():
        open(f'{out}/{k}.svg', 'w').write(f())
        for px in (16, 32, 180):
            subprocess.run(['rsvg-convert', '-w', str(px), f'{out}/{k}.svg', '-o', f'{out}/{k}-{px}.png'], check=True)
    for k, (name, kw) in OG.items():
        open(f'{out}/{k}.svg', 'w').write(og(**kw))
        subprocess.run(['rsvg-convert', f'{out}/{k}.svg', '-o', f'{out}/{k}.png'], check=True)
