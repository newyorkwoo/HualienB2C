# Vercel + Fly.io 部署指南

本專案採用 **Vercel + Fly.io** 部署架構，這是一個高效、可靠且成本低廉的方案。

## 🎯 部署架構

```
┌─────────────────────────────────────────┐
│            使用者                         │
└───────────────┬─────────────────────────┘
                │
        ┌───────┴────────┐
        │                │
┌───────▼─────┐  ┌──────▼──────┐
│   Vercel    │  │   Fly.io    │
│  (前端)     │  │   (後端)    │
│  Vue 3 +    │  │  FastAPI    │
│  Vite       │  │  Docker     │
│  全球CDN    │  │  邊緣運算   │
└─────────────┘  └──────┬──────┘
                        │
                 ┌──────▼──────┐
                 │  Supabase   │
                 │  (資料庫)    │
                 │ PostgreSQL  │
                 └─────────────┘
```

## 🌟 為什麼選擇這個組合？

| 特性            | Vercel        | Fly.io            |
| --------------- | ------------- | ----------------- |
| **專長**        | 靜態網站/前端 | 後端 API/Docker   |
| **全球部署**    | ✅ 全球 CDN   | ✅ 多區域邊緣     |
| **自動擴展**    | ✅ 自動       | ✅ 自動           |
| **Docker 支援** | ❌ 有限       | ✅ 原生支援       |
| **免費額度**    | 100GB 帶寬    | 3 VM + 160GB 帶寬 |
| **部署速度**    | ⚡️ 極快      | ⚡️ 快速          |
| **HTTPS**       | ✅ 自動       | ✅ 自動           |

## 📋 前置準備

- ✅ GitHub 帳號
- ✅ Vercel 帳號（[註冊](https://vercel.com)）
- ✅ Fly.io 帳號（[註冊](https://fly.io)）
- ✅ Supabase 帳號（[註冊](https://supabase.com)）
- ✅ 信用卡（Fly.io 需要驗證，但免費額度內不扣款）

## 🚀 部署步驟

### 第一步：設定 Supabase 資料庫

詳細步驟請參考 [SUPABASE_SETUP.md](SUPABASE_SETUP.md)

**快速版：**

```sql
-- 1. 建立 Supabase 專案
-- 2. 在 SQL Editor 執行：
CREATE EXTENSION IF NOT EXISTS postgis;

-- 3. 複製連接字串（使用連接池）
-- postgresql://postgres:[PASSWORD]@db.[REF].supabase.co:6543/postgres?pgbouncer=true
```

### 第二步：部署後端到 Fly.io

#### 1. 安裝 Fly.io CLI

**macOS:**

```bash
curl -L https://fly.io/install.sh | sh
```

**Windows (PowerShell):**

```powershell
powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
```

**Linux:**

```bash
curl -L https://fly.io/install.sh | sh
```

#### 2. 登入 Fly.io

```bash
flyctl auth login
```

#### 3. 初始化 Fly.io 應用

```bash
cd backend

# 啟動應用（會使用 fly.toml 配置）
flyctl launch --no-deploy

# 選擇選項：
# - App name: hualienb2c-backend（或自訂）
# - Region: sin (Singapore - 最接近台灣)
# - PostgreSQL: No（我們用 Supabase）
# - Redis: No
```

#### 4. 設定環境變數（機密）

```bash
# 資料庫連接
flyctl secrets set DATABASE_URL="postgresql://postgres:[PASSWORD]@db.[REF].supabase.co:6543/postgres?pgbouncer=true"

# JWT 密鑰（必須 32+ 字元）
flyctl secrets set SECRET_KEY="your-super-secret-key-min-32-characters"

# CORS（部署前端後更新）
flyctl secrets set CORS_ORIGINS="https://your-app.vercel.app"

# 查看已設定的密鑰
flyctl secrets list
```

#### 5. 部署到 Fly.io

```bash
# 首次部署
flyctl deploy

# 等待部署完成（約 2-3 分鐘）
# 部署成功後會顯示 URL，例如：
# https://hualienb2c-backend.fly.dev
```

#### 6. 執行資料庫遷移

```bash
# 方法 A：使用 SSH
flyctl ssh console
cd /app
alembic upgrade head
python init_db.py
python create_test_merchants.py
exit

# 方法 B：使用 proxy（推薦）
flyctl proxy 5432 -a hualienb2c-backend
# 在另一個終端：
cd backend
alembic upgrade head
python init_db.py
python create_test_merchants.py
```

#### 7. 驗證後端部署

```bash
# 健康檢查
curl https://hualienb2c-backend.fly.dev/health

# 查看 API 文檔
open https://hualienb2c-backend.fly.dev/docs

# 查看日誌
flyctl logs
```

### 第三步：部署前端到 Vercel

#### 1. 更新環境變數

編輯 `frontend/.env.production`：

```bash
# 使用 Fly.io 後端 URL
VITE_API_BASE_URL=https://hualienb2c-backend.fly.dev/api/v1
```

#### 2. 使用 GitHub 整合部署（推薦）

1. 登入 [Vercel Dashboard](https://vercel.com)
2. 點擊 "Add New..." → "Project"
3. 導入 GitHub 倉庫 `newyorkwoo/HualienB2C`
4. 配置專案：
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
5. 添加環境變數：
   - `VITE_API_BASE_URL`: `https://hualienb2c-backend.fly.dev/api/v1`
6. 點擊 "Deploy"

#### 3. 或使用 Vercel CLI

```bash
cd frontend

# 安裝 Vercel CLI
npm install -g vercel

# 部署
vercel

# 生產部署
vercel --prod
```

#### 4. 獲取前端 URL

部署完成後，Vercel 會提供 URL，例如：

```
https://hualienb2c.vercel.app
```

### 第四步：更新 CORS 設定

回到後端，更新 CORS 以允許前端訪問：

```bash
cd backend

# 更新 CORS（包含 Vercel URL）
flyctl secrets set CORS_ORIGINS="https://hualienb2c.vercel.app,https://your-custom-domain.com"

# 重新部署生效
flyctl deploy
```

## 🎛️ Fly.io 進階配置

### 擴展到多區域

```bash
# 列出可用區域
flyctl platform regions

# 添加區域（例如東京和香港）
flyctl scale count 2 --region sin,hkg

# 查看當前部署
flyctl status
```

### 調整資源

編輯 `backend/fly.toml`：

```toml
[[vm]]
  cpu_kind = "shared"
  cpus = 1
  memory_mb = 512  # 從 256MB 增加到 512MB
```

然後重新部署：

```bash
flyctl deploy
```

### 設定自動縮放

```bash
# 最小 0 台，最大 3 台
flyctl autoscale set min=0 max=3

# 根據流量自動啟動/停止
flyctl autoscale show
```

## 📊 監控與管理

### Fly.io 監控

```bash
# 查看即時日誌
flyctl logs

# 查看資源使用
flyctl status

# 查看歷史監控
flyctl dashboard
```

### Vercel 監控

1. 進入 Vercel Dashboard
2. 選擇專案
3. 查看：
   - Analytics（訪問統計）
   - Logs（部署日誌）
   - Deployments（部署歷史）

## 💰 成本分析

### 免費額度

| 服務         | 免費額度                                   | 價值              |
| ------------ | ------------------------------------------ | ----------------- |
| **Vercel**   | 100GB 帶寬/月                              | $20               |
| **Fly.io**   | 3 shared-cpu VM<br>160GB 帶寬<br>256MB RAM | $5-10             |
| **Supabase** | 500MB 資料庫<br>2GB 帶寬                   | $25               |
| **總計**     | -                                          | **$50-55/月價值** |

### 實際成本

**小型專案（< 1000 用戶）：**

- Vercel: $0
- Fly.io: $0
- Supabase: $0
- **總計: $0/月** 🎉

**中型專案（1000-10000 用戶）：**

- Vercel: $0-20
- Fly.io: $0-5
- Supabase: $25
- **總計: $25-50/月**

## 🔒 安全性檢查清單

- [ ] 生成強隨機 SECRET_KEY（32+ 字元）
- [ ] 更改所有測試帳號密碼
- [ ] 設定正確的 CORS_ORIGINS
- [ ] 啟用 HTTPS（自動）
- [ ] 檢查環境變數未洩漏
- [ ] 設定 Supabase RLS 規則（可選）
- [ ] 定期備份資料庫

## 🧪 測試部署

### 測試後端

```bash
# 健康檢查
curl https://hualienb2c-backend.fly.dev/health

# 測試登入
curl -X POST https://hualienb2c-backend.fly.dev/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin@hualien.com","password":"admin123"}'

# 查看 API 文檔
open https://hualienb2c-backend.fly.dev/docs
```

### 測試前端

1. 訪問 `https://hualienb2c.vercel.app`
2. 測試登入功能
3. 瀏覽商家列表
4. 檢查瀏覽器控制台無 CORS 錯誤
5. 測試購物車和訂單功能

## 🔄 持續部署（CI/CD）

### 自動部署流程

```bash
# 1. 推送代碼到 GitHub
git add .
git commit -m "feat: add new feature"
git push origin main

# 2. Vercel 自動偵測並部署前端（約 1 分鐘）
# 3. Fly.io 需手動部署或設定 GitHub Actions
```

### 設定 Fly.io 自動部署

創建 `.github/workflows/fly-deploy.yml`：

```yaml
name: Deploy to Fly.io

on:
  push:
    branches: [main]
    paths:
      - "backend/**"

jobs:
  deploy:
    name: Deploy Backend
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: superfly/flyctl-actions/setup-flyctl@master
      - run: flyctl deploy --remote-only
        working-directory: backend
        env:
          FLY_API_TOKEN: ${{ secrets.FLY_API_TOKEN }}
```

在 GitHub 設定中添加 `FLY_API_TOKEN` secret。

## 🚨 常見問題

### Q: Fly.io 會自動休眠嗎？

A: 是的，如果設定 `min_machines_running = 0`，閒置時會自動停止以節省成本。首次請求會有冷啟動（約 5-10 秒）。

### Q: 如何防止冷啟動？

A:

```toml
# 在 fly.toml 中設定
min_machines_running = 1  # 保持至少 1 台運行
```

### Q: Fly.io 部署失敗怎麼辦？

A:

```bash
# 查看詳細日誌
flyctl logs

# 檢查配置
flyctl config show

# 重新部署
flyctl deploy --verbose
```

### Q: 如何回滾部署？

A:

```bash
# 查看部署歷史
flyctl releases

# 回滾到指定版本
flyctl releases rollback <version>
```

### Q: CORS 錯誤？

A: 確保後端 `CORS_ORIGINS` 包含前端 Vercel URL，不要有尾隨斜線。

### Q: 資料庫連接失敗？

A: 檢查：

1. DATABASE_URL 是否正確
2. Supabase 是否啟用 PostGIS
3. 使用連接池端口（6543）而非直接連接（5432）

## 📚 相關資源

- [Fly.io 文檔](https://fly.io/docs/)
- [Fly.io Postgres](https://fly.io/docs/postgres/)
- [Vercel 部署指南](VERCEL_DEPLOY.md)
- [Supabase 設定指南](SUPABASE_SETUP.md)
- [專案安全指南](SECURITY.md)

## 🎯 快速命令參考

### Fly.io 常用命令

```bash
# 部署
flyctl deploy

# 查看日誌
flyctl logs

# SSH 連接
flyctl ssh console

# 查看狀態
flyctl status

# 重啟應用
flyctl apps restart

# 查看監控
flyctl dashboard

# 設定密鑰
flyctl secrets set KEY=value

# 列出密鑰
flyctl secrets list

# 擴展資源
flyctl scale count 2
flyctl scale memory 512

# 查看區域
flyctl platform regions
```

### Vercel 常用命令

```bash
# 部署
vercel

# 生產部署
vercel --prod

# 查看日誌
vercel logs

# 列出部署
vercel list

# 環境變數
vercel env add
vercel env ls
```

## 🎉 部署成功後

您的應用將運行在：

```
前端: https://hualienb2c.vercel.app
後端: https://hualienb2c-backend.fly.dev
API 文檔: https://hualienb2c-backend.fly.dev/docs
資料庫: db.xxx.supabase.co
```

**享受您的全球分佈式應用吧！** 🌍🚀

---

需要幫助？查看我們的其他指南或提交 Issue！
