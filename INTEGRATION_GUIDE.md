# 前後端整合指南

## 🔄 API 端點對照表

### 後端實際端點 vs 前端當前端點

#### 認證 API
| 功能 | 前端當前 | 後端實際 | 狀態 |
|------|---------|---------|------|
| 註冊 | `/auth/register` | `/auth/register` | ✅ 一致 |
| 登入 | `/auth/login` | `/auth/login` | ✅ 一致 |
| 登出 | `/auth/logout` | `/auth/logout` | ✅ 一致 |
| 刷新Token | `/auth/refresh` | `/auth/refresh` | ✅ 一致 |
| 當前用戶 | `/users/me` | `/users/me` | ✅ 一致 |

#### 商家 API
| 功能 | 前端當前 | 後端實際 | 狀態 |
|------|---------|---------|------|
| 商家列表 | `/merchants` | `/merchants` | ✅ 一致 |
| 商家詳情 | `/merchants/{id}` | `/merchants/{id}` | ✅ 一致 |
| 創建商家 | `/merchants` | `/merchants` | ✅ 一致 |
| 更新商家 | `/merchants/{id}` | `/merchants/{id}` | ✅ 一致 |
| 附近商家 | `/merchants?lat&lng&radius` | `/merchants/nearby?latitude&longitude&radius` | ⚠️ 需調整 |
| 商家統計 | `/merchants/stats` | `/merchants/{id}/stats` | ⚠️ 需調整 |

#### 商品 API
| 功能 | 前端當前 | 後端實際 | 狀態 |
|------|---------|---------|------|
| 商品列表 | `/api/v1/merchants/products` | `/products` | ❌ 需修正 |
| 創建商品 | `/api/v1/merchants/products` | `/products` | ❌ 需修正 |
| 更新商品 | `/api/v1/merchants/products/{id}` | `/products/{id}` | ❌ 需修正 |
| 刪除商品 | `/api/v1/merchants/products/{id}` | `/products/{id}` | ❌ 需修正 |
| 切換狀態 | `/api/v1/merchants/products/{id}/status` | `/products/{id}/toggle-status` | ❌ 需修正 |

#### 訂單 API
| 功能 | 前端當前 | 後端實際 | 狀態 |
|------|---------|---------|------|
| 創建訂單 | `/orders` | `/orders` | ✅ 一致 |
| 訂單列表 | `/orders` | `/orders` | ✅ 一致 |
| 訂單詳情 | `/orders/{id}` | `/orders/{number}` | ⚠️ 使用訂單號 |
| 取消訂單 | `/orders/{id}/cancel` | `/orders/{number}/cancel` | ⚠️ 使用訂單號 |

#### 評價 API
| 功能 | 前端當前 | 後端實際 | 狀態 |
|------|---------|---------|------|
| 創建評價 | 需新增 | `/reviews` | ❌ 需新增 |
| 評價列表 | 需新增 | `/reviews` | ❌ 需新增 |
| 更新評價 | 需新增 | `/reviews/{id}` | ❌ 需新增 |
| 刪除評價 | 需新增 | `/reviews/{id}` | ❌ 需新增 |
| 商家回覆 | 需新增 | `/reviews/{id}/reply` | ❌ 需新增 |

---

## 📝 需要調整的項目

### 1. 環境變數配置
- ✅ 已正確配置：`VITE_API_BASE_URL=http://localhost:8000/api/v1`

### 2. API 響應格式

**後端統一響應格式：**
```json
{
  "success": true,
  "data": {...},
  "message": "操作成功"
}
```

**前端需要調整：**
- 響應攔截器已正確處理 `response.data`
- 需要處理 `success` 字段

### 3. 認證流程

**後端登入響應：**
```json
{
  "success": true,
  "data": {
    "user": {...},
    "token": "...",
    "refresh_token": "...",
    "token_type": "bearer",
    "expires_in": 1800
  }
}
```

**前端需要調整：**
- 登入時保存 `data.token` 而不是 `access_token`
- 保存 `data.refresh_token`

### 4. 分頁格式

**後端分頁響應：**
```json
{
  "success": true,
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 100,
    "total_pages": 5
  }
}
```

### 5. 錯誤處理

**後端錯誤響應：**
```json
{
  "detail": "錯誤訊息"
}
```

---

## 🔧 需要更新的文件

### 高優先級（必須修改）

1. **`src/services/product.service.js`**
   - 移除路徑中的 `/api/v1/merchants`
   - 使用 `/products` 端點
   - 修正切換狀態端點

2. **`src/services/merchant.service.js`**
   - 更新附近商家查詢參數
   - 修正統計端點路徑

3. **`src/services/order.service.js`**
   - 使用訂單號而非 ID

4. **`src/stores/auth.js`**
   - 調整登入響應處理
   - 正確保存 token 和 refresh_token

5. **新增 `src/services/review.service.js`**
   - 實現評價相關 API

### 中優先級（建議修改）

1. **`src/services/api.js`**
   - 增強錯誤處理
   - 添加 Token 刷新邏輯

2. **各個 Pinia Stores**
   - 調整響應數據處理
   - 處理 `success` 字段

---

## ✅ 整合檢查清單

### 環境配置
- [x] API Base URL 正確配置
- [ ] Google Maps API Key 配置
- [ ] 環境變數載入測試

### API 服務
- [ ] 更新 product.service.js
- [ ] 更新 merchant.service.js
- [ ] 更新 order.service.js
- [ ] 新增 review.service.js
- [ ] 更新 admin.service.js

### 狀態管理
- [ ] 更新 auth store 登入邏輯
- [ ] 更新 product store
- [ ] 更新 merchant store
- [ ] 更新 order store
- [ ] 新增/更新 review store

### 測試
- [ ] 註冊/登入流程
- [ ] 商家 CRUD
- [ ] 商品 CRUD
- [ ] 訂單流程
- [ ] 評價功能

---

## 🚀 整合步驟

### 第一階段：核心功能（今天完成）
1. 更新所有 API 服務文件
2. 調整 auth store
3. 測試認證流程
4. 測試商家和商品基本功能

### 第二階段：完整功能（明天）
1. 實現評價功能
2. 完善訂單流程
3. 測試所有功能
4. 錯誤處理優化

### 第三階段：優化（後天）
1. 添加載入狀態
2. 優化用戶體驗
3. 性能優化
4. 準備部署

---

## 📌 注意事項

1. **訂單使用訂單號而非 ID**
   - 後端使用 `order_number` 作為唯一標識
   - 前端需要相應調整

2. **商品路徑簡化**
   - 後端直接使用 `/products`
   - 不需要 `/merchants/products`

3. **統計端點需要 ID**
   - 商家統計：`/merchants/{id}/stats`
   - 商品統計：`/products/{id}/stats`

4. **附近商家參數名稱**
   - 使用 `latitude` 和 `longitude`
   - 不是 `lat` 和 `lng`

5. **響應格式統一**
   - 所有成功響應都包含 `success` 字段
   - 數據在 `data` 字段中
   - 分頁信息在 `pagination` 字段中
