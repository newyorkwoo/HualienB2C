# 🎨 花蓮商家網 - 北歐簡約設計系統

## 設計理念

基於**心理學原理**和**北歐簡約美學**，打造讓用戶樂於使用的視覺體驗。

---

## 🧠 心理學色彩應用

### 主色調：森林綠 (#3a9d6d)
**心理效果：**
- ✅ **平靜與放鬆** - 綠色能降低壓力，促進心理平衡
- ✅ **信任與安全** - 與自然聯繫，建立可靠感
- ✅ **成長與希望** - 象徵新鮮和活力
- ✅ **和諧與平衡** - 不過於刺激，適合長時間使用

**使用場景：**
- 主要按鈕和 CTA
- 導航欄和重要元素
- 成功狀態提示

### 輔助色：大地色 (#b39777)
**心理效果：**
- ✅ **溫暖與舒適** - 營造親切友好的氛圍
- ✅ **穩定與可靠** - 大地色系給人踏實感
- ✅ **自然與有機** - 呼應花蓮的自然環境

**使用場景：**
- 次要按鈕
- 裝飾元素
- 背景變化

### 中性色：柔和灰 (#78756f)
**心理效果：**
- ✅ **專業與現代** - 不過於冷淡的灰色
- ✅ **減少視覺疲勞** - 柔和的對比度
- ✅ **突出重點** - 作為背景不搶主角

**使用場景：**
- 文字內容
- 邊框和分隔線
- 背景色

---

## 🎨 色彩系統

### 主色板

```css
/* 主色：森林綠 */
primary-50:  #f0f9f4  /* 極淺 - 背景 */
primary-100: #dcf2e4  /* 很淺 - hover 背景 */
primary-500: #3a9d6d  /* 標準 - 主要使用 */
primary-600: #2a7f57  /* 深色 - hover 狀態 */
primary-900: #1a4332  /* 極深 - 文字 */

/* 輔助色：大地色 */
secondary-50:  #faf8f5  /* 極淺 */
secondary-500: #b39777  /* 標準 */
secondary-900: #56463a  /* 極深 */

/* 中性色：柔和灰 */
neutral-50:  #fafaf9  /* 極淺背景 */
neutral-100: #f5f5f4  /* 淺背景 */
neutral-300: #d4d2d0  /* 邊框 */
neutral-500: #78756f  /* 次要文字 */
neutral-900: #1c1b18  /* 主要文字 */
```

### 北歐特色色彩

```css
nordic-sage:     #9caf88  /* 鼠尾草綠 - 平靜 */
nordic-clay:     #c9a58c  /* 陶土色 - 溫暖 */
nordic-sand:     #e8dcc4  /* 沙色 - 柔和 */
nordic-stone:    #8b8b7a  /* 石灰色 - 穩重 */
nordic-sky:      #b8c9d9  /* 天空藍 - 清新 */
nordic-mist:     #d4dfe6  /* 霧灰色 - 寧靜 */
nordic-cream:    #f7f3ed  /* 奶油色 - 溫馨 */
nordic-charcoal: #3d3d3d  /* 炭灰色 - 專業 */
```

### 功能色彩

```css
success: #10b981  /* 綠色 - 成功、完成 */
warning: #f59e0b  /* 橙色 - 警告、注意 */
error:   #ef4444  /* 紅色 - 錯誤、危險 */
info:    #3b82f6  /* 藍色 - 信息、提示 */
```

---

## 📝 字體系統

### 字體家族

```css
/* 無襯線字體 - 主要使用 */
font-sans: Inter, Noto Sans TC, system-ui

/* 襯線字體 - 標題裝飾 */
font-serif: Playfair Display, Noto Serif TC, Georgia

/* 等寬字體 - 代碼顯示 */
font-mono: JetBrains Mono, Menlo, Monaco
```

### 字體大小

| 名稱 | 大小 | 行高 | 用途 |
|------|------|------|------|
| xs | 0.75rem (12px) | 1.125rem | 輔助文字 |
| sm | 0.875rem (14px) | 1.375rem | 次要文字 |
| base | 1rem (16px) | 1.625rem | 正文 |
| lg | 1.125rem (18px) | 1.875rem | 強調文字 |
| xl | 1.25rem (20px) | 2rem | 小標題 |
| 2xl | 1.5rem (24px) | 2.25rem | 中標題 |
| 3xl | 1.875rem (30px) | 2.5rem | 大標題 |
| 4xl | 2.25rem (36px) | 2.75rem | 主標題 |
| 5xl | 3rem (48px) | 3.5rem | 超大標題 |

### 字重

- **Regular (400)** - 正文
- **Medium (500)** - 次要標題
- **Semibold (600)** - 主要標題
- **Bold (700)** - 強調

---

## 📐 間距系統

### 基礎間距（4px 為基準）

```
1  = 0.25rem (4px)
2  = 0.5rem  (8px)
3  = 0.75rem (12px)
4  = 1rem    (16px)  ← 基準
6  = 1.5rem  (24px)
8  = 2rem    (32px)
12 = 3rem    (48px)
16 = 4rem    (64px)
```

### 組件間距建議

- **卡片內邊距**: p-6 (24px)
- **按鈕內邊距**: px-6 py-3 (24px 12px)
- **輸入框內邊距**: px-4 py-3 (16px 12px)
- **區塊間距**: mb-6 或 mb-8
- **容器邊距**: px-4 sm:px-6 lg:px-8

---

## 🔲 圓角系統

```css
rounded-nordic-sm: 0.375rem (6px)   /* 小元素 */
rounded-nordic:    0.5rem   (8px)   /* 標準 */
rounded-nordic-lg: 0.75rem  (12px)  /* 卡片 */
rounded-nordic-xl: 1rem     (16px)  /* 大卡片 */
rounded-full:      9999px           /* 圓形 */
```

---

## 🌟 陰影系統

### 柔和陰影（減少視覺壓力）

```css
shadow-nordic-xs: 0 1px 2px rgba(0,0,0,0.03)   /* 極淺 */
shadow-nordic-sm: 0 2px 4px rgba(0,0,0,0.04)   /* 淺 */
shadow-nordic:    0 4px 8px rgba(0,0,0,0.05)   /* 標準 */
shadow-nordic-md: 0 6px 16px rgba(0,0,0,0.06)  /* 中等 */
shadow-nordic-lg: 0 10px 24px rgba(0,0,0,0.07) /* 深 */
shadow-nordic-xl: 0 16px 32px rgba(0,0,0,0.08) /* 極深 */
```

### 特殊陰影

```css
shadow-nordic-inner: inset 0 2px 4px rgba(0,0,0,0.04)  /* 內陰影 */
shadow-nordic-glow:  0 0 0 3px rgba(58,157,109,0.1)    /* 發光 */
```

---

## 🎬 動畫系統

### 過渡時間

```css
duration-200: 200ms  /* 快速 - 按鈕 hover */
duration-300: 300ms  /* 標準 - 大部分過渡 */
duration-400: 400ms  /* 慢速 - 複雜動畫 */
```

### 緩動函數

```css
ease-nordic: cubic-bezier(0.16, 1, 0.3, 1)  /* 柔和彈性 */
```

### 預設動畫

```css
animate-fade-in:      淡入
animate-fade-out:     淡出
animate-slide-up:     上滑進入
animate-slide-down:   下滑進入
animate-scale-in:     縮放進入
animate-bounce-subtle: 微彈跳
```

---

## 🧩 組件樣式

### 按鈕

```html
<!-- 主要按鈕 -->
<button class="btn btn-primary">
  主要操作
</button>

<!-- 次要按鈕 -->
<button class="btn btn-secondary">
  次要操作
</button>

<!-- 輪廓按鈕 -->
<button class="btn btn-outline">
  輪廓按鈕
</button>

<!-- 幽靈按鈕 -->
<button class="btn btn-ghost">
  幽靈按鈕
</button>
```

### 卡片

```html
<div class="card">
  <h3>卡片標題</h3>
  <p>卡片內容</p>
</div>

<!-- 帶邊框的卡片 -->
<div class="card card-bordered">
  內容
</div>
```

### 輸入框

```html
<div>
  <label class="label">標籤</label>
  <input type="text" class="input" placeholder="請輸入...">
</div>

<!-- 錯誤狀態 -->
<input type="text" class="input input-error">
```

### 徽章

```html
<span class="badge badge-primary">主要</span>
<span class="badge badge-success">成功</span>
<span class="badge badge-warning">警告</span>
<span class="badge badge-error">錯誤</span>
```

---

## 📱 響應式設計

### 斷點

```css
sm:  640px   /* 手機橫屏 */
md:  768px   /* 平板 */
lg:  1024px  /* 桌面 */
xl:  1280px  /* 大桌面 */
2xl: 1536px  /* 超大桌面 */
```

### 移動優先

所有樣式默認為移動端，然後使用斷點向上擴展：

```html
<div class="text-sm md:text-base lg:text-lg">
  響應式文字
</div>
```

---

## ✨ 設計原則

### 1. 簡潔至上
- 移除不必要的裝飾
- 保持視覺層次清晰
- 使用充足的留白

### 2. 一致性
- 統一的間距系統
- 統一的圓角大小
- 統一的陰影深度

### 3. 可訪問性
- 足夠的顏色對比度
- 清晰的焦點狀態
- 支持鍵盤導航

### 4. 性能優先
- 使用 CSS 而非圖片
- 優化動畫性能
- 減少重繪和回流

### 5. 情感設計
- 柔和的色彩減少壓力
- 流暢的動畫提升愉悅感
- 溫暖的色調營造親切感

---

## 🎯 使用建議

### 色彩使用比例（60-30-10 法則）

- **60%** - 中性背景色（白色、淺灰）
- **30%** - 主色調（森林綠）
- **10%** - 強調色（輔助色、功能色）

### 文字對比度

- **主要文字**: neutral-900 (#1c1b18) - AAA 級
- **次要文字**: neutral-500 (#78756f) - AA 級
- **輔助文字**: neutral-400 (#a8a5a1) - AA 級

### 陰影使用

- **卡片**: shadow-nordic
- **懸浮卡片**: shadow-nordic-md
- **模態框**: shadow-nordic-lg
- **按鈕**: shadow-nordic-sm

---

## 📚 參考資源

- **Figma 設計稿**: [待添加]
- **色彩心理學**: 基於色彩對情緒和行為的影響
- **北歐設計**: 簡約、功能性、自然元素
- **無障礙標準**: WCAG 2.1 AA 級

---

**設計系統版本**: 1.0.0  
**最後更新**: 2025-12-31  
**設計師**: Gemini AI
