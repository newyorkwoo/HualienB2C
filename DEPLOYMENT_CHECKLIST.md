# 🚀 部署檢查清單

## 📋 部署前準備

### 1️⃣ 後端部署（選擇一個平台）

#### Railway 部署（推薦）

- [ ] 註冊 [Railway](https://railway.app/) 帳號
- [ ] 創建新專案並連接 GitHub repository
- [ ] 設置以下環境變數：

```bash
# 必填環境變數
DATABASE_URL=postgresql://user:password@host:5432/dbname
SECRET_KEY=你的超級秘密金鑰_至少32字元
REDIS_HOST=redis.railway.internal
REDIS_PORT=6379

# CORS 配置
CORS_ORIGINS=https://你的netlify域名.netlify.app,https://你的自訂域名.com
CORS_ALLOW_PREVIEW=true

# 環境設定
ENVIRONMENT=production
DEBUG=false

# JWT 配置
TOKEN_AUDIENCE=你的域名.com
TOKEN_ISSUER=你的域名.com
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
```

- [ ] 添加 PostgreSQL 服務
- [ ] 添加 Redis 服務
- [ ] 部署後端應用
- [ ] 記錄後端 API URL：`https://你的專案.railway.app`

#### Render 部署

- [ ] 註冊 [Render](https://render.com/) 帳號
- [ ] 創建 Web Service (Backend)
- [ ] 設置環境變數（同上）
- [ ] 創建 PostgreSQL 資料庫
- [ ] 創建 Redis 實例
- [ ] 部署並記錄 API URL

#### Fly.io 部署

- [ ] 安裝 Fly CLI: `curl -L https://fly.io/install.sh | sh`
- [ ] 註冊並登錄: `fly auth login`
- [ ] 在 `backend/` 目錄創建 `fly.toml`
- [ ] 創建 PostgreSQL: `fly postgres create`
- [ ] 創建 Redis: `fly redis create`
- [ ] 設置環境變數: `fly secrets set SECRET_KEY=...`
- [ ] 部署: `fly deploy`

---

### 2️⃣ 前端部署到 Netlify

#### 準備工作

- [ ] 確認 `netlify.toml` 已創建
- [ ] 確認 `frontend/public/_headers` 已創建
- [ ] 確認 `frontend/public/_redirects` 已創建
- [ ] 更新 `.env.production` 中的後端 API URL

```bash
# frontend/.env.production
VITE_API_BASE_URL=https://你的後端API.railway.app/api/v1
```

#### Netlify 部署步驟

1. [ ] 註冊 [Netlify](https://www.netlify.com/) 帳號
2. [ ] 點擊 "Add new site" → "Import an existing project"
3. [ ] 連接 GitHub repository
4. [ ] 配置構建設置：

   - Build command: `cd frontend && npm run build`
   - Publish directory: `frontend/dist`
   - Node version: `18`

5. [ ] 設置環境變數（在 Site settings → Environment variables）：

```bash
VITE_API_BASE_URL=https://你的後端API.railway.app/api/v1
VITE_GOOGLE_MAPS_API_KEY=你的_Google_Maps_金鑰
VITE_APP_ENV=production
```

6. [ ] 部署網站
7. [ ] 記錄 Netlify URL：`https://你的站點.netlify.app`

#### 自訂域名（可選）

- [ ] 在 Netlify: Domain settings → Add custom domain
- [ ] 在域名註冊商添加 DNS 記錄：
  - `A` Record: `@` → `75.2.60.5`
  - `CNAME` Record: `www` → `你的站點.netlify.app`
- [ ] 啟用 "Force HTTPS"

---

### 3️⃣ 更新後端 CORS 配置

回到後端平台，更新環境變數：

```bash
# 添加 Netlify 域名到 CORS
CORS_ORIGINS=https://你的站點.netlify.app,https://你的域名.com
```

重新部署後端應用。

---

## 🔒 安全配置檢查

### 後端安全

- [ ] `SECRET_KEY` 使用強隨機金鑰（32+ 字元）
- [ ] `DEBUG=false` 在生產環境
- [ ] `ENVIRONMENT=production`
- [ ] CORS 只允許前端域名
- [ ] JWT Token 過期時間合理（15-30 分鐘）
- [ ] 資料庫密碼強度足夠
- [ ] Redis 密碼已設置（如適用）

### 前端安全

- [ ] 環境變數不包含敏感資訊
- [ ] CSP Headers 已配置
- [ ] HTTPS 強制重定向已啟用
- [ ] 安全 Headers 已添加（查看 `_headers`）

---

## 🧪 部署後測試

### 功能測試

- [ ] 訪問前端 URL，確認頁面正常載入
- [ ] 測試註冊新用戶
- [ ] 測試登入功能
- [ ] 測試瀏覽商家列表
- [ ] 測試查看商品詳情
- [ ] 測試購物車功能
- [ ] 測試下單流程
- [ ] 測試圖片加載

### API 測試

```bash
# 測試健康檢查
curl https://你的後端API.railway.app/health

# 測試獲取商家列表
curl https://你的後端API.railway.app/api/v1/merchants

# 測試 CORS
curl -H "Origin: https://你的站點.netlify.app" \
     -H "Access-Control-Request-Method: GET" \
     -X OPTIONS \
     https://你的後端API.railway.app/api/v1/merchants
```

### 安全測試

- [ ] 訪問 [Mozilla Observatory](https://observatory.mozilla.org/)
- [ ] 輸入您的域名並掃描
- [ ] 訪問 [Security Headers](https://securityheaders.com/)
- [ ] 檢查安全評分
- [ ] 訪問 [SSL Labs](https://www.ssllabs.com/ssltest/)
- [ ] 檢查 SSL 配置（A+ 評級）

### 性能測試

- [ ] 使用 [PageSpeed Insights](https://pagespeed.web.dev/)
- [ ] 檢查 Core Web Vitals
- [ ] 使用 [GTmetrix](https://gtmetrix.com/)
- [ ] 檢查載入速度

---

## 📊 監控設置

### Netlify Analytics（可選）

- [ ] 在 Netlify Dashboard 啟用 Analytics
- [ ] 監控訪問量和性能

### 錯誤追蹤（推薦）

- [ ] 註冊 [Sentry](https://sentry.io/)
- [ ] 在前端安裝 Sentry SDK：

```bash
npm install @sentry/vue
```

- [ ] 在後端安裝 Sentry SDK：

```bash
pip install sentry-sdk[fastapi]
```

- [ ] 配置 Sentry DSN

### 日誌監控

- [ ] Railway/Render 自帶日誌查看
- [ ] 設置錯誤警報通知

---

## 🔄 CI/CD 設置（可選）

### GitHub Actions

創建 `.github/workflows/deploy.yml`：

```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Railway
        uses: bervProject/railway-deploy@main
        with:
          railway_token: ${{ secrets.RAILWAY_TOKEN }}
          service: backend

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Netlify
        uses: netlify/actions/cli@master
        with:
          args: deploy --prod
        env:
          NETLIFY_SITE_ID: ${{ secrets.NETLIFY_SITE_ID }}
          NETLIFY_AUTH_TOKEN: ${{ secrets.NETLIFY_AUTH_TOKEN }}
```

---

## 🆘 故障排除

### 常見問題

#### 1. CORS 錯誤

```
Access to XMLHttpRequest at 'https://api...' from origin 'https://...' has been blocked by CORS policy
```

**解決方案：**

- 檢查後端 `CORS_ORIGINS` 環境變數
- 確認包含前端域名
- 重新部署後端

#### 2. API 請求失敗 (404)

**解決方案：**

- 檢查前端 `.env.production` 中的 `VITE_API_BASE_URL`
- 確認後端已成功部署
- 檢查 API 路徑是否正確

#### 3. 圖片無法載入

**解決方案：**

- 檢查 CSP Headers 中的 `img-src`
- 確認允許 `https:` 和 `blob:`

#### 4. 路由 404（重新整理頁面）

**解決方案：**

- 確認 `frontend/public/_redirects` 存在
- 內容：`/*    /index.html   200`

#### 5. 環境變數未生效

**解決方案：**

- Netlify: 在 Site settings → Environment variables 設置
- 重新觸發部署
- 確認變數名稱有 `VITE_` 前綴

---

## ✅ 部署完成！

恭喜！您的應用已成功部署到生產環境。

### 最終檢查

- [ ] 前端可以正常訪問
- [ ] 後端 API 正常響應
- [ ] 所有功能測試通過
- [ ] 安全評分良好
- [ ] 性能指標達標
- [ ] 監控和警報已設置

### 後續維護

- 定期更新依賴套件
- 監控錯誤日誌
- 備份資料庫
- 定期安全審計
- 性能優化

---

**需要幫助？** 查看以下資源：

- [Netlify 文檔](https://docs.netlify.com/)
- [Railway 文檔](https://docs.railway.app/)
- [FastAPI 文檔](https://fastapi.tiangolo.com/)
- [NETLIFY_SECURITY_GUIDE.md](./NETLIFY_SECURITY_GUIDE.md)

**最後更新：** 2026-01-01
