# API 整合指南

本文檔說明如何在頁面中使用 Pinia stores 和 API services。

## 目錄結構

```
frontend/src/
├── services/           # API 服務層
│   ├── api.js         # Axios 實例配置
│   ├── auth.service.js
│   ├── merchant.service.js
│   ├── product.service.js
│   ├── admin.service.js
│   ├── order.service.js
│   └── review.service.js
├── stores/            # Pinia 狀態管理
│   ├── auth.js       # 認證狀態
│   ├── merchant.js   # 商家狀態
│   ├── product.js    # 商品狀態
│   ├── admin.js      # 管理員狀態
│   ├── cart.js       # 購物車狀態
│   ├── order.js      # 訂單狀態
│   └── review.js     # 評價狀態
```

## 已完成的整合

### 1. 認證模組 (auth.js)

✅ 已完整整合 API

- 登入/註冊/登出
- Token 管理
- 用戶資訊獲取
- localStorage 持久化

### 2. 商品模組 (product.js)

✅ 已完整整合 API

- 商品 CRUD
- 狀態切換
- 加載狀態管理

### 3. 管理員模組 (admin.js)

✅ 已完整整合 API

- 商家審核
- 用戶管理
- 平台統計

### 4. 購物車模組 (cart.js)

⚠️ 使用 localStorage，暫不需要後端 API

- 購物車項目管理
- 本地持久化

### 5. 商家模組 (merchant.js)

✅ 新創建，已整合 API

- 商家列表
- 商家詳情
- 附近商家
- 商家評價

### 6. 訂單模組 (order.js)

✅ 新創建，已整合 API

- 創建訂單
- 訂單列表
- 訂單詳情
- 訂單狀態管理

### 7. 評價模組 (review.js)

✅ 新創建，已整合 API

- 商家/商品評價
- 評價 CRUD
- 評價互動（點讚、舉報）

## 在頁面中使用 Stores

### 基本使用方式

```vue
<script setup>
import { onMounted } from "vue";
import { useProductStore } from "@/stores/product";

const productStore = useProductStore();

onMounted(async () => {
  // 載入商品列表
  await productStore.fetchProducts();
});
</script>

<template>
  <div>
    <!-- 顯示加載狀態 -->
    <div v-if="productStore.loading">加載中...</div>

    <!-- 顯示錯誤 -->
    <div v-else-if="productStore.error">{{ productStore.error }}</div>

    <!-- 顯示商品列表 -->
    <div v-else>
      <div v-for="product in productStore.products" :key="product.id">
        {{ product.name }}
      </div>
    </div>
  </div>
</template>
```

### 常見使用範例

#### 1. 商家列表頁面

```vue
<script setup>
import { onMounted, ref } from "vue";
import { useMerchantStore } from "@/stores/merchant";

const merchantStore = useMerchantStore();
const searchParams = ref({
  keyword: "",
  category: "",
  page: 1,
});

onMounted(async () => {
  await loadMerchants();
});

async function loadMerchants() {
  try {
    await merchantStore.fetchMerchants(searchParams.value);
  } catch (error) {
    console.error("載入商家失敗:", error);
  }
}

async function searchNearby() {
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(async (position) => {
      await merchantStore.fetchNearbyMerchants(
        position.coords.latitude,
        position.coords.longitude
      );
    });
  }
}
</script>

<template>
  <div>
    <button @click="searchNearby">搜尋附近商家</button>

    <div v-if="merchantStore.loading">搜尋中...</div>

    <div v-else class="grid">
      <div v-for="merchant in merchantStore.merchants" :key="merchant.id">
        <h3>{{ merchant.name }}</h3>
        <p>{{ merchant.description }}</p>
      </div>
    </div>
  </div>
</template>
```

#### 2. 商品管理頁面（商家後台）

```vue
<script setup>
import { onMounted, ref } from "vue";
import { useProductStore } from "@/stores/product";

const productStore = useProductStore();
const showModal = ref(false);
const editingProduct = ref(null);

onMounted(async () => {
  await productStore.fetchProducts();
});

async function handleSave(productData) {
  try {
    if (editingProduct.value) {
      await productStore.updateProduct(editingProduct.value.id, productData);
    } else {
      await productStore.createProduct(productData);
    }
    showModal.value = false;
  } catch (error) {
    alert("儲存失敗");
  }
}

async function handleDelete(productId) {
  if (confirm("確定要刪除此商品？")) {
    try {
      await productStore.deleteProduct(productId);
    } catch (error) {
      alert("刪除失敗");
    }
  }
}

async function toggleStatus(product) {
  const newStatus = product.status === "上架中" ? "已下架" : "上架中";
  try {
    await productStore.toggleProductStatus(product.id, newStatus);
  } catch (error) {
    alert("狀態切換失敗");
  }
}
</script>

<template>
  <div>
    <button @click="showModal = true">新增商品</button>

    <!-- 篩選顯示 -->
    <div>
      上架商品: {{ productStore.activeProducts.length }} 下架商品:
      {{ productStore.inactiveProducts.length }} 低庫存:
      {{ productStore.lowStockProducts.length }}
    </div>

    <!-- 商品表格 -->
    <table v-if="!productStore.loading">
      <tr v-for="product in productStore.products" :key="product.id">
        <td>{{ product.name }}</td>
        <td>{{ product.price }}</td>
        <td>{{ product.status }}</td>
        <td>
          <button @click="toggleStatus(product)">切換狀態</button>
          <button
            @click="
              editingProduct = product;
              showModal = true;
            "
          >
            編輯
          </button>
          <button @click="handleDelete(product.id)">刪除</button>
        </td>
      </tr>
    </table>
  </div>
</template>
```

#### 3. 結帳頁面

```vue
<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useCartStore } from "@/stores/cart";
import { useOrderStore } from "@/stores/order";
import { useAuthStore } from "@/stores/auth";

const router = useRouter();
const cartStore = useCartStore();
const orderStore = useOrderStore();
const authStore = useAuthStore();

const checkoutData = ref({
  receiver_name: authStore.user?.name || "",
  receiver_phone: "",
  shipping_address: "",
  shipping_method: "home_delivery",
  payment_method: "credit_card",
  note: "",
});

async function submitOrder() {
  try {
    // 準備訂單資料
    const orderData = {
      items: cartStore.items.map((item) => ({
        product_id: item.product.id,
        quantity: item.quantity,
        price: item.product.price,
      })),
      total_amount: cartStore.totalAmount,
      ...checkoutData.value,
    };

    // 創建訂單
    const order = await orderStore.createOrder(orderData);

    // 清空購物車
    cartStore.clearCart();

    // 跳轉到訂單詳情
    router.push(`/orders/${order.id}`);
  } catch (error) {
    alert("訂單提交失敗: " + error.message);
  }
}
</script>

<template>
  <div>
    <h2>結帳</h2>

    <!-- 訂單摘要 -->
    <div>
      <h3>訂單商品</h3>
      <div v-for="item in cartStore.items" :key="item.product.id">
        {{ item.product.name }} x {{ item.quantity }}
      </div>
      <div>總計: NT$ {{ cartStore.totalAmount }}</div>
    </div>

    <!-- 收件資訊 -->
    <form @submit.prevent="submitOrder">
      <input
        v-model="checkoutData.receiver_name"
        placeholder="收件人姓名"
        required
      />
      <input
        v-model="checkoutData.receiver_phone"
        placeholder="收件人電話"
        required
      />
      <textarea
        v-model="checkoutData.shipping_address"
        placeholder="收件地址"
        required
      />

      <select v-model="checkoutData.shipping_method">
        <option value="home_delivery">宅配</option>
        <option value="store_pickup">超商取貨</option>
      </select>

      <select v-model="checkoutData.payment_method">
        <option value="credit_card">信用卡</option>
        <option value="cash_on_delivery">貨到付款</option>
      </select>

      <button type="submit" :disabled="orderStore.loading">
        {{ orderStore.loading ? "提交中..." : "確認訂單" }}
      </button>
    </form>
  </div>
</template>
```

#### 4. 訂單列表頁面

```vue
<script setup>
import { onMounted, ref } from "vue";
import { useOrderStore } from "@/stores/order";

const orderStore = useOrderStore();
const activeTab = ref("all");

onMounted(async () => {
  await orderStore.fetchOrders();
});

const filteredOrders = computed(() => {
  switch (activeTab.value) {
    case "pending":
      return orderStore.pendingOrders;
    case "processing":
      return orderStore.processingOrders;
    case "shipping":
      return orderStore.shippingOrders;
    case "completed":
      return orderStore.completedOrders;
    case "cancelled":
      return orderStore.cancelledOrders;
    default:
      return orderStore.orders;
  }
});

async function handleCancel(orderId) {
  if (confirm("確定要取消此訂單？")) {
    try {
      await orderStore.cancelOrder(orderId);
      alert("訂單已取消");
    } catch (error) {
      alert("取消失敗");
    }
  }
}

async function handleConfirmReceipt(orderId) {
  try {
    await orderStore.confirmReceipt(orderId);
    alert("已確認收貨");
  } catch (error) {
    alert("確認失敗");
  }
}
</script>

<template>
  <div>
    <div class="tabs">
      <button @click="activeTab = 'all'">全部</button>
      <button @click="activeTab = 'pending'">待付款</button>
      <button @click="activeTab = 'processing'">處理中</button>
      <button @click="activeTab = 'shipping'">配送中</button>
      <button @click="activeTab = 'completed'">已完成</button>
      <button @click="activeTab = 'cancelled'">已取消</button>
    </div>

    <div v-if="orderStore.loading">載入中...</div>

    <div v-else>
      <div v-for="order in filteredOrders" :key="order.id" class="order-card">
        <h3>訂單號: {{ order.order_number }}</h3>
        <p>狀態: {{ order.status }}</p>
        <p>金額: NT$ {{ order.total_amount }}</p>

        <div class="actions">
          <router-link :to="`/orders/${order.id}`">查看詳情</router-link>

          <button
            v-if="order.status === 'pending'"
            @click="handleCancel(order.id)"
          >
            取消訂單
          </button>

          <button
            v-if="order.status === 'shipping'"
            @click="handleConfirmReceipt(order.id)"
          >
            確認收貨
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
```

#### 5. 商家審核頁面（管理員後台）

```vue
<script setup>
import { onMounted, ref } from "vue";
import { useAdminStore } from "@/stores/admin";

const adminStore = useAdminStore();
const selectedMerchant = ref(null);
const rejectReason = ref("");

onMounted(async () => {
  await adminStore.fetchMerchants();
});

async function approveMerchant(merchantId) {
  try {
    await adminStore.approveMerchant(merchantId);
    alert("已核准商家");
  } catch (error) {
    alert("核准失敗");
  }
}

async function rejectMerchant(merchantId) {
  if (!rejectReason.value) {
    alert("請填寫拒絕原因");
    return;
  }

  try {
    await adminStore.rejectMerchant(merchantId, rejectReason.value);
    alert("已拒絕商家申請");
    rejectReason.value = "";
    selectedMerchant.value = null;
  } catch (error) {
    alert("操作失敗");
  }
}

async function suspendMerchant(merchantId, reason) {
  try {
    await adminStore.suspendMerchant(merchantId, reason);
    alert("已停權商家");
  } catch (error) {
    alert("操作失敗");
  }
}
</script>

<template>
  <div>
    <h2>商家管理</h2>

    <!-- 統計 -->
    <div class="stats">
      <div>待審核: {{ adminStore.pendingMerchants.length }}</div>
      <div>已啟用: {{ adminStore.activeMerchants.length }}</div>
      <div>已停權: {{ adminStore.suspendedMerchants.length }}</div>
    </div>

    <!-- 待審核商家 -->
    <div class="section">
      <h3>待審核商家</h3>
      <div v-for="merchant in adminStore.pendingMerchants" :key="merchant.id">
        <h4>{{ merchant.name }}</h4>
        <p>{{ merchant.description }}</p>

        <button @click="approveMerchant(merchant.id)">核准</button>
        <button @click="selectedMerchant = merchant">拒絕</button>
      </div>
    </div>

    <!-- 拒絕原因對話框 -->
    <Modal v-if="selectedMerchant" @close="selectedMerchant = null">
      <h3>拒絕原因</h3>
      <textarea v-model="rejectReason" placeholder="請說明拒絕原因"></textarea>
      <button @click="rejectMerchant(selectedMerchant.id)">確認拒絕</button>
    </Modal>
  </div>
</template>
```

## 錯誤處理

所有 store 都包含了基本的錯誤處理：

```vue
<script setup>
const productStore = useProductStore();

async function loadProducts() {
  try {
    await productStore.fetchProducts();
  } catch (error) {
    // 可以在這裡處理特定的錯誤
    if (error.response?.status === 401) {
      // 未授權，跳轉登入
      router.push("/login");
    } else {
      // 顯示錯誤訊息
      alert(productStore.error || "載入失敗");
    }
  }
}
</script>

<template>
  <!-- 也可以直接在模板中顯示錯誤 -->
  <div v-if="productStore.error" class="error">
    {{ productStore.error }}
  </div>
</template>
```

## 加載狀態

使用 loading 狀態提供更好的用戶體驗：

```vue
<template>
  <div>
    <!-- 全局加載 -->
    <div v-if="store.loading" class="loading-overlay">
      <div class="spinner"></div>
    </div>

    <!-- 或是局部加載 -->
    <button :disabled="store.loading">
      <span v-if="store.loading">處理中...</span>
      <span v-else>提交</span>
    </button>
  </div>
</template>
```

## 組合多個 Stores

在一個頁面中可以使用多個 stores：

```vue
<script setup>
import { useAuthStore } from "@/stores/auth";
import { useProductStore } from "@/stores/product";
import { useCartStore } from "@/stores/cart";

const authStore = useAuthStore();
const productStore = useProductStore();
const cartStore = useCartStore();

// 可以組合多個 store 的資料
const canAddToCart = computed(() => {
  return authStore.isAuthenticated && !cartStore.isEmpty;
});
</script>
```

## 測試 API 整合

後端 API 準備好後，只需要：

1. 確保 `/frontend/src/services/api.js` 中的 `BASE_URL` 正確
2. 確保後端 API 路徑與 service 中定義的一致
3. 測試各個功能是否正常

當前所有 stores 和 services 已經準備就緒，只需要後端 API 實現即可立即使用。

## API 端點對照表

### 認證相關

- POST `/auth/register` - 註冊
- POST `/auth/login` - 登入
- POST `/auth/logout` - 登出
- POST `/auth/refresh` - 刷新 Token
- GET `/users/me` - 獲取當前用戶

### 商家相關

- GET `/merchants` - 商家列表
- GET `/merchants/:id` - 商家詳情
- GET `/merchants/nearby` - 附近商家
- GET `/merchants/:id/reviews` - 商家評價

### 商品相關

- GET `/products` - 商品列表（商家）
- POST `/products` - 創建商品
- PUT `/products/:id` - 更新商品
- DELETE `/products/:id` - 刪除商品
- POST `/products/:id/toggle-status` - 切換狀態

### 訂單相關

- POST `/orders` - 創建訂單
- GET `/orders` - 訂單列表
- GET `/orders/:id` - 訂單詳情
- POST `/orders/:id/cancel` - 取消訂單
- POST `/orders/:id/confirm` - 確認收貨
- POST `/orders/:id/refund` - 申請退款
- GET `/orders/:id/tracking` - 追蹤物流

### 管理員相關

- GET `/admin/merchants` - 所有商家
- POST `/admin/merchants/:id/approve` - 核准商家
- POST `/admin/merchants/:id/reject` - 拒絕商家
- POST `/admin/merchants/:id/suspend` - 停權商家
- POST `/admin/merchants/:id/activate` - 啟用商家
- GET `/admin/users` - 所有用戶
- PUT `/admin/users/:id/role` - 更新用戶角色
- POST `/admin/users/:id/suspend` - 停權用戶
- POST `/admin/users/:id/activate` - 啟用用戶
- GET `/admin/stats` - 平台統計

### 評價相關

- GET `/merchants/:id/reviews` - 商家評價
- GET `/products/:id/reviews` - 商品評價
- POST `/reviews` - 創建評價
- PUT `/reviews/:id` - 更新評價
- DELETE `/reviews/:id` - 刪除評價
- POST `/reviews/:id/like` - 點讚
- POST `/reviews/:id/report` - 舉報

## 總結

✅ 所有 API services 已創建完成
✅ 所有 Pinia stores 已創建完成
✅ 所有 stores 已整合對應的 API services
✅ 提供完整的錯誤處理和加載狀態
✅ 準備好與後端 API 對接

下一步：

1. 後端 API 開發
2. 前端頁面逐步從 mock 數據切換到使用 stores
3. 完整測試所有功能流程
