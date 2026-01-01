# 安全指南

## 環境變數配置

### 後端環境變數

在部署到生產環境前，請確保設置以下環境變數：

```bash
# 資料庫配置
DATABASE_URL=postgresql://username:password@host:port/database

# JWT 配置 - 請使用強密碼！
SECRET_KEY=your_super_secret_key_minimum_32_characters_long
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS 設定
CORS_ORIGINS=https://your-domain.com

# 應用程式設定
DEBUG=False
ENVIRONMENT=production

# Google Maps API Key（如需要）
GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

### 生成安全的 SECRET_KEY

使用以下 Python 命令生成安全的密鑰：

```python
import secrets
print(secrets.token_urlsafe(32))
```

或使用 OpenSSL：

```bash
openssl rand -hex 32
```

## 安全檢查清單

### 部署前檢查

- [ ] 確保 `.env` 文件已加入 `.gitignore`
- [ ] 更換所有預設密碼和密鑰
- [ ] 設置 `DEBUG=False` 在生產環境
- [ ] 配置正確的 CORS 來源
- [ ] 檢查所有敏感資訊是否從代碼中移除
- [ ] 確保資料庫使用強密碼
- [ ] 啟用 HTTPS
- [ ] 設置適當的速率限制

### 資料庫安全

- 使用強密碼（至少 16 個字符，包含大小寫字母、數字和特殊字符）
- 限制資料庫訪問僅限於應用伺服器
- 定期備份資料庫
- 使用參數化查詢防止 SQL 注入（已在 SQLAlchemy 中實現）

### API 安全

- 所有敏感操作需要身份驗證
- 使用 JWT token 進行授權
- 實施速率限制防止濫用
- 輸入驗證使用 Pydantic schemas
- 設置適當的 CORS 策略

### 前端安全

- 不要在前端代碼中硬編碼任何密碼或密鑰
- 使用 HTTPS
- 實施 XSS 防護（Vue 3 預設已防護）
- 驗證所有用戶輸入
- 安全存儲 JWT token（使用 localStorage 或 sessionStorage）

## 測試帳號

以下測試帳號僅供開發環境使用，**生產環境必須移除或更改密碼**：

### 商家帳號

- 曾記麻糬：zengji@example.com
- 七星潭海景民宿：qixingtan@example.com
- 太魯閣晶英酒店：silksplace@example.com
- 東大門夜市：dongdamen@example.com

### 一般用戶

- wang@example.com
- zhang@example.com

### 管理員

- admin@example.com
- superadmin@example.com

**重要：所有測試帳號的預設密碼都必須在生產環境中更改！**

## 報告安全問題

如果您發現安全漏洞，請不要公開發布。請發送郵件至：[您的郵箱]

## 更新日誌

- 2026-01-01: 初始安全指南創建
- 移除前端密碼顯示功能
- 添加環境變數配置指南
