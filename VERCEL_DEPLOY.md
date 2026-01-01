# Vercel 部署指南

本專案可以使用 Vercel 進行部署，前端和後端採用不同策略。

## 🎯 推薦部署架構

```
Frontend  → Vercel (免費)
Backend   → Railway/Render (免費額度)
Database  → Supabase (免費 500MB)
```

**為什麼這樣部署？**

- ✅ Vercel 最適合靜態網站和 Next.js
- ✅ FastAPI 需要長時間運行的服務器，不適合 serverless
- ✅ 分離部署更靈活，易於擴展

## 📦 方案 A：前端部署到 Vercel（推薦）

### 步驟 1：準備前端專案

創建 `frontend/vercel.json`：

```json
{
  "version": 2,
  "builds": [
    {
      "src": "package.json",
      "use": "@vercel/static-build",
      "config": {
        "distDir": "dist"
      }
    }
  ],
  "routes": [
    {
      "handle": "filesystem"
    },
    {
      "src": "/(.*)",
      "dest": "/index.html"
    }
  ]
}
```

### 步驟 2：更新 package.json

編輯 `frontend/package.json`，確保有以下腳本：

```json
{
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "vercel-build": "npm run build"
  }
}
```

### 步驟 3：配置環境變數

創建 `frontend/.env.production`：

```bash
# 後端 API 地址（部署後更新）
VITE_API_BASE_URL=https://your-backend-url.railway.app/api/v1

# 或使用 Render
# VITE_API_BASE_URL=https://your-backend-url.onrender.com/api/v1
```

### 步驟 4：更新 API 配置

編輯 `frontend/src/services/api.js`：

```javascript
// API 基礎 URL - 自動適配環境
const baseURL =
  import.meta.env.VITE_API_BASE_URL ||
  (import.meta.env.PROD
    ? "https://your-backend-url.railway.app/api/v1"
    : "http://localhost:8000/api/v1");

const api = axios.create({
  baseURL,
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
});
```

### 步驟 5：部署到 Vercel

#### 方法 A：使用 Vercel CLI

```bash
# 安裝 Vercel CLI
npm install -g vercel

# 登入
vercel login

# 進入前端目錄
cd frontend

# 部署
vercel

# 生產部署
vercel --prod
```

#### 方法 B：使用 GitHub 整合（推薦）

1. 登入 [Vercel Dashboard](https://vercel.com)
2. 點擊 "Add New..." → "Project"
3. 連接 GitHub 倉庫 `newyorkwoo/HualienB2C`
4. 配置專案：

   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

5. 添加環境變數：

   - `VITE_API_BASE_URL`: 後端 API 地址

6. 點擊 "Deploy"

### 步驟 6：配置自訂網域（可選）

1. 在 Vercel 專案設定中點擊 "Domains"
2. 添加您的網域
3. 配置 DNS 記錄（Vercel 會提供指引）

## 🚀 方案 B：後端部署到 Railway

### 步驟 1：準備後端

確保 `backend/requirements.txt` 包含所有依賴。

### 步驟 2：創建 railway.toml

創建 `backend/railway.toml`：

```toml
[build]
builder = "NIXPACKS"

[deploy]
startCommand = "uvicorn app.main:app --host 0.0.0.0 --port $PORT"
healthcheckPath = "/health"
healthcheckTimeout = 100
restartPolicyType = "ON_FAILURE"
restartPolicyMaxRetries = 10
```

### 步驟 3：創建健康檢查端點

編輯 `backend/app/main.py`，添加：

```python
@app.get("/health")
async def health_check():
    """健康檢查端點"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}
```

### 步驟 4：部署到 Railway

#### 使用 Railway CLI

```bash
# 安裝 Railway CLI
npm install -g @railway/cli

# 登入
railway login

# 初始化專案
railway init

# 連結到新專案
railway link

# 設定環境變數
railway variables set DATABASE_URL="postgresql://postgres:password@db.xxx.supabase.co:5432/postgres"
railway variables set SECRET_KEY="your-secret-key-min-32-chars"
railway variables set CORS_ORIGINS="https://your-app.vercel.app"
railway variables set DEBUG="False"
railway variables set ENVIRONMENT="production"

# 部署
railway up
```

#### 使用 GitHub 整合

1. 登入 [Railway Dashboard](https://railway.app)
2. 點擊 "New Project"
3. 選擇 "Deploy from GitHub repo"
4. 選擇 `newyorkwoo/HualienB2C` 倉庫
5. 配置：

   - **Root Directory**: `backend`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

6. 添加環境變數（同上）
7. 點擊 "Deploy"

### 步驟 5：執行資料庫遷移

```bash
# 使用 Railway CLI
railway run alembic upgrade head
railway run python init_db.py
railway run python create_test_merchants.py
```

### 步驟 6：獲取後端 URL

部署完成後，Railway 會提供一個 URL，例如：

```
https://hualienb2c-backend-production.up.railway.app
```

### 步驟 7：更新前端環境變數

回到 Vercel Dashboard：

1. 進入專案設定 → "Environment Variables"
2. 更新 `VITE_API_BASE_URL`:
   ```
   https://hualienb2c-backend-production.up.railway.app/api/v1
   ```
3. 重新部署前端

## 🎯 方案 C：後端部署到 Render

### 步驟 1：創建 render.yaml

創建 `render.yaml` 在專案根目錄：

```yaml
services:
  - type: web
    name: hualienb2c-backend
    env: python
    region: singapore
    plan: free
    branch: main
    rootDir: backend
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn app.main:app --host 0.0.0.0 --port $PORT
    healthCheckPath: /health
    envVars:
      - key: DATABASE_URL
        sync: false
      - key: SECRET_KEY
        sync: false
      - key: CORS_ORIGINS
        sync: false
      - key: DEBUG
        value: "False"
      - key: ENVIRONMENT
        value: "production"
      - key: PYTHON_VERSION
        value: "3.11.0"
```

### 步驟 2：部署到 Render

1. 登入 [Render Dashboard](https://render.com)
2. 點擊 "New +" → "Blueprint"
3. 連接 GitHub 倉庫
4. Render 會自動讀取 `render.yaml`
5. 設定環境變數
6. 點擊 "Create Services"

## 📊 完整部署檢查清單

### Supabase 設定

- [ ] 建立 Supabase 專案
- [ ] 啟用 PostGIS 擴展
- [ ] 獲取資料庫連接字串
- [ ] 執行資料庫遷移

### 後端部署（Railway/Render）

- [ ] 設定環境變數（DATABASE_URL, SECRET_KEY, CORS_ORIGINS）
- [ ] 部署後端服務
- [ ] 執行資料庫初始化
- [ ] 測試 API 端點（/health, /docs）
- [ ] 獲取後端 URL

### 前端部署（Vercel）

- [ ] 設定 VITE_API_BASE_URL 環境變數
- [ ] 部署前端
- [ ] 測試前端訪問
- [ ] 配置自訂網域（可選）

### 安全性設定

- [ ] 更改所有測試帳號密碼
- [ ] 生成新的 SECRET_KEY
- [ ] 設定正確的 CORS_ORIGINS
- [ ] 啟用 HTTPS（自動）
- [ ] 檢查環境變數未外洩

## 🔧 環境變數總覽

### 後端環境變數（Railway/Render）

```bash
# 必需
DATABASE_URL=postgresql://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:6543/postgres?pgbouncer=true
SECRET_KEY=your-secret-key-min-32-characters-long
CORS_ORIGINS=https://your-app.vercel.app,https://your-custom-domain.com

# 可選
DEBUG=False
ENVIRONMENT=production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
APP_NAME=花蓮商家網 API
APP_VERSION=1.0.0
```

### 前端環境變數（Vercel）

```bash
# API 地址
VITE_API_BASE_URL=https://your-backend-url.railway.app/api/v1
```

## 📱 測試部署

### 測試後端 API

```bash
# 健康檢查
curl https://your-backend-url.railway.app/health

# API 文檔
open https://your-backend-url.railway.app/docs

# 測試登入
curl -X POST https://your-backend-url.railway.app/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin@hualien.com", "password": "admin123"}'
```

### 測試前端

1. 訪問 Vercel 提供的 URL
2. 測試登入功能
3. 測試商家列表
4. 檢查瀏覽器控制台是否有 CORS 錯誤

## 💰 成本估算

| 服務         | 免費額度      | 限制              | 升級方案 |
| ------------ | ------------- | ----------------- | -------- |
| **Vercel**   | 100GB 帶寬/月 | 商業專案需 Pro    | $20/月   |
| **Railway**  | $5 額度/月    | ~500 小時運行時間 | $5/月起  |
| **Render**   | 750 小時/月   | 服務自動休眠      | $7/月起  |
| **Supabase** | 500MB 資料庫  | 2GB 帶寬/月       | $25/月   |

**總成本：完全免費起步！**

## 🚨 常見問題

### Q: Vercel 能直接運行 FastAPI 嗎？

A: 不推薦。Vercel Serverless Functions 有執行時間限制（10-60 秒），不適合複雜的 API。

### Q: CORS 錯誤怎麼解決？

A: 確保後端 `CORS_ORIGINS` 環境變數包含前端的 Vercel URL。

### Q: Railway 免費額度夠用嗎？

A: 對於開發測試和小型專案完全足夠。$5/月 ≈ 500 小時運行時間。

### Q: 如何更新部署？

A:

- **Vercel**: 推送到 GitHub main 分支自動部署
- **Railway**: 推送到 GitHub 自動部署
- **Render**: 推送到 GitHub 自動部署

### Q: 資料庫遷移失敗？

A: 檢查：

1. DATABASE_URL 是否正確
2. Supabase 是否啟用 PostGIS
3. Railway/Render 的日誌中的錯誤訊息

## 📚 相關文檔

- [Vercel 文檔](https://vercel.com/docs)
- [Railway 文檔](https://docs.railway.app)
- [Render 文檔](https://render.com/docs)
- [Supabase 設定指南](SUPABASE_SETUP.md)
- [專案安全指南](SECURITY.md)

## 🎉 部署成功後的 URL 結構

```
前端: https://hualienb2c.vercel.app
後端: https://hualienb2c-backend.up.railway.app
API 文檔: https://hualienb2c-backend.up.railway.app/docs
資料庫: db.xxx.supabase.co
```

## 🔄 持續部署（CI/CD）

所有平台都支援 Git 自動部署：

```bash
# 開發流程
git add .
git commit -m "feat: add new feature"
git push origin main

# Vercel、Railway、Render 會自動：
# 1. 檢測到推送
# 2. 運行構建
# 3. 執行測試（如果有）
# 4. 自動部署
# 5. 發送通知
```

## 🎯 下一步

1. 完成 Supabase 設定（見 [SUPABASE_SETUP.md](SUPABASE_SETUP.md)）
2. 部署後端到 Railway 或 Render
3. 部署前端到 Vercel
4. 測試所有功能
5. 設定自訂網域
6. 監控應用效能

需要協助嗎？隨時詢問！🚀
