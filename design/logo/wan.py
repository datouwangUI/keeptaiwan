# 「灣」上半部（言＋兩個糸）筆畫太密，加粗後會糊。這裡把它換成自己畫的墨塊。
# 座標是「看得到的範圍」，以字高壓到 72% 時的思源黑體為準；程式會依加粗量往內縮，加粗後剛好長到這個範圍。

def wan(feet='dot', mouth='dot', bold=44, squash=0.72):
    h = bold / 2
    k = squash / 0.72
    ink, cut = [], []
    def R(x0, y0, x1, y1, lst=ink, grow=-h):
        lst.append(('rect', x0 - grow, y0 * k - grow, x1 + grow, y1 * k + grow))
    def C(cx, cy, r, lst=ink, grow=-h):
        lst.append(('circle', cx, cy * k, r + grow))
    # 中間的「言」：一整塊，頂端削成一個小點，兩道橫縫切出橫畫，「口」挖圓點或留縫
    R(490, 228, 710, 555)
    R(470, 210, 562, 282, cut, 0); R(638, 210, 730, 282, cut, 0)
    for y in (330, 392):
        R(470, y, 730, y + 22, cut, 0)
    if mouth == 'dot':
        C(600, 492, 30, cut, 0)
    else:
        R(522, 481, 678, 503, cut, 0)
    # 兩邊的「糸」：上半一塊，用兩道錯開的縫切出 Z 字；下半一根直畫加兩個腳
    for dx in (0, 511):
        R(221 + dx, 228, 470 + dx, 445)
        R(200 + dx, 300, 418 + dx, 322, cut, 0)
        R(273 + dx, 370, 490 + dx, 392, cut, 0)
        R(322 + dx, 430, 388 + dx, 555)
        if feet == 'dot':
            C(254 + dx, 518, 34); C(438 + dx, 518, 34)
        else:
            R(221 + dx, 475, 288 + dx, 555); R(402 + dx, 475, 470 + dx, 555)
    # 下面的「弓」加粗後會糊成一塊，切兩道錯開的縫，把弓的形狀找回來
    R(280, 641, 838, 663, cut, 0)
    R(372, 721, 945, 743, cut, 0)
    return {'drop': (200, 215 * k, 1000, 600 * k), 'ink': ink, 'cut': cut}
