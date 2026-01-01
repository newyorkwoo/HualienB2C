# 🐳 Docker 本地部署指南

## 快速部署

### 一鍵部署（推薦）

```bash
./deploy-local.sh
```

這個腳本會自動完成以下步驟：
1. ✅ 檢查 Docker 環境
2. ✅ 清理舊容器
3. ✅ 構建 Docker 鏡像
4. ✅ 啟動所有服務
5. ✅ 執行資料庫遷移
6. ✅ 顯示訪問地址

---

## 手動部署步驟

### 1. 前置要求

確保已安裝：
- **Docker**: 20.10 或更高
- **Docker Compose**: 2.0 或更高

檢查版本：
```bash
docker --version
docker-compose --version
```

### 2. 構建並啟動服務

```bash
# 構建鏡像
docker-compose build

# 啟動所有服務
docker-compose up -d
```

### 3. 執行資料庫遷移

```bash
# 創建遷移（首次部署）
docker-compose exec backend alembic revision --autogenerate -m "Initial migration"

# 執行遷移
docker-compose exec backend alembic upgrade head
```

### 4. 驗證部署

訪問以下地址確認服務正常：

- **前端**: http://localhost:5173
- **後端 API**: http://localhost:8000
- **API 文檔**: http://localhost:8000/api/docs

---

## 服務說明

### 包含的服務

| 服務 | 容器名稱 | 端口 | 說明 |
|------|---------|------|------|
| PostgreSQL | hualien_postgres | 5432 | 資料庫（含 PostGIS） |
| Redis | hualien_redis | 6379 | 快取服務 |
| Backend | hualien_backend | 8000 | FastAPI 後端 |
| Frontend | hualien_frontend | 5173 | Vue 3 前端 |
| pgAdmin | hualien_pgadmin | 5050 | 資料庫管理（可選） |

### 啟動 pgAdmin（可選）

```bash
docker-compose --profile tools up -d pgadmin
```

訪問 http://localhost:5050
- Email: admin@hualien.com
- Password: admin123

---

## 常用命令

### 查看服務狀態

```bash
# 查看所有服務
docker-compose ps

# 查看服務日誌
docker-compose logs -f

# 查看特定服務日誌
docker-compose logs -f backend
docker-compose logs -f frontend
```

### 重啟服務

```bash
# 重啟所有服務
docker-compose restart

# 重啟特定服務
docker-compose restart backend
docker-compose restart frontend
```

### 停止服務

```bash
# 停止所有服務
docker-compose stop

# 停止特定服務
docker-compose stop backend
```

### 完全移除

```bash
# 停止並移除容器（保留數據）
docker-compose down

# 停止並移除容器和數據卷
docker-compose down -v
```

---

## 進入容器

### 進入後端容器

```bash
docker-compose exec backend bash
```

在容器內可以執行：
```bash
# 查看 Python 版本
python --version

# 執行資料庫遷移
alembic upgrade head

# 查看日誌
tail -f /var/log/app.log
```

### 進入資料庫容器

```bash
docker-compose exec postgres psql -U hualien_user -d hualien_b2c
```

在資料庫內可以執行：
```sql
-- 查看所有表
\dt

-- 查看用戶
SELECT * FROM users LIMIT 5;

-- 查看商家
SELECT * FROM merchants LIMIT 5;
```

---

## 資料庫管理

### 備份資料庫

```bash
# 備份到文件
docker-compose exec postgres pg_dump -U hualien_user hualien_b2c > backup.sql

# 備份到容器內
docker-compose exec postgres pg_dump -U hualien_user hualien_b2c > /tmp/backup.sql
```

### 恢復資料庫

```bash
# 從文件恢復
docker-compose exec -T postgres psql -U hualien_user hualien_b2c < backup.sql
```

### 重置資料庫

```bash
# 方法 1: 使用 Alembic
docker-compose exec backend alembic downgrade base
docker-compose exec backend alembic upgrade head

# 方法 2: 刪除並重建
docker-compose down -v
docker-compose up -d
docker-compose exec backend alembic upgrade head
```

---

## 環境變數

### 後端環境變數

在 `docker-compose.yml` 中配置：

```yaml
environment:
  - DATABASE_URL=postgresql://hualien_user:hualien_password@postgres:5432/hualien_b2c
  - SECRET_KEY=dev_secret_key_change_in_production_123456789
  - DEBUG=True
  - CORS_ORIGINS=http://localhost:5173,http://localhost:3000
  - REDIS_HOST=redis
  - REDIS_PORT=6379
  - REDIS_DB=0
```

### 前端環境變數

```yaml
environment:
  - VITE_API_BASE_URL=http://localhost:8000/api/v1
  - VITE_APP_NAME=花蓮商家網
```

---

## 故障排除

### 問題 1: 端口被佔用

**錯誤訊息**: `Bind for 0.0.0.0:5432 failed: port is already allocated`

**解決方案**:
```bash
# 查看佔用端口的進程
lsof -i :5432

# 停止佔用端口的服務
# 或修改 docker-compose.yml 中的端口映射
```

### 問題 2: 資料庫連接失敗

**錯誤訊息**: `could not connect to server`

**解決方案**:
```bash
# 檢查 PostgreSQL 是否運行
docker-compose ps postgres

# 查看 PostgreSQL 日誌
docker-compose logs postgres

# 重啟 PostgreSQL
docker-compose restart postgres
```

### 問題 3: 前端無法連接後端

**錯誤訊息**: `Network Error` 或 `CORS Error`

**解決方案**:
1. 檢查後端是否運行：`docker-compose ps backend`
2. 檢查 CORS 配置：確認 `CORS_ORIGINS` 包含前端地址
3. 檢查 API Base URL：確認前端環境變數正確

### 問題 4: 鏡像構建失敗

**解決方案**:
```bash
# 清理 Docker 緩存
docker system prune -a

# 重新構建（不使用緩存）
docker-compose build --no-cache
```

### 問題 5: 容器內存不足

**解決方案**:
```bash
# 增加 Docker 內存限制（Docker Desktop）
# 設置 -> Resources -> Memory -> 增加到 4GB 或更多

# 或在 docker-compose.yml 中限制單個服務內存
services:
  backend:
    mem_limit: 1g
```

---

## 性能優化

### 1. 使用 Docker 卷而非綁定掛載

生產環境建議使用命名卷：

```yaml
volumes:
  - backend_code:/app  # 而非 ./backend:/app
```

### 2. 多階段構建

優化 Dockerfile 使用多階段構建減小鏡像大小。

### 3. 健康檢查

所有服務都配置了健康檢查，確保服務就緒後才啟動依賴服務。

### 4. 資源限制

為每個服務設置資源限制：

```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M
```

---

## 監控和日誌

### 查看實時日誌

```bash
# 所有服務
docker-compose logs -f

# 特定服務
docker-compose logs -f backend

# 最近 100 行
docker-compose logs --tail=100 backend
```

### 查看容器資源使用

```bash
# 實時監控
docker stats

# 查看特定容器
docker stats hualien_backend
```

---

## 開發模式 vs 生產模式

### 當前配置（開發模式）

- ✅ 代碼熱重載
- ✅ Debug 模式開啟
- ✅ 詳細日誌輸出
- ✅ 源碼掛載到容器

### 生產模式建議

1. **關閉 Debug**
   ```yaml
   - DEBUG=False
   ```

2. **使用生產級 WSGI 服務器**
   ```yaml
   command: gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

3. **構建前端靜態文件**
   ```bash
   cd frontend
   npm run build
   ```

4. **使用 Nginx 反向代理**
   添加 Nginx 服務處理靜態文件和反向代理。

---

## 安全建議

### 1. 更改默認密碼

```yaml
environment:
  - POSTGRES_PASSWORD=your_secure_password
  - SECRET_KEY=your_secure_secret_key
```

### 2. 使用環境變數文件

創建 `.env` 文件：
```bash
POSTGRES_PASSWORD=secure_password
SECRET_KEY=secure_secret_key
```

在 `docker-compose.yml` 中引用：
```yaml
env_file:
  - .env
```

### 3. 限制網絡訪問

只暴露必要的端口，其他服務使用內部網絡。

---

## 下一步

部署完成後，您可以：

1. ✅ 訪問前端應用測試功能
2. ✅ 使用 API 文檔測試接口
3. ✅ 創建測試數據
4. ✅ 進行壓力測試
5. ✅ 準備生產環境部署

---

## 相關文檔

- [快速開始](QUICK_START.md)
- [項目完成總結](PROJECT_COMPLETE.md)
- [高並發優化指南](HIGH_CONCURRENCY_GUIDE.md)

---

**部署指南版本**: 1.0.0  
**最後更新**: 2025-12-31  
**狀態**: ✅ 可立即使用
