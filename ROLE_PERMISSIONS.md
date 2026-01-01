# 角色權限管理說明

## 系統角色

系統支援四種角色，每個角色具有不同的權限和可訪問頁面。

### 1. 一般用戶 (customer/user)

**角色代碼**: `customer` 或 `user`

**權限**:

- 瀏覽商家和商品
- 購物和下單
- 管理個人訂單
- 管理個人資料
- 撰寫商品評價

**可訪問頁面**:

- `/` - 首頁
- `/merchants` - 商家列表
- `/merchants/:id` - 商家詳情
- `/products/:id` - 商品詳情
- `/cart` - 購物車（需登入）
- `/checkout` - 結帳（需登入）
- `/orders` - 我的訂單（需登入）
- `/orders/:orderNumber` - 訂單詳情（需登入）
- `/profile` - 個人資料（需登入）

### 2. 商家 (merchant)

**角色代碼**: `merchant`

**權限**:

- 一般用戶的所有權限
- 管理商家資訊
- 管理商品
- 管理訂單
- 查看營業數據

**可訪問頁面**:

- 一般用戶的所有頁面
- `/merchant/dashboard` - 商家儀表板
- `/merchant/products` - 商品管理
- `/merchant/orders` - 訂單管理
- `/merchant/settings` - 商家設定

### 3. 管理員 (admin)

**角色代碼**: `admin`

**權限**:

- 審核商家申請
- 管理商家狀態（停用/啟用）
- 管理用戶
- 查看平台數據
- 處理客服問題

**可訪問頁面**:

- 一般用戶的公開頁面（不含購物功能）
- `/admin/dashboard` - 管理員儀表板
- `/admin/merchants` - 商家管理
- `/admin/users` - 用戶管理

**限制**:

- 無法訪問超級管理員專屬功能
- 無法管理其他管理員
- 無法修改系統設定

### 4. 超級管理員 (super_admin)

**角色代碼**: `super_admin`

**權限**:

- 管理員的所有權限
- 管理其他管理員帳號
- 修改系統設定
- 訪問所有頁面和功能

**可訪問頁面**:

- 所有頁面（無限制）
- `/admin/admins` - 管理員管理（超級管理員專屬）
- `/admin/settings` - 系統設定（超級管理員專屬）

**特殊權限**:

- 可以新增/編輯/刪除管理員帳號
- 可以修改系統全局設定
- 可以訪問所有後台功能

## 路由權限配置

### meta.requiresAuth

頁面需要登入才能訪問

```javascript
{
  path: '/cart',
  meta: { requiresAuth: true }
}
```

### meta.role

指定可訪問的角色（支援單一角色或角色陣列）

```javascript
// 單一角色
{
  path: '/merchant/dashboard',
  meta: { requiresAuth: true, role: 'merchant' }
}

// 多個角色
{
  path: '/admin',
  meta: { requiresAuth: true, role: ['admin', 'super_admin'] }
}
```

### meta.guest

訪客專屬頁面（已登入用戶無法訪問）

```javascript
{
  path: '/login',
  meta: { guest: true }
}
```

## 權限檢查方法

### 在 Vue 組件中

```vue
<script setup>
import { useAuthStore } from "@/stores/auth";

const authStore = useAuthStore();

// 檢查特定角色
if (authStore.isMerchant) {
  /* ... */
}
if (authStore.isAdmin) {
  /* ... */
}
if (authStore.isSuperAdmin) {
  /* ... */
}
if (authStore.isCustomer) {
  /* ... */
}

// 檢查是否為任何管理員
if (authStore.isAnyAdmin) {
  /* ... */
}

// 檢查是否有指定角色
if (authStore.hasRole("merchant")) {
  /* ... */
}
if (authStore.hasRole(["admin", "super_admin"])) {
  /* ... */
}
</script>

<template>
  <!-- 根據角色顯示內容 -->
  <div v-if="authStore.isMerchant">商家專屬內容</div>
  <div v-if="authStore.isAnyAdmin">管理員專屬內容</div>
  <div v-if="authStore.isSuperAdmin">超級管理員專屬內容</div>
</template>
```

### 在路由守衛中

路由守衛會自動檢查權限：

1. 檢查是否需要登入 (`requiresAuth`)
2. 檢查訪客專屬頁面 (`guest`)
3. 檢查角色權限 (`role`)
4. 超級管理員可以訪問所有頁面

## 權限提升流程

### 一般用戶 → 商家

1. 用戶在前台申請成為商家
2. 填寫商家資料（名稱、分類、聯絡方式等）
3. 管理員審核申請
4. 審核通過後，用戶角色變更為 `merchant`

### 管理員 → 超級管理員

只有超級管理員可以將管理員提升為超級管理員：

1. 超級管理員登入後台
2. 前往「管理員管理」頁面
3. 編輯現有管理員
4. 將角色改為「超級管理員」

### 新增管理員

只有超級管理員可以新增管理員：

1. 前往 `/admin/admins` 頁面
2. 點擊「新增管理員」
3. 填寫管理員資料
4. 選擇角色（一般管理員或超級管理員）

## 測試帳號

開發環境測試用帳號：

```
一般用戶:
- Email: user@example.com
- Password: password123

商家:
- Email: merchant@example.com
- Password: password123

管理員:
- Email: admin@example.com
- Password: password123

超級管理員:
- Email: superadmin@example.com
- Password: password123
```

## 注意事項

1. **角色代碼標準化**: 後端返回的角色代碼必須與前端一致
2. **路由保護**: 所有敏感頁面都應設置 `requiresAuth: true`
3. **API 權限**: 前端權限檢查只是 UI 層面，後端 API 也必須實現相應的權限檢查
4. **權限更新**: 用戶角色變更後，需要重新登入或刷新 token 才能生效
5. **超級管理員保護**: 應該至少保留一個超級管理員帳號，避免系統無法管理

## 開發建議

1. 在開發新功能時，先確定該功能的目標角色
2. 在路由配置中正確設置 `meta.role`
3. 在組件中使用權限檢查隱藏不相關的 UI 元素
4. 在 API 層也實現相同的權限檢查
5. 定期檢查和更新權限配置，確保安全性
