# Supabase 部署指南

本專案支援使用 Supabase 作為 PostgreSQL 資料庫服務，提供免費且可靠的雲端資料庫解決方案。

## 📋 前置準備

- Supabase 帳號（[註冊](https://supabase.com)）
- 專案已安裝並配置完成

## 🚀 部署步驟

### 1. 建立 Supabase 專案

1. 登入 [Supabase Dashboard](https://app.supabase.com)
2. 點擊 "New Project"
3. 填寫專案資訊：

   - **Name**: HualienB2C
   - **Database Password**: 設定強密碼（記下來）
   - **Region**: 選擇最近的區域（建議 Northeast Asia - Tokyo）
   - **Pricing Plan**: Free（開發測試用）

4. 等待專案建立完成（約 2 分鐘）

### 2. 啟用 PostGIS 擴展

專案使用地理位置功能，需要啟用 PostGIS：

1. 進入專案後，點擊左側 **SQL Editor**
2. 點擊 "+ New query"
3. 執行以下 SQL：

```sql
-- 啟用 PostGIS 擴展（地理位置功能）
CREATE EXTENSION IF NOT EXISTS postgis;

-- 驗證安裝
SELECT PostGIS_Version();
```

4. 點擊 "Run" 執行

### 3. 獲取資料庫連接資訊

1. 點擊左側 **Project Settings** → **Database**
2. 找到 **Connection string** 區域
3. 選擇 **URI** 格式

您會看到類似這樣的連接字串：

```
postgresql://postgres:[YOUR-PASSWORD]@db.abcdefghijklmn.supabase.co:5432/postgres
```

**兩種連接模式：**

- **直接連接（端口 5432）**: 適合開發環境

  ```
  postgresql://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:5432/postgres
  ```

- **連接池（端口 6543）**: 適合生產環境，推薦！
  ```
  postgresql://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:6543/postgres?pgbouncer=true
  ```

### 4. 更新本地環境變數

編輯 `backend/.env` 文件：

```bash
# Supabase 資料庫連接（生產環境用連接池）
DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.[YOUR-PROJECT-REF].supabase.co:6543/postgres?pgbouncer=true

# 或開發環境用直接連接
# DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.[YOUR-PROJECT-REF].supabase.co:5432/postgres

# JWT 密鑰（必須更換！）
SECRET_KEY=your-super-secret-key-min-32-characters

# CORS 設定（根據前端部署位置調整）
CORS_ORIGINS=http://localhost:5173,https://your-netlify-app.netlify.app

# 其他設定
DEBUG=False
ENVIRONMENT=production
```

### 5. 執行資料庫遷移

#### 方法 A：使用 Docker（推薦）

```bash
# 啟動後端容器
docker-compose up backend -d

# 執行遷移
docker-compose exec backend alembic upgrade head

# 初始化資料（創建管理員帳號和測試商家）
docker-compose exec backend python init_db.py
docker-compose exec backend python create_test_merchants.py
```

#### 方法 B：本地 Python 環境

```bash
cd backend

# 安裝依賴
pip install -r requirements.txt

# 執行遷移
alembic upgrade head

# 初始化資料
python init_db.py
python create_test_merchants.py
```

### 6. 驗證資料庫

在 Supabase Dashboard 的 **Table Editor** 中，應該能看到以下表格：

- ✅ users
- ✅ merchants
- ✅ products
- ✅ orders
- ✅ order_items
- ✅ reviews

### 7. 前端部署配置

如果前端部署在 Netlify：

**netlify.toml**（建立此文件）：

```toml
[build]
  base = "frontend"
  command = "npm run build"
  publish = "dist"

[[redirects]]
  from = "/api/*"
  to = "https://your-backend-url.com/api/:splat"
  status = 200
  force = true

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
```

**更新前端 API 基礎 URL**：

編輯 `frontend/src/services/api.js`：

```javascript
const baseURL = import.meta.env.PROD
  ? "https://your-backend-url.com/api/v1" // 生產環境
  : "http://localhost:8000/api/v1"; // 開發環境
```

## 🔒 安全性檢查清單

- [ ] 更改所有測試帳號密碼（見 [SECURITY.md](SECURITY.md)）
- [ ] 生成新的 SECRET_KEY（32+ 字元）
- [ ] 設定正確的 CORS_ORIGINS
- [ ] 啟用 Supabase RLS（Row Level Security）- 可選
- [ ] 設定資料庫備份計劃
- [ ] 啟用 SSL 連接（Supabase 預設啟用）

## 📊 Supabase 監控

### 查看資料庫使用情況

1. 進入 **Project Settings** → **Usage**
2. 監控：
   - 資料庫大小
   - 活躍連接數
   - API 請求數

### 查看資料庫日誌

1. 進入 **Logs** → **Database**
2. 可以看到所有 SQL 查詢和錯誤

## 🎯 後端部署選項

### 選項 1：Railway.app（推薦）

Railway 提供免費額度，適合搭配 Supabase：

```bash
# 安裝 Railway CLI
npm install -g @railway/cli

# 登入
railway login

# 初始化專案
railway init

# 設定環境變數
railway variables set DATABASE_URL="postgresql://..."
railway variables set SECRET_KEY="..."

# 部署
railway up
```

### 選項 2：Render.com

1. 連接 GitHub 倉庫
2. 選擇 Web Service
3. 設定：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000`
4. 添加環境變數

### 選項 3：Fly.io

```bash
# 安裝 Fly CLI
curl -L https://fly.io/install.sh | sh

# 登入
flyctl auth login

# 部署
flyctl launch
```

## 🧪 測試連接

執行測試腳本驗證連接：

```bash
cd backend
python -c "
from app.core.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text('SELECT version()'))
    print('✅ 資料庫連接成功！')
    print(result.fetchone()[0])
"
```

## 💰 成本估算

**Supabase 免費層限制：**

- 500MB 資料庫空間
- 2GB 帶寬/月
- 50,000 月活躍用戶
- 500MB 檔案儲存

**升級至 Pro 計畫（$25/月）：**

- 8GB 資料庫空間
- 50GB 帶寬/月
- 100,000 月活躍用戶
- 100GB 檔案儲存

對於初期開發和中小型專案，免費層完全足夠！

## 📚 相關資源

- [Supabase 文檔](https://supabase.com/docs)
- [PostGIS 文檔](https://postgis.net/documentation/)
- [FastAPI + Supabase 指南](https://supabase.com/docs/guides/getting-started/tutorials/with-python)
- [專案安全指南](SECURITY.md)

## ❓ 常見問題

### Q: 為什麼要用連接池（port 6543）？

A: 連接池可以有效管理資料庫連接，避免連接數耗盡，特別適合 serverless 或高並發場景。

### Q: 可以使用 Supabase 的 Auth 嗎？

A: 可以，但專案已實作 JWT 認證。如果要切換到 Supabase Auth，需要重構認證邏輯。

### Q: 資料庫遷移失敗怎麼辦？

A: 檢查：

1. DATABASE_URL 是否正確
2. PostGIS 是否已啟用
3. 查看 Supabase Logs 的錯誤訊息

### Q: 如何備份資料？

A: Supabase 自動每日備份（保留 7 天）。也可以手動匯出：

```bash
pg_dump -h db.[PROJECT-REF].supabase.co -U postgres -d postgres > backup.sql
```

## 🎉 完成！

資料庫配置完成後：

1. 後端可以部署到 Railway/Render/Fly.io
2. 前端可以部署到 Netlify/Vercel
3. 資料庫使用 Supabase 託管

所有服務都有免費層，適合開發和小型專案！
