# 測試帳號資料

## 商家帳號 (Merchant Accounts)

### 1. 曾記麻糬總店 (食)

- **商家名稱**: 曾記麻糬總店
- **負責人**: 曾老闆
- **Email**: `zengji@example.com`
- **密碼**: `zengji123`
- **電話**: 03-8351029
- **地址**: 花蓮市博愛街 210 號
- **分類**: 食 (餐飲美食)
- **角色**: merchant
- **狀態**: approved (已通過)

### 2. 七星潭海景民宿 (住)

- **商家名稱**: 七星潭海景民宿
- **負責人**: 林老闆
- **Email**: `qixingtan@example.com`
- **密碼**: `qixing123`
- **電話**: 03-8221234
- **地址**: 花蓮縣新城鄉七星街 79 號
- **分類**: 住 (住宿旅館)
- **角色**: merchant
- **狀態**: approved (已通過)

### 3. 太魯閣晶英酒店 (住)

- **商家名稱**: 太魯閣晶英酒店
- **負責人**: 陳經理
- **Email**: `silksplace@example.com`
- **密碼**: `taroko123`
- **電話**: 03-8691155
- **地址**: 花蓮縣秀林鄉天祥路 18 號
- **分類**: 住 (住宿旅館)
- **角色**: merchant
- **狀態**: approved (已通過)

### 4. 東大門國際觀光夜市 (食)

- **商家名稱**: 東大門國際觀光夜市
- **負責人**: 王老闆
- **Email**: `dongdamen@example.com`
- **密碼**: `dongda123`
- **電話**: 03-8320073
- **地址**: 花蓮市中山路 50 號
- **分類**: 食 (餐飲美食)
- **角色**: merchant
- **狀態**: approved (已通過)

---

## 一般用戶帳號 (Customer Accounts)

### 用戶 1 - 王小明

- **姓名**: 王小明
- **Email**: `wang@example.com`
- **密碼**: `wang123`
- **電話**: 0912-345678
- **角色**: customer
- **狀態**: active
- **訂單數**: 15 筆
- **累計消費**: NT$ 12,500

### 用戶 2 - 張大同

- **姓名**: 張大同
- **Email**: `zhang@example.com`
- **密碼**: `zhang123`
- **電話**: 0934-567890
- **角色**: customer
- **狀態**: active
- **訂單數**: 28 筆
- **累計消費**: NT$ 25,800

---

## 管理員帳號 (Admin Accounts)

### 一般管理員

- **姓名**: 一般管理員
- **Email**: `admin@example.com`
- **密碼**: `admin123`
- **電話**: 0956-789012
- **角色**: admin
- **狀態**: active
- **權限**: 可以管理商家、用戶，但無法管理其他管理員和系統設定

### 超級管理員

- **姓名**: 超級管理員
- **Email**: `superadmin@example.com`
- **密碼**: `super123`
- **電話**: 0967-890123
- **角色**: super_admin
- **狀態**: active
- **權限**: 可以管理所有功能，包括管理員管理和系統設定

---

## 快速登入指令

### 商家登入測試

```bash
# 曾記麻糬總店
Email: zengji@example.com
Password: zengji123

# 七星潭海景民宿
Email: qixingtan@example.com
Password: qixing123

# 太魯閣晶英酒店
Email: silksplace@example.com
Password: taroko123

# 東大門國際觀光夜市
Email: dongdamen@example.com
Password: dongda123
```

### 管理員登入測試

```bash
# 一般管理員
Email: admin@example.com
Password: admin123

# 超級管理員
Email: superadmin@example.com
Password: super123
```

### 一般用戶登入測試

```bash
# 王小明
Email: wang@example.com
Password: wang123

# 張大同
Email: zhang@example.com
Password: zhang123
```

---

## 測試流程建議

### 1. 商家測試流程

1. 使用商家帳號登入 (例如: zengji@example.com)
2. 進入商家後台 `/merchant/dashboard`
3. 測試功能:
   - 查看商家儀表板數據
   - 管理商品 `/merchant/products`
   - 查看訂單 `/merchant/orders`
   - 修改商家設定 `/merchant/settings`

### 2. 管理員測試流程

1. 使用管理員帳號登入 (admin@example.com)
2. 進入管理員後台 `/admin/dashboard`
3. 測試功能:
   - 查看平台統計數據
   - 審核商家申請 `/admin/merchants`
   - 管理用戶 `/admin/users`

### 3. 超級管理員測試流程

1. 使用超級管理員帳號登入 (superadmin@example.com)
2. 測試專屬功能:
   - 管理其他管理員 `/admin/admins`
   - 修改系統設定 `/admin/settings`
   - 所有一般管理員功能

### 4. 一般用戶測試流程

1. 使用一般用戶帳號登入 (wang@example.com)
2. 測試功能:
   - 瀏覽商家和商品
   - 加入購物車
   - 下單購買
   - 查看訂單記錄

---

## 注意事項

1. **密碼安全**: 這些是測試帳號，請勿在生產環境使用
2. **資料重置**: 測試資料可能會定期重置
3. **權限測試**: 測試時注意不同角色的權限差異
4. **登入位置**: http://localhost:5174/login

## API 測試用 cURL 範例

### 登入 API 測試

```bash
# 商家登入
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "zengji@example.com",
    "password": "zengji123"
  }'

# 管理員登入
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123"
  }'
```

---

## 故障排除

如果無法登入，請檢查：

1. 後端服務是否正在運行 (port 8000)
2. 前端服務是否正在運行 (port 5174)
3. 資料庫中是否有這些測試帳號
4. 檢查瀏覽器控制台的錯誤訊息

需要重新創建測試資料，請運行：

```bash
cd backend
python create_test_merchants.py
```
