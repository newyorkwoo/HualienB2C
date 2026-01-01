# 🚀 花蓮商家網 - 快速啟動指南

## 當前完成的功能

### ✅ 共用組件庫 (7 個)

- Button, Input, Select, Modal, Table, Pagination, ImageUpload
- 完全符合 Nordic 簡約設計風格
- 響應式設計，支援手機/平板/桌面

### ✅ 商家管理後台 (部分完成)

- **儀表板**: 統計數據、最近訂單、快速操作
- **商品管理**: 完整的 CRUD 功能（新增/編輯/刪除/上下架）
- **訂單管理**: 結構已規劃（待實作）
- **商店設定**: 待實作

### ✅ 超級管理員後台 (架構已建立)

- API 服務層完成
- Pinia 狀態管理完成
- 頁面待實作

### ✅ 技術基礎設施

- Vue 3 + Composition API
- Vite 開發伺服器
- Tailwind CSS Nordic 主題
- Pinia 狀態管理
- Vue Router 路由系統
- Axios API 服務層

## 📂 項目結構

```
frontend/
├── src/
│   ├── components/
│   │   ├── common/          # 共用組件
│   │   │   ├── Button.vue
│   │   │   ├── Input.vue
│   │   │   ├── Select.vue
│   │   │   ├── Modal.vue
│   │   │   ├── Table.vue
│   │   │   ├── Pagination.vue
│   │   │   └── ImageUpload.vue
│   │   └── layout/          # 佈局組件
│   │       ├── AppHeader.vue
│   │       └── AppFooter.vue
│   ├── views/
│   │   ├── Home.vue         # 首頁
│   │   ├── auth/            # 登入/註冊
│   │   ├── merchant/        # 商家後台
│   │   │   ├── Dashboard.vue    ✅ 完成
│   │   │   ├── Products.vue     ✅ 完成
│   │   │   ├── Orders.vue       ⏳ 待完成
│   │   │   └── Settings.vue     ⏳ 待完成
│   │   └── admin/           # 管理員後台
│   │       ├── Dashboard.vue    ⏳ 待完成
│   │       ├── Merchants.vue    ⏳ 待完成
│   │       └── Users.vue        ⏳ 待完成
│   ├── stores/              # Pinia 狀態管理
│   │   ├── auth.js          ✅ 完成
│   │   ├── cart.js          ✅ 完成
│   │   ├── product.js       ✅ 完成
│   │   └── admin.js         ✅ 完成
│   ├── services/            # API 服務層
│   │   ├── api.js           ✅ 完成
│   │   ├── auth.service.js  ✅ 完成
│   │   ├── merchant.service.js ✅ 完成
│   │   ├── product.service.js  ✅ 完成
│   │   └── admin.service.js    ✅ 完成
│   └── router/              # 路由配置
│       └── index.js         ✅ 完成
```

## 🎯 如何訪問已完成的頁面

### 前提條件

```bash
# 確保前端伺服器正在運行
cd frontend
npm run dev
```

### 訪問路徑

#### 🏪 商家後台（已完成部分）

1. **商家儀表板**

   - URL: http://localhost:5174/merchant/dashboard
   - 功能: 查看統計數據、最近訂單、快速操作

2. **商品管理**
   - URL: http://localhost:5174/merchant/products
   - 功能:
     - ✅ 查看商品列表
     - ✅ 搜尋商品
     - ✅ 分類篩選
     - ✅ 新增商品（點擊右上角按鈕）
     - ✅ 編輯商品（點擊鉛筆圖示）
     - ✅ 上下架商品（點擊眼睛圖示）
     - ✅ 刪除商品（點擊垃圾桶圖示）
     - ✅ 圖片上傳
     - ✅ 分頁顯示

#### 👤 一般頁面

- **首頁**: http://localhost:5174/
- **登入**: http://localhost:5174/login
- **註冊**: http://localhost:5174/register

#### 👨‍💼 管理員後台（結構已建立，內容待實作）

- **管理員儀表板**: http://localhost:5174/admin/dashboard
- **商家管理**: http://localhost:5174/admin/merchants
- **用戶管理**: http://localhost:5174/admin/users

## 🎨 設計特色

### Nordic 簡約風格

- **主色**: Sage Green (#8BA888) - 鼠尾草綠
- **輔色**: Terracotta (#D4A574) - 赤陶色
- **點綴**: Sand (#E8DCC4) - 沙色
- **中性**: Stone (#B8B5AC) - 石灰色

### 組件特色

- 圓角設計 (8px)
- 柔和陰影
- 流暢過渡動畫
- 響應式佈局
- 一致的間距系統

## 🔍 測試已完成功能

### 1. 測試商品管理

```
1. 訪問 http://localhost:5174/merchant/products
2. 點擊「新增商品」按鈕
3. 填寫表單：
   - 商品名稱: "測試商品"
   - 分類: "食品"
   - 價格: 200
   - 庫存: 50
   - 描述: "這是測試商品"
4. 上傳圖片（拖放或點擊上傳）
5. 點擊「新增」
6. 查看商品出現在列表中
7. 測試搜尋、篩選功能
8. 測試編輯、上下架、刪除功能
```

### 2. 測試響應式設計

```
1. 打開瀏覽器開發者工具 (F12)
2. 切換到設備模擬器
3. 測試不同螢幕尺寸：
   - 手機 (375px)
   - 平板 (768px)
   - 桌面 (1024px+)
4. 確認佈局自動調整
```

### 3. 測試組件交互

```
1. Modal 彈窗動畫
2. Button 載入狀態
3. Table 排序和點擊
4. Pagination 分頁切換
5. ImageUpload 拖放上傳
```

## 📋 後續開發計劃

### 第一階段：完善商家功能 (預計 2-3 天)

- [ ] 完成訂單管理頁面
- [ ] 完成商店設定頁面 - [ ] 整合真實 API
- [ ] 測試所有商家功能

### 第二階段：實作管理員功能 (預計 2-3 天)

- [ ] 管理員儀表板
- [ ] 商家審核系統
- [ ] 用戶管理系統
- [ ] 平台統計分析

### 第三階段：前台功能 (預計 3-4 天)

- [ ] 商家列表 + Google Maps
- [ ] 商家詳情頁
- [ ] 商品詳情頁
- [ ] 購物車和結帳
- [ ] 訂單追蹤

### 第四階段：整合測試 (預計 2 天)

- [ ] 前後端 API 整合
- [ ] 完整流程測試
- [ ] 錯誤處理優化
- [ ] 性能優化

## 💻 開發命令

```bash
# 啟動開發伺服器
npm run dev

# 建置生產版本
npm run build

# 預覽生產版本
npm run preview

# 格式化程式碼
npm run lint
```

## 🐛 已知問題

無重大問題。所有已完成功能運作正常。

## 📞 技術支援

如有問題，請查看：

1. `/frontend/README.md` - 前端專案說明
2. `/FRONTEND_PROGRESS.md` - 詳細進度報告
3. 組件源碼位於 `/frontend/src/components/`

## 🎉 當前成果

- ✅ **7 個可重用組件** 完全符合設計規範
- ✅ **完整的商品管理系統** 包含 CRUD 和狀態管理
- ✅ **專業的儀表板** 含統計數據和視覺化
- ✅ **完整的 API 服務層** 準備對接後端
- ✅ **狀態管理系統** Pinia stores 完整實現
- ✅ **響應式設計** 支援所有設備

**總體前端進度: 約 35% 完成**

主要的商家功能和組件庫已經建立完成，為後續開發奠定了堅實的基礎！
