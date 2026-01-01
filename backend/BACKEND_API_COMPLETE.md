# 花蓮商家網 - 後端 API 開發完成

## ✅ 已完成功能

### 資料庫模型 (Models)
- ✅ User - 用戶模型
- ✅ Merchant - 商家模型（含 PostGIS 地理位置）
- ✅ Product - 商品模型
- ✅ Order - 訂單模型
- ✅ OrderItem - 訂單項目模型
- ✅ Review - 評價模型

### API 端點

#### 認證 API (`/api/v1/auth`)
- ✅ `POST /register` - 用戶註冊
- ✅ `POST /login` - 用戶登入
- ✅ `POST /logout` - 用戶登出
- ✅ `POST /refresh` - 刷新 Token

#### 用戶 API (`/api/v1/users`)
- ✅ `GET /me` - 獲取當前用戶資訊
- ✅ `GET /` - 獲取用戶列表（管理員）
- ✅ `GET /{user_id}` - 獲取用戶詳情（管理員）
- ✅ `PATCH /{user_id}/role` - 更新用戶角色（管理員）
- ✅ `POST /{user_id}/suspend` - 停用用戶（管理員）
- ✅ `POST /{user_id}/activate` - 啟用用戶（管理員）
- ✅ `GET /stats/summary` - 獲取用戶統計（管理員）

#### 商家 API (`/api/v1/merchants`)
- ✅ `GET /` - 獲取商家列表（支援分類、搜尋、地理位置篩選）
- ✅ `GET /nearby` - 獲取附近商家
- ✅ `GET /{merchant_id}` - 獲取商家詳情
- ✅ `POST /` - 創建商家
- ✅ `PATCH /{merchant_id}` - 更新商家資訊
- ✅ `GET /{merchant_id}/stats` - 獲取商家統計
- ✅ `POST /{merchant_id}/approve` - 核准商家（管理員）
- ✅ `POST /{merchant_id}/reject` - 拒絕商家（管理員）
- ✅ `POST /{merchant_id}/suspend` - 停權商家（管理員）

#### 商品 API (`/api/v1/products`)
- ✅ `GET /` - 獲取商品列表（支援多種篩選）
- ✅ `GET /{product_id}` - 獲取商品詳情
- ✅ `POST /` - 創建商品（商家）
- ✅ `PUT /{product_id}` - 更新商品（商家）
- ✅ `DELETE /{product_id}` - 刪除商品（商家）
- ✅ `POST /{product_id}/toggle-status` - 切換上下架狀態（商家）
- ✅ `GET /{product_id}/stats` - 獲取商品統計（商家）

#### 訂單 API (`/api/v1/orders`)
- ✅ `POST /` - 創建訂單
- ✅ `GET /` - 獲取訂單列表
- ✅ `GET /{order_number}` - 獲取訂單詳情
- ✅ `PATCH /{order_number}` - 更新訂單狀態（商家）
- ✅ `POST /{order_number}/cancel` - 取消訂單
- ✅ `GET /stats/summary` - 獲取訂單統計（商家）

#### 評價 API (`/api/v1/reviews`)
- ✅ `POST /` - 創建評價
- ✅ `GET /` - 獲取評價列表
- ✅ `PUT /{review_id}` - 更新評價
- ✅ `DELETE /{review_id}` - 刪除評價
- ✅ `POST /{review_id}/reply` - 商家回覆評價
- ✅ `GET /stats/summary` - 獲取評價統計

## 🚀 快速開始

### 1. 安裝依賴

```bash
cd backend
pip install -r requirements.txt -r requirements-dev.txt
```

### 2. 設置環境變數

複製 `.env.example` 為 `.env` 並修改配置：

```bash
cp .env.example .env
```

### 3. 初始化資料庫

```bash
# 創建資料庫遷移
alembic revision --autogenerate -m "Initial migration"

# 執行遷移
alembic upgrade head
```

### 4. 啟動開發伺服器

```bash
uvicorn app.main:app --reload
```

訪問：
- API 文檔: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## 🐳 使用 Docker

```bash
# 從專案根目錄
docker-compose up -d

# 進入後端容器
docker-compose exec backend bash

# 執行資料庫遷移
alembic upgrade head
```

## 📊 資料庫架構

### 主要表結構

1. **users** - 用戶表
   - 基本資訊、角色、認證狀態

2. **merchants** - 商家表
   - 商家資訊、地理位置（PostGIS）、評分、狀態

3. **products** - 商品表
   - 商品資訊、價格、庫存、統計數據

4. **orders** - 訂單表
   - 訂單資訊、收件資訊、付款狀態、配送狀態

5. **order_items** - 訂單項目表
   - 訂單商品明細

6. **reviews** - 評價表
   - 評價內容、評分、商家回覆

### 關聯關係

```
User (1) ─── (1) Merchant
Merchant (1) ─── (N) Product
Merchant (1) ─── (N) Order
Merchant (1) ─── (N) Review
Product (1) ─── (N) OrderItem
Product (1) ─── (N) Review
Order (1) ─── (N) OrderItem
Order (1) ─── (1) Review
```

## 🔐 認證機制

### JWT Token 認證

1. **註冊/登入** - 獲取 access_token 和 refresh_token
2. **API 請求** - Header 攜帶 `Authorization: Bearer <access_token>`
3. **Token 刷新** - 使用 refresh_token 獲取新的 access_token

### 角色權限

- **customer** - 一般顧客
  - 瀏覽商家和商品
  - 下訂單
  - 評價商家和商品

- **merchant** - 商家
  - 管理商品
  - 處理訂單
  - 回覆評價
  - 查看統計數據

- **admin** - 管理員
  - 審核商家
  - 管理用戶
  - 查看平台統計

## 📝 API 使用範例

### 1. 用戶註冊

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "testuser",
    "password": "password123",
    "phone": "0912345678",
    "role": "customer"
  }'
```

### 2. 用戶登入

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=password123"
```

### 3. 創建商家

```bash
curl -X POST "http://localhost:8000/api/v1/merchants" \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "測試商家",
    "category": "食",
    "description": "這是一家測試商家",
    "phone": "03-1234567",
    "address": "花蓮市中正路123號",
    "latitude": 23.9871,
    "longitude": 121.6015
  }'
```

### 4. 創建商品

```bash
curl -X POST "http://localhost:8000/api/v1/products" \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "測試商品",
    "category": "食品",
    "price": 299.0,
    "stock": 100,
    "description": "這是一個測試商品"
  }'
```

### 5. 創建訂單

```bash
curl -X POST "http://localhost:8000/api/v1/orders" \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "merchant_id": 1,
    "items": [
      {
        "product_id": 1,
        "quantity": 2
      }
    ],
    "recipient_name": "張三",
    "recipient_phone": "0912345678",
    "recipient_address": "花蓮市中正路456號",
    "shipping_method": "宅配",
    "payment_method": "信用卡"
  }'
```

## 🔧 開發工具

### 資料庫遷移

```bash
# 創建新遷移
alembic revision --autogenerate -m "描述"

# 執行遷移
alembic upgrade head

# 回滾遷移
alembic downgrade -1

# 查看遷移歷史
alembic history
```

### 測試

```bash
# 運行測試
pytest

# 查看覆蓋率
pytest --cov=app tests/
```

## 📈 性能優化

- ✅ 資料庫連接池配置
- ✅ 索引優化（email, role, status 等）
- ✅ 分頁查詢
- ✅ 地理位置查詢優化（PostGIS）
- ✅ 評分自動更新機制

## 🐛 錯誤處理

所有 API 返回統一格式：

**成功響應：**
```json
{
  "success": true,
  "data": {...},
  "message": "操作成功"
}
```

**錯誤響應：**
```json
{
  "detail": "錯誤訊息"
}
```

## 📚 技術棧

- **FastAPI** - 現代化 Python Web 框架
- **SQLAlchemy 2.0** - ORM
- **PostgreSQL + PostGIS** - 資料庫 + 地理擴展
- **Alembic** - 資料庫遷移工具
- **JWT** - 認證機制
- **Pydantic** - 資料驗證
- **Uvicorn** - ASGI 伺服器

## 🎯 下一步

- [ ] 添加圖片上傳功能（整合 Cloudinary 或 AWS S3）
- [ ] 實現金流整合
- [ ] 添加 WebSocket 支援（即時通知）
- [ ] 實現快取機制（Redis）
- [ ] 添加單元測試和整合測試
- [ ] API 限流和安全加固
- [ ] 日誌和監控系統

## 📞 聯絡資訊

如有問題，請查看 API 文檔：http://localhost:8000/api/docs
