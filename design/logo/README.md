# 標準字「想留下的台灣」

網站標題、印章、分頁小圖示、分享預覽圖的原始檔。

## 正式使用中的檔案

| 檔案 | 用在哪裡 |
|---|---|
| `logo.svg` | 網站標題（已內嵌在 `index.html` 的 `h1`） |
| `seal-liu.svg` | 標題旁紅色印章裡的「留」（已內嵌在 `index.html`） |
| `brand/f1.svg`、`f1-32.png`、`f1-180.png` | 分頁小圖示，複製到 `img/brand/` |
| `brand/o1.svg`、`o1.png` | 分享預覽圖，複製到 `img/brand/og.png` |

SVG 用 `currentColor` 上色，換色改外層的 `color` 即可。

## 標準字的做法（第二輪「版本 2 粗墨圓點」）

- 字型：思源黑體（Noto Sans TC）最粗字重。
- 高度壓到 72%，筆畫再整體加粗。
- 字裡的方框填滿：扁長的留一道細縫，比較方的挖一個圓點。
- 「灣」的「言」裡挖出台灣島形狀（`island.py`），大小 220。

參數在 `variants.py` 的 `VARIANTS`，產生程式在 `outline.py`。

## 重新產生

需要 Python 套件 `fonttools`、`pillow`，以及 `rsvg-convert`（Homebrew 的 librsvg）。

```sh
python variants.py <輸出資料夾>   # 產生第二輪五個版本 v1–v5.svg；正式版 logo.svg 是 v2
python brand.py brand             # 產生 brand/ 的小圖示與分享預覽圖候選
python preview.py                 # 產生比較頁 preview.html
```

## 其他檔案

- `logo-A.svg`～`logo-G.svg`、`make.py`：第一輪用座標畫的版本（未採用）。
- `wan.py`：「灣」的方塊處理（未採用）。

## 字型授權

`fonts/` 裡的字型都是 SIL Open Font License 1.1，授權全文與版權聲明見 `fonts/OFL.txt`。
