---
name: accessibility-check
description: 通用可及性審查知識，涵蓋 WCAG AA 標準、焦點管理、ARIA 標籤規則，以及常見 UI 元件（Toast、Modal、Dialog、Table、Sidebar、Form）的無障礙實作規範。當任務涉及可及性審查、WCAG 合規、鍵盤導航、螢幕閱讀器支援時使用。
---

## 審查範圍

若有指定區塊，只審查該區塊。若無，審查整個 `index.html`（樣式、HTML 與程式產生的卡片都在這個檔案裡）。

本專案的既有做法，審查時對照：

- 顏色變數在 `:root` 與 `:root[data-theme="dark"]`，**淺色與深色都要算對比度**。
- 視覺隱藏用 `.vh`，焦點環寫在 `button:focus-visible, …` 那一條規則，減動感寫在 `@media (prefers-reduced-motion:reduce)`。
- 篩選按鈕用 `aria-pressed`，展開按鈕用 `aria-expanded`，結果數與定位訊息用 `aria-live="polite"`。
- 網站沒有 Modal、Toast、資料表格與側邊導航。第 11 節是日後新增這些元件時用的，現在不必回報缺少。

---

## 審查項目

### 1. 色彩對比度
- 正常文字（< 18px / < 14px bold）：對比比例 ≥ **4.5:1**（WCAG AA）
- 大文字（≥ 18px / ≥ 14px bold）：對比比例 ≥ **3:1**
- 確認使用的 CSS 變數對應的實際色值是否符合標準

### 2. 焦點狀態（Focus States）
- 所有可互動元素（`<button>`、`<a>`、`<input>`）必須有可見焦點環
- 不可使用 `outline: none` 或 `outline: 0` 而不提供替代焦點樣式
- 焦點環建議 2–4px，顏色對比 ≥ 3:1

### 3. Icon 按鈕無障礙標籤
- 所有純圖示按鈕（無文字）必須有 `aria-label`
- 範例：`<button aria-label="關閉"><svg aria-hidden="true">…</svg></button>`

### 4. 動態內容宣告
- Toast / 成功訊息 / 錯誤訊息：需加 `aria-live="polite"`
- 緊急通知（錯誤 modal）：需加 `role="alert"`
- 範例：`<p aria-live="polite">找到 12 家店</p>`

### 5. 色彩非唯一指標
- 不能只靠顏色傳達狀態（如只用紅色表示錯誤）
- 必須同時搭配圖示或文字說明

### 6. 鍵盤導航
- Tab 順序符合視覺閱讀順序
- 模態框開啟時，焦點應移入模態框內（原生 `<dialog>` 的 `showModal()` 會處理；自己做的 overlay 要自行管理焦點）
- 模態框關閉時，焦點應回到觸發元素
- **收合 / 隱藏內容必須移出焦點順序**：僅用 CSS 收合（`height:0` / `overflow:hidden` / `grid-template-rows:0fr`）的區塊，其 focusable 子元素**仍會被 Tab 命中** → 焦點「消失」、使用者困惑。收合容器須設 `inert`（或子元素 `tabindex=-1`）移出 tab 順序＋螢幕閱讀器，同時保留收合動畫（inert 不影響 layout）。
- **非同步載入的 overlay / 選單初始焦點要「focus-when-ready」**：overlay 開啟時內容若仍是 loading skeleton（無 focusable），一次性 `focus()` 會落空且不再重試 → 鍵盤使用者永遠進不去。須在內容出現時才種焦點（`MutationObserver` 觀察容器 / 重試），同步內容則首次即成功。（與 skeleton「Tab 自動跳過」互補：skeleton 期間不接焦點、內容備妥才進）

### 7. 表單可及性
- 每個 `<input>` 需有對應的 `<label>` 或 `aria-label`（不可只用 placeholder 代替）
- 必填欄位需標記（如星號 `*` + `aria-required="true"`）
- 錯誤訊息顯示在欄位下方，並用 `aria-describedby` 關聯

### 8. 標題層級
- 頁面只能有一個 `<h1>`
- 標題層級不跳級（h1 → h2 → h3，不可 h1 → h3）

### 9. 減動感支持
- 有動畫的元件需加入 `prefers-reduced-motion` 媒體查詢：

```css
@media (prefers-reduced-motion: reduce) {
  .animated-element {
    animation: none;
    transition: none;
  }
}
```

### 10. 觸控目標尺寸
- 可點擊元素最小尺寸：**44×44px**
- 相鄰可點擊元素間距至少 **8px**

### 11. 常見元件 ARIA 規範

**資料表格**
- `<table>` 加 `role="grid"` 和 `aria-label`
- `<th>` 加 `scope="col"`，排序欄位加 `aria-sort`
- 核取方塊加 `aria-label="選取項目 [識別名稱]"`
- 操作欄標題加 `<span class="vh">操作</span>`

**側邊導航**
- `<nav>` 加 `aria-label="主導航"`
- 當前頁面的連結加 `aria-current="page"`

**Toast 通知**
- success：`role="status"` + `aria-live="polite"`
- error：`role="alert"` + `aria-live="assertive"`

**Modal / Dialog**
- `<div role="dialog" aria-modal="true" aria-labelledby="[title-id]">`
- 開啟時將焦點鎖在 dialog 內（focus trap）
- 關閉後焦點歸還觸發按鈕
- 慶祝 / 完成 / 進度型 modal（需搶讀、常自動關閉）：`role="alertdialog"` + `aria-live="assertive"`；純進度顯示用 `role="status"` + `aria-live="polite"`

**狀態標籤（Label / Badge）**
- 不能只靠顏色，必須同時有文字
- 加 `role="status"` 或 `aria-label="狀態：[文字]"`

### 12. 視覺隱藏文字

只給螢幕閱讀器的文字用現有的 `.vh` 類別，不要另外新增。

---

## 回報格式

```
♿ 可及性審查報告

【必須修正（WCAG AA 違規）】
- [檔案路徑:行號] 問題描述 → 建議修正方式

【建議改善】
- [檔案路徑:行號] 問題描述 → 建議修正方式

【通過項目】
- ✅ 色彩對比度
- ✅ ...

是否要我直接修正必須修正的項目？
```
