# Netlify 部署安全指南

## 目錄

1. [部署架構](#部署架構)
2. [環境變數安全](#環境變數安全)
3. [HTTPS/SSL 配置](#httpsssl-配置)
4. [CORS 安全配置](#cors-安全配置)
5. [API 安全加固](#api-安全加固)
6. [前端安全防護](#前端安全防護)
7. [Rate Limiting](#rate-limiting)
8. [安全 Headers](#安全-headers)
9. [部署檢查清單](#部署檢查清單)

---

## 部署架構

### 推薦架構

```
┌─────────────────┐
│   Netlify       │
│   (Frontend)    │ ← HTTPS only
│   Vue 3 SPA     │
└────────┬────────┘
         │ HTTPS API calls
         ↓
┌─────────────────┐
│   Backend API   │
│   (FastAPI)     │
│   部署在:       │
│   - Railway     │
│   - Render      │
│   - Fly.io      │
└─────────────────┘
```

⚠️ **重要：** Netlify 只部署前端（靜態網站），後端需要部署到支持 Python 的平台。

---

## 環境變數安全

### 1. Netlify 環境變數設置

在 Netlify Dashboard 設置環境變數（**不要**寫在代碼中）：

```bash
# 在 Netlify UI: Site settings → Environment variables

VITE_API_BASE_URL=https://your-backend-api.com/api/v1
VITE_GOOGLE_MAPS_API_KEY=your_maps_key_here
```

### 2. 前端環境變數配置

創建 `.env.production` 文件：

```env
# .env.production - Netlify 部署用
VITE_API_BASE_URL=https://your-backend-api.com/api/v1
VITE_GOOGLE_MAPS_API_KEY=your_key_here
```

### 3. 環境變數使用

```javascript
// ✅ 正確：使用環境變數
const API_URL = import.meta.env.VITE_API_BASE_URL;

// ❌ 錯誤：硬編碼 API URL
const API_URL = "https://my-backend.com/api";
```

### 4. 敏感資訊保護

```javascript
// .env.production
VITE_API_BASE_URL=https://api.yourdomain.com/api/v1

// ⚠️ 不要暴露後端敏感配置
# ❌ 錯誤 - 不要在前端環境變數中包含：
# VITE_DATABASE_URL=...
# VITE_SECRET_KEY=...
# VITE_JWT_SECRET=...
```

---

## HTTPS/SSL 配置

### 1. Netlify 自動 SSL

Netlify 自動提供免費 SSL 證書：

1. 在 Netlify Dashboard → Domain settings
2. 啟用 "Force HTTPS"
3. 自動獲取 Let's Encrypt 證書

### 2. 自定義域名

```bash
# 添加自定義域名
yourdomain.com → Netlify site

# DNS 配置（在域名註冊商）
A Record: @ → 75.2.60.5
CNAME: www → your-site.netlify.app
```

### 3. 強制 HTTPS 重定向

創建 `public/_redirects` 文件：

```
# 強制 HTTPS
http://* https://:splat 301!

# SPA 路由支持
/*    /index.html   200
```

---

## CORS 安全配置

### 1. 後端 CORS 設定

更新 `backend/app/core/config.py`：

```python
class Settings(BaseSettings):
    # CORS - 生產環境配置
    CORS_ORIGINS: str = "https://yourdomain.com,https://www.yourdomain.com"

    # 可選：允許 Netlify 預覽部署
    CORS_ALLOW_PREVIEW: bool = True
```

### 2. 後端 main.py CORS 配置

更新 `backend/app/main.py`：

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI()

# 動態 CORS 配置
allowed_origins = settings.cors_origins_list

# 生產環境添加 Netlify 預覽域名支持
if settings.CORS_ALLOW_PREVIEW:
    allowed_origins.append("https://*.netlify.app")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
    max_age=3600,
)
```

### 3. Netlify CORS 代理（可選）

創建 `netlify.toml`：

```toml
[[redirects]]
  from = "/api/*"
  to = "https://your-backend-api.com/api/:splat"
  status = 200
  force = true
  headers = {X-From = "Netlify"}
```

---

## API 安全加固

### 1. JWT Token 安全

**後端配置：**

```python
# backend/app/core/config.py
class Settings(BaseSettings):
    SECRET_KEY: str  # 使用強隨機密鑰
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15  # 縮短過期時間
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # 新增：Token 安全選項
    TOKEN_AUDIENCE: str = "yourdomain.com"
    TOKEN_ISSUER: str = "yourdomain.com"
```

**生成強密鑰：**

```bash
# 生成安全的 SECRET_KEY
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

**前端 Token 存儲：**

```javascript
// ✅ 推薦：使用 httpOnly Cookie（需後端配合）
// 或使用 sessionStorage（相對安全）
sessionStorage.setItem("token", token);

// ⚠️ 避免：localStorage（XSS 風險）
// localStorage.setItem('token', token)
```

### 2. API Rate Limiting

安裝依賴：

```bash
pip install slowapi
```

**後端配置：**

```python
# backend/app/main.py
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# 應用到路由
@app.get("/api/v1/products")
@limiter.limit("100/minute")
async def get_products():
    pass
```

### 3. API Key 驗證（可選）

```python
# backend/app/core/dependencies.py
from fastapi import Header, HTTPException

async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != settings.API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return x_api_key

# 使用
@app.get("/api/v1/protected")
async def protected_route(api_key: str = Depends(verify_api_key)):
    pass
```

---

## 前端安全防護

### 1. Content Security Policy (CSP)

創建 `public/_headers` 文件：

```
/*
  # 基本安全 Headers
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  X-XSS-Protection: 1; mode=block
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(self), microphone=(), camera=()

  # Content Security Policy
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval' https://maps.googleapis.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; img-src 'self' data: https: blob:; font-src 'self' https://fonts.gstatic.com; connect-src 'self' https://your-backend-api.com; frame-ancestors 'none';
```

### 2. XSS 防護

**輸入驗證：**

```javascript
// utils/security.js
export function sanitizeInput(input) {
  const div = document.createElement("div");
  div.textContent = input;
  return div.innerHTML;
}

// 使用
const safeInput = sanitizeInput(userInput);
```

**Vue 自動轉義：**

```vue
<!-- ✅ 自動轉義，安全 -->
<div>{{ userContent }}</div>

<!-- ❌ 不安全，避免使用 -->
<div v-html="userContent"></div>
```

### 3. CSRF 防護

```javascript
// services/api.js
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  withCredentials: true, // 發送 cookies
  headers: {
    "X-Requested-With": "XMLHttpRequest",
  },
});

// 添加 CSRF token
api.interceptors.request.use((config) => {
  const csrfToken = getCookie("csrf_token");
  if (csrfToken) {
    config.headers["X-CSRF-Token"] = csrfToken;
  }
  return config;
});
```

### 4. 密碼安全

```javascript
// 前端驗證
function validatePassword(password) {
  const minLength = 8;
  const hasUpper = /[A-Z]/.test(password);
  const hasLower = /[a-z]/.test(password);
  const hasNumber = /[0-9]/.test(password);
  const hasSpecial = /[!@#$%^&*]/.test(password);

  return (
    password.length >= minLength &&
    hasUpper &&
    hasLower &&
    hasNumber &&
    hasSpecial
  );
}
```

---

## Rate Limiting

### Netlify 層級（netlify.toml）

```toml
# netlify.toml
[[plugins]]
  package = "@netlify/plugin-sitemap"

[build]
  command = "npm run build"
  publish = "dist"

# 防止 DDoS
[[headers]]
  for = "/api/*"
  [headers.values]
    X-Rate-Limit = "100 per minute"
```

### 後端 Rate Limiting

```python
# requirements.txt
slowapi==0.1.9

# backend/app/main.py
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

# 全局限制
@limiter.limit("100/minute")
@app.get("/api/v1/merchants")
async def get_merchants():
    pass

# 敏感端點更嚴格限制
@limiter.limit("5/minute")
@app.post("/api/v1/auth/login")
async def login():
    pass
```

---

## 安全 Headers

### 1. Netlify Headers 配置

`public/_headers`：

```
# 所有路徑
/*
  # 防止點擊劫持
  X-Frame-Options: DENY

  # 防止 MIME 類型嗅探
  X-Content-Type-Options: nosniff

  # 啟用 XSS 過濾器
  X-XSS-Protection: 1; mode=block

  # Referrer 政策
  Referrer-Policy: strict-origin-when-cross-origin

  # 權限政策
  Permissions-Policy: geolocation=(self), microphone=(), camera=(), payment=()

  # HSTS (強制 HTTPS)
  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload

# API 代理路徑（如果使用）
/api/*
  Access-Control-Allow-Origin: https://yourdomain.com
  Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS
  Access-Control-Allow-Headers: Authorization, Content-Type
```

### 2. 後端 Security Headers

```python
# backend/app/main.py
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.sessions import SessionMiddleware

# 只允許特定域名
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["yourdomain.com", "*.yourdomain.com", "your-backend-api.com"]
)

# Session 安全
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SECRET_KEY,
    session_cookie="session",
    max_age=1800,  # 30 分鐘
    same_site="lax",
    https_only=True  # 生產環境必須
)

# 添加安全 headers
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

---

## 部署檢查清單

### 部署前檢查

- [ ] **環境變數**

  - [ ] 所有敏感資訊都在環境變數中
  - [ ] `.env` 文件已加入 `.gitignore`
  - [ ] Netlify 環境變數已設置

- [ ] **HTTPS/SSL**

  - [ ] 強制 HTTPS 重定向已啟用
  - [ ] SSL 證書自動續期已配置
  - [ ] 自定義域名已配置（如適用）

- [ ] **CORS**

  - [ ] 生產域名已加入 CORS 白名單
  - [ ] 測試 API 跨域請求
  - [ ] 移除開發環境域名

- [ ] **認證安全**

  - [ ] JWT secret 使用強隨機密鑰
  - [ ] Token 過期時間合理（15-30 分鐘）
  - [ ] Refresh token 機制已實現

- [ ] **API 安全**

  - [ ] Rate limiting 已啟用
  - [ ] 敏感端點有額外保護
  - [ ] API 錯誤訊息不洩露敏感資訊

- [ ] **前端安全**

  - [ ] CSP headers 已配置
  - [ ] XSS 防護已實施
  - [ ] 用戶輸入已驗證和清理

- [ ] **監控**
  - [ ] 錯誤追蹤已設置（如 Sentry）
  - [ ] 日誌記錄已配置
  - [ ] 性能監控已啟用

### Netlify 特定配置

創建 `netlify.toml`：

```toml
[build]
  command = "npm run build"
  publish = "dist"

[build.environment]
  NODE_VERSION = "18"

# 重定向規則
[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200

# 強制 HTTPS
[[redirects]]
  from = "http://*"
  to = "https://:splat"
  status = 301
  force = true

# Headers
[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "DENY"
    X-Content-Type-Options = "nosniff"
    X-XSS-Protection = "1; mode=block"
    Referrer-Policy = "strict-origin-when-cross-origin"
    Strict-Transport-Security = "max-age=31536000; includeSubDomains"

# Cache 控制
[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
```

---

## 安全測試工具

### 1. 線上安全掃描

- [Mozilla Observatory](https://observatory.mozilla.org/)
- [Security Headers](https://securityheaders.com/)
- [SSL Labs](https://www.ssllabs.com/ssltest/)

### 2. 本地測試

```bash
# 測試 CORS
curl -H "Origin: https://yourdomain.com" \
     -H "Access-Control-Request-Method: POST" \
     -X OPTIONS \
     https://your-api.com/api/v1/products

# 測試 Rate Limiting
for i in {1..150}; do
  curl https://your-api.com/api/v1/products
done
```

### 3. 安全審計

```bash
# 前端依賴安全掃描
npm audit

# 後端依賴安全掃描
pip install safety
safety check
```

---

## 緊急響應計劃

### 如果發現安全漏洞

1. **立即行動**

   ```bash
   # 禁用受影響的功能
   # 在 Netlify: Site settings → Build & deploy → Stop builds
   ```

2. **修復漏洞**

   - 更新依賴
   - 修補代碼
   - 重新測試

3. **重新部署**

   ```bash
   git add .
   git commit -m "Security patch: [描述]"
   git push origin main
   ```

4. **通知用戶**（如適用）
   - 要求重新登錄
   - 重置受影響的 token

---

## 推薦資源

### 文檔

- [Netlify Security](https://docs.netlify.com/security/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)

### 工具

- [Let's Encrypt](https://letsencrypt.org/)
- [Cloudflare](https://www.cloudflare.com/)（額外 DDoS 防護）
- [Sentry](https://sentry.io/)（錯誤監控）

---

## 總結

### 核心安全原則

1. **最小權限原則**：只授予必要的權限
2. **縱深防禦**：多層安全防護
3. **假設違規**：設計時假設系統會被攻擊
4. **定期更新**：保持依賴和系統最新
5. **監控警報**：及時發現異常

### 關鍵配置文件

```
HualienB2C/
├── netlify.toml              # Netlify 配置
├── public/
│   ├── _redirects           # 重定向規則
│   └── _headers             # 安全 headers
├── .env.production          # 生產環境變數
└── backend/
    ├── app/
    │   ├── core/
    │   │   └── config.py    # 安全配置
    │   └── main.py          # CORS & 中間件
    └── requirements.txt     # 安全依賴
```

---

**最後更新**：2026-01-01  
**適用版本**：Netlify + FastAPI 部署

⚠️ **重要**：定期檢查並更新此文檔，安全是持續的過程！
