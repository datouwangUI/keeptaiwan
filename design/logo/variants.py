# 第二輪：從開源字型出發的五個版本
import outline as O
EXT = {'下': ('top', 80, 80), '台': ('bottom', 70, 70), '留': ('bottom', 60, 0)}
VARIANTS = [
 ('1', '粗墨細縫', 'fonts/NotoSansTC.ttf', dict(squash=0.72, bold=44, counter='slit', slit=22, glyph_bold={'灣': 14}, island={'灣': 220}),
  '思源黑體最粗的字重，高度壓到 72%，再把筆畫整體加粗。「田」「白」「口」這類方框填滿，只留一道細縫。參考青山祭海報。'),
 ('2', '粗墨圓點', 'fonts/NotoSansTC.ttf', dict(squash=0.72, bold=44, counter='mix', slit=22, dot=40, glyph_bold={'灣': 14}, island={'灣': 220}),
  '同樣的粗墨，比較方的方框改成填滿後挖一個大圓點，扁長的方框留細縫。參考「春節六件事」和「電氣盒裝」。'),
 ('3', '粗墨圓點＋拉長', 'fonts/NotoSansTC.ttf', dict(squash=0.70, bold=44, counter='mix', slit=22, dot=40, track=90, extend=EXT, glyph_bold={'灣': 14}, island={'灣': 220}),
  '版本 2 再壓扁一點，加上拉長的橫畫：「下」的頂、「台」「留」的底往外延伸。'),
 ('4', '圓體粗墨圓點', 'fonts/ChironGoRoundTC.ttf', dict(squash=0.72, bold=36, counter='mix', slit=22, dot=40, glyph_bold={'灣': 10}, island={'灣': 220}),
  '昭源圓體最粗的字重，筆畫圓頭，方框挖圓點，最親切。'),
 ('5', '明體細縫＋拉長', 'fonts/NotoSerifTC.ttf', dict(squash=0.72, bold=22, counter='slit', slit=18, track=90, extend={'下': ('top', 80, 80)}, glyph_bold={'灣': 8}, island={'灣': 220}),
  '思源宋體最粗的字重，橫細直粗，方框留細縫，加上拉長的橫畫，有老招牌和印刷品的味道。'),
]
def svg(v, label=False):
    for vid, name, font, kw, _ in VARIANTS:
        if vid == v:
            return O.build(font, label=label, uid=f'v{vid}', **kw)
if __name__ == '__main__':
    import sys
    for vid, *_ in VARIANTS:
        open(f'{sys.argv[1]}/v{vid}.svg', 'w').write(svg(vid, True))
