# 產生標準字比較頁 preview.html
import make as M
import variants as V
import outline as O
import wan as W
bg = {'1': [('#f7d817', '#1c1412'), ('#1f4266', '#f5f1e8')], '2': [('#e8562a', '#1c1412'), ('#f3efe6', '#1c1412')],
      '3': [('#f7d817', '#e8562a'), ('#1c1412', '#f3efe6')], '4': [('#1f4266', '#f5f1e8'), ('#ffffff', '#bc3a26')],
      '5': [('#ebe9e4', '#1e1a19'), ('#bc3a26', '#f5f1e8')]}
bands = ''
# 「灣」的三種處理，套在版本 2 上比較
WAN = [('3', '上一輪的 3', '高度 140，當作對照。', dict(island={'灣': 140})),
       ('4', '再大一級', '高度 180，大約是「言」的一半高。', dict(island={'灣': 180})),
       ('5', '大', '高度 220，島幾乎佔滿「言」的位置。', dict(island={'灣': 220})),
       ('6', '最大', '高度 260，島從「言」的頂端一路延伸到「弓」的上緣。', dict(island={'灣': 260}))]
wan_html = ''
for k, name, d, kw in WAN:
    svg = O.build('fonts/NotoSansTC.ttf', label=False, uid='wan' + k, squash=0.72, bold=44, counter='mix', slit=22, dot=40, glyph_bold={'灣': 28}, **kw)
    vb = svg.split('viewBox="')[1].split('"')[0].split()
    close = svg.replace(f'viewBox="{" ".join(vb)}"', f'viewBox="{float(vb[0]) + float(vb[2]) * 0.62:.0f} {vb[1]} {float(vb[2]) * 0.38:.0f} {vb[3]}"', 1).replace(f'id="cut-wan{k}"', f'id="cut-wan{k}c"').replace(f'url(#cut-wan{k})', f'url(#cut-wan{k}c)')
    wan_html += (f'<div class="wan"><h3>{k}・{name}</h3><p>{d}</p><div class="hero">{svg}</div>'
                 f'<div class="pair"><div class="hero close">{close}</div><div class="small"><div style="width:220px">{svg}</div><span>220 像素寬</span></div></div></div>')
wan_sec = f'<section id="wan"><h2>「灣」裡的台灣島：四種大小</h2><p>「灣」維持原字，「言」的位置改成一塊實心墨，裡面挖出台灣島。島的四周先鋪一圈實心墨，周圍筆畫的空隙才不會跟島連在一起，島的輪廓才看得清楚。四種大小都套在版本 2 上，下面附放大的「台灣」和手機大小。下方五個版本先用「大」。</p>{wan_html}</section>'
for v, name, font, kw, d in V.VARIANTS:
    svg = V.svg(v)
    tiles = ''.join(f'<div class="tile" style="background:{b};color:{c}">{svg}</div>'
                    for b, c in bg[v])
    bands += (f'<section id="v{v}"><h2>{v}・{name}</h2><p>{d}</p><div class="hero">{svg}</div>'
              f'<div class="tiles">{tiles}</div><div class="small"><div style="width:220px">{svg}</div>'
              f'<span>220 像素寬，接近手機上的大小</span></div></section>')
nav = '<a href="#wan">「灣」的台灣島</a>' + ''.join(f'<a href="#v{v}">{v} {name}</a>' for v, name, *_ in V.VARIANTS)
html = f'''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>標準字初稿</title>
<meta name="claude:search" content="「想留下的台灣」標準字第二輪：以開源字型思源黑體、昭源圓體、思源宋體最粗字重為骨架，壓扁、加粗，方框改成細縫或圓點，部分版本拉長橫畫。五個版本都是 SVG，可以開關印刷質感，展示在不同底色與手機尺寸上。">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#1a1a19);--ink:light-dark(#111,#eee);--mute:light-dark(#666,#aaa);--line:light-dark(#d8d8d4,#3a3a38)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,"Noto Sans TC",sans-serif}}
main{{max-width:1240px;margin:0 auto;padding:36px 20px 80px}}
h1{{font-size:clamp(28px,4vw,44px);line-height:1.1;margin:0 0 10px}}
h2{{font-size:26px;margin:0 0 6px}}
p{{max-width:68ch;color:var(--mute);margin:0 0 16px}}
.bar{{position:sticky;top:0;z-index:2;background:var(--bg);display:flex;gap:10px;flex-wrap:wrap;align-items:center;padding:12px 0;border-bottom:1px solid var(--line);margin:0 0 8px}}
.bar a{{padding:8px 14px;border:1px solid var(--line);border-radius:6px;color:var(--ink);text-decoration:none;min-height:44px;display:inline-flex;align-items:center}}
.bar label{{display:inline-flex;gap:8px;align-items:center;min-height:44px;margin-left:auto;font-weight:600;cursor:pointer}}
.bar input{{width:20px;height:20px}}
section{{padding:32px 0;border-top:2px solid var(--ink)}}
.hero{{padding:clamp(20px,5vw,56px) clamp(12px,3vw,36px);background:#e9e9e7;color:#151515;margin:0 0 14px}}
svg{{width:100%;height:auto;display:block}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:14px}}
.tile{{padding:24px 20px}}
.small{{display:flex;align-items:center;gap:16px;flex-wrap:wrap;padding-top:18px;color:var(--mute);font-size:13px}}
.tex .ink{{filter:url(#ink)}}
.wan{{padding:12px 0 24px}}.wan h3{{font-size:20px;margin:0 0 4px}}.pair{{display:flex;gap:16px;align-items:center;flex-wrap:wrap}}.pair .close{{width:min(100%,420px);margin:0}}
@media(max-width:700px){{.bar{{position:static}}.bar label{{margin-left:0}}}}
:focus-visible{{outline:3px solid #ffb800;outline-offset:2px}}
</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{M.INK_FILTER}</defs></svg>
<main>
<h1>「想留下的台灣」標準字：第二輪五個版本</h1>
<p>這一輪改從開源字型出發：思源黑體、昭源圓體、思源宋體，都用最粗的字重，授權允許修改。我把字壓扁、整體加粗，「田」「白」「口」這類方框填滿後只留細縫或圓點，版本 3 和 5 另外拉長了幾道橫畫。筆畫最密的「灣」加粗得比較少，不然會糊成一團。每個版本都是 SVG，換顏色只要改一個值。「印刷質感」開關會加上油墨不均的顆粒，可以單獨決定要不要。</p>
<div class="bar">{nav}<label><input type="checkbox" id="tex">印刷質感</label></div>
{wan_sec}{bands}
</main>
<script>{{const t=document.getElementById('tex');t.addEventListener('change',()=>document.body.classList.toggle('tex',t.checked));}}</script>
</body></html>'''
open('preview.html', 'w').write(html)
