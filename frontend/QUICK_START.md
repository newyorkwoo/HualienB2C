# 快速開始指南 - 花蓮商家網前端

## 🎉 專案狀態

✅ **前端開發完成！**

所有必要的元件、頁面、服務和狀態管理都已完成，可以開始與後端 API 對接。

---

## 📁 已完成的檔案清單

### 服務層 (Services)

```
src/services/
├── api.js                 # Axios 配置
├── auth.service.js        # 認證服務
├── merchant.service.js    # 商家服務
├── product.service.js     # 商品服務
├── admin.service.js       # 管理員服務
├── order.service.js       # 訂單服務 ✨ 新建
└── review.service.js      # 評價服務 ✨ 新建
```

### 狀態管理 (Stores)

```
src/stores/
├── auth.js                # 認證狀態
├── cart.js                # 購物車狀態
├── product.js             # 商品狀態
├── admin.js               # 管理員狀態
├── merchant.js            # 商家狀態 ✨ 新建
├── order.js               # 訂單狀態 ✨ 新建
└── review.js              # 評價狀態 ✨ 新建
```

### 頁面組件

```
src/views/
├── merchant/              # 商家後台 (4頁)
│   ├── Dashboard.vue
│   ├── Products.vue
│   ├── Orders.vue
│   └── Settings.vue
├── admin/                 # 管理員後台 (3頁)
│   ├── Dashboard.vue
│   ├── Merchants.vue
│   └── Users.vue
├── Home.vue               # 首頁
├── MerchantList.vue       # 商家列表
├── MerchantDetail.vue     # 商家詳情
├── ProductDetail.vue      # 商品詳情
├── Cart.vue               # 購物車
├── Checkout.vue           # 結帳
├── Orders.vue             # 訂單列表
└── OrderDetail.vue        # 訂單詳情
```

### 通用元件

```
src/components/common/
├── Button.vue
├── Input.vue
├── Select.vue
├── Modal.vue
├── Table.vue
├── Pagination.vue
└── ImageUpload.vue
```

---

## 🚀 快速啟動

### 1. 安裝依賴

```bash
cd frontend
npm install
```

### 2. 啟動開發伺服器

```bash
npm run dev
```

開啟瀏覽器訪問: http://localhost:5174

### 3. 建置生產版本

```bash
npm run build
npm run preview
```

---

## 🔧 配置後端 API

### 修改 API 基礎 URL

編輯 `src/services/api.js`:

```javascript
const api = axios.create({
  baseURL: "http://localhost:8000/api", // 修改為你的後端 API 地址
  timeout: 10000,
});
```

### API 端點要求

後端需要實現以下端點，詳細規格請參考 `API_INTEGRATION_GUIDE.md`：

**認證** (5 個)

- POST /auth/register
- POST /auth/login
- POST /auth/logout
- POST /auth/refresh
- GET /users/me

**商家** (4 個)

- GET /merchants
- GET /merchants/:id
- GET /merchants/nearby
- GET /merchants/:id/reviews

**商品** (5 個)

- GET /products
- POST /products
- PUT /products/:id
- DELETE /products/:id
- POST /products/:id/toggle-status

**訂單** (6 個)

- POST /orders
- GET /orders
- GET /orders/:id
- POST /orders/:id/cancel
- POST /orders/:id/confirm
- GET /orders/:id/tracking

**管理員** (8 個)

- GET /admin/merchants
- POST /admin/merchants/:id/approve
- POST /admin/merchants/:id/reject
- POST /admin/merchants/:id/suspend
- GET /admin/users
- PUT /admin/users/:id/role
- POST /admin/users/:id/suspend
- GET /admin/stats

**評價** (3 個)

- POST /reviews
- PUT /reviews/:id
- DELETE /reviews/:id

---

## 📚 文檔參考

### 1. PROJECT_SUMMARY.md

完整的專案總結，包括：

- 所有已完成的功能
- 技術架構說明
- 設計系統規範
- 測試建議

### 2. API_INTEGRATION_GUIDE.md

API 整合完整指南，包括：

- 如何在頁面中使用 Stores
- 常見使用範例
- 錯誤處理
- 加載狀態管理
- API 端點對照表

### 3. INTEGRATION_EXAMPLES.md

實際頁面整合範例，包括：

- MerchantList.vue 整合範例
- Products.vue 整合範例
- Checkout.vue 整合範例
- 關鍵改變總結

---

## 🎯 整合檢查清單

### 前端準備 ✅

- [x] 所有通用元件完成
- [x] 所有頁面完成
- [x] 所有 API 服務完成
- [x] 所有 Pinia stores 完成
- [x] 路由配置完成
- [x] 設計系統建立

### 後端對接 ⏳

- [ ] 實現所有 API 端點
- [ ] 測試 API 連接
- [ ] 調整響應格式（如需要）
- [ ] 錯誤處理測試

### 功能測試 ⏳

- [ ] 用戶註冊/登入
- [ ] 商家管理功能
- [ ] 商品 CRUD
- [ ] 購物車流程
- [ ] 結帳流程
- [ ] 訂單管理
- [ ] 管理員審核

### 優化 ⏳

- [ ] 響應式測試
- [ ] 效能優化
- [ ] SEO 優化
- [ ] 圖片優化

---

## 💡 快速測試

### 1. 檢查所有頁面

訪問以下 URL 確認頁面正常顯示：

```
顧客前台:
http://localhost:5174/                    # 首頁
http://localhost:5174/merchants           # 商家列表
http://localhost:5174/merchants/1         # 商家詳情
http://localhost:5174/products/1          # 商品詳情
http://localhost:5174/cart                # 購物車
http://localhost:5174/checkout            # 結帳
http://localhost:5174/orders              # 訂單列表
http://localhost:5174/orders/1            # 訂單詳情

商家後台:
http://localhost:5174/merchant/dashboard  # 商家儀表板
http://localhost:5174/merchant/products   # 商品管理
http://localhost:5174/merchant/orders     # 訂單管理
http://localhost:5174/merchant/settings   # 設定

管理員後台:
http://localhost:5174/admin/dashboard     # 管理員儀表板
http://localhost:5174/admin/merchants     # 商家管理
http://localhost:5174/admin/users         # 用戶管理
```

### 2. 檢查 Stores

打開瀏覽器開發者工具的 Console，輸入：

```javascript
// 檢查 Pinia stores
window.__PINIA__; // 應該能看到所有 stores
```

### 3. 檢查 API 配置

```javascript
// 在任何頁面的 Console 輸入
console.log(import.meta.env.VITE_API_URL);
```

---

## 🐛 常見問題

### Q: 無法啟動開發伺服器？

A: 確認 Node.js 版本 >= 16，然後重新安裝依賴：

```bash
rm -rf node_modules package-lock.json
npm install
```

### Q: API 請求失敗？

A: 檢查：

1. 後端 API 是否正在運行
2. `src/services/api.js` 中的 baseURL 是否正確
3. CORS 設定是否正確

### Q: 頁面顯示空白？

A: 打開瀏覽器 Console 查看錯誤訊息，通常是：

1. 路由配置問題
2. 元件引入路徑錯誤
3. API 調用失敗

### Q: Stores 無法使用？

A: 確認：

1. `main.js` 中已經註冊 Pinia
2. 在組件中正確引入 store
3. 使用 `const store = useXxxStore()` 方式調用

---

## 📞 下一步

1. **啟動後端開發**

   - 參考 API 端點需求
   - 實現資料庫 schema
   - 實現所有 API 端點

2. **前後端對接**

   - 確認 API 格式一致
   - 測試所有 API 調用
   - 處理錯誤情況

3. **功能測試**

   - 端到端測試
   - 用戶體驗測試
   - 效能測試

4. **部署準備**
   - 環境變數設定
   - 建置優化
   - 部署配置

---

## 🎊 恭喜！

前端開發已經完成！所有必要的元件、頁面、服務和狀態管理都已就緒。

現在可以開始：

1. 後端 API 開發
2. 前後端整合測試
3. 功能完善和優化

加油！💪
