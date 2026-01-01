# 頁面整合 API Store 範例

本文檔展示如何將現有頁面從使用 mock 數據改為使用 Pinia stores。

## 範例 1: MerchantList.vue 整合

### 修改前（使用 mock 數據）

```vue
<script setup>
import { ref } from "vue";

const merchants = ref([
  {
    id: 1,
    name: "花蓮美食小舖",
    category: "食品",
    rating: 4.8,
    // ... mock data
  },
]);
</script>
```

### 修改後（使用 Store）

```vue
<script setup>
import { ref, computed, onMounted } from "vue";
import { useMerchantStore } from "@/stores/merchant";
import Input from "@/components/common/Input.vue";

const merchantStore = useMerchantStore();

// 搜尋參數
const searchQuery = ref("");
const categoryFilter = ref("");
const sortBy = ref("distance");

// 從 store 獲取商家列表
const merchants = computed(() => merchantStore.merchants);
const loading = computed(() => merchantStore.loading);
const error = computed(() => merchantStore.error);

// 頁面載入時取得商家資料
onMounted(async () => {
  await loadMerchants();

  // 如果瀏覽器支援定位，取得附近商家
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(
      async (position) => {
        await merchantStore.fetchNearbyMerchants(
          position.coords.latitude,
          position.coords.longitude
        );
      },
      (error) => {
        console.log("定位失敗，顯示全部商家");
      }
    );
  }
});

// 載入商家列表
async function loadMerchants() {
  try {
    const params = {
      keyword: searchQuery.value,
      category: categoryFilter.value,
      sort: sortBy.value,
    };
    await merchantStore.fetchMerchants(params);
  } catch (error) {
    console.error("載入商家失敗:", error);
  }
}

// 搜尋商家
function handleSearch() {
  loadMerchants();
}

// 切換分類
function handleCategoryChange() {
  loadMerchants();
}

// 切換排序
function handleSortChange() {
  loadMerchants();
}
</script>

<template>
  <div class="merchant-list">
    <!-- 搜尋列 -->
    <div class="search-bar">
      <Input
        v-model="searchQuery"
        placeholder="搜尋商家名稱或關鍵字"
        @keyup.enter="handleSearch"
      />
      <Button @click="handleSearch" :loading="loading">搜尋</Button>
    </div>

    <!-- 篩選器 -->
    <div class="filters">
      <Select
        v-model="categoryFilter"
        :options="categoryOptions"
        @change="handleCategoryChange"
      />
      <Select
        v-model="sortBy"
        :options="sortOptions"
        @change="handleSortChange"
      />
    </div>

    <!-- 錯誤訊息 -->
    <div v-if="error" class="error-message">
      {{ error }}
    </div>

    <!-- 載入中 -->
    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>載入中...</p>
    </div>

    <!-- 商家列表 -->
    <div v-else-if="merchants.length > 0" class="merchants-grid">
      <div
        v-for="merchant in merchants"
        :key="merchant.id"
        class="merchant-card"
        @click="$router.push(`/merchants/${merchant.id}`)"
      >
        <img :src="merchant.image" :alt="merchant.name" />
        <div class="merchant-info">
          <h3>{{ merchant.name }}</h3>
          <p class="category">{{ merchant.category }}</p>
          <div class="rating">
            <span class="stars">★ {{ merchant.rating }}</span>
            <span class="reviews">({{ merchant.reviewCount }} 則評價)</span>
          </div>
          <p class="address">{{ merchant.address }}</p>
          <p v-if="merchant.distance" class="distance">
            距離 {{ merchant.distance }} 公里
          </p>
        </div>
      </div>
    </div>

    <!-- 無結果 -->
    <div v-else class="no-results">
      <p>找不到符合條件的商家</p>
    </div>
  </div>
</template>
```

## 範例 2: Products.vue（商家後台）整合

### 修改前

```vue
<script setup>
const products = ref([{ id: 1, name: "麻糬禮盒", price: 350, stock: 50 }]);

function handleCreate(data) {
  products.value.push({ ...data, id: Date.now() });
}
</script>
```

### 修改後

```vue
<script setup>
import { ref, computed, onMounted } from "vue";
import { useProductStore } from "@/stores/product";
import Table from "@/components/common/Table.vue";
import Button from "@/components/common/Button.vue";
import Modal from "@/components/common/Modal.vue";

const productStore = useProductStore();

// 從 store 獲取資料
const products = computed(() => productStore.products);
const activeProducts = computed(() => productStore.activeProducts);
const inactiveProducts = computed(() => productStore.inactiveProducts);
const lowStockProducts = computed(() => productStore.lowStockProducts);
const loading = computed(() => productStore.loading);

// UI 狀態
const showModal = ref(false);
const editingProduct = ref(null);
const searchQuery = ref("");
const statusFilter = ref("all");

// 頁面初始化
onMounted(async () => {
  await productStore.fetchProducts();
});

// 篩選後的商品列表
const filteredProducts = computed(() => {
  let result = products.value;

  // 關鍵字篩選
  if (searchQuery.value) {
    result = result.filter((p) =>
      p.name.toLowerCase().includes(searchQuery.value.toLowerCase())
    );
  }

  // 狀態篩選
  if (statusFilter.value === "active") {
    result = activeProducts.value;
  } else if (statusFilter.value === "inactive") {
    result = inactiveProducts.value;
  } else if (statusFilter.value === "low-stock") {
    result = lowStockProducts.value;
  }

  return result;
});

// 新增/編輯商品
async function handleSave(productData) {
  try {
    if (editingProduct.value) {
      await productStore.updateProduct(editingProduct.value.id, productData);
      alert("商品更新成功");
    } else {
      await productStore.createProduct(productData);
      alert("商品新增成功");
    }
    showModal.value = false;
    editingProduct.value = null;
  } catch (error) {
    alert("操作失敗: " + error.message);
  }
}

// 刪除商品
async function handleDelete(productId) {
  if (!confirm("確定要刪除此商品？")) return;

  try {
    await productStore.deleteProduct(productId);
    alert("商品已刪除");
  } catch (error) {
    alert("刪除失敗: " + error.message);
  }
}

// 切換商品狀態
async function toggleStatus(product) {
  const newStatus = product.status === "上架中" ? "已下架" : "上架中";

  try {
    await productStore.toggleProductStatus(product.id, newStatus);
  } catch (error) {
    alert("狀態切換失敗: " + error.message);
  }
}

// 開啟編輯
function handleEdit(product) {
  editingProduct.value = product;
  showModal.value = true;
}

// 開啟新增
function handleAdd() {
  editingProduct.value = null;
  showModal.value = true;
}
</script>

<template>
  <div class="products-page">
    <div class="page-header">
      <h1>商品管理</h1>
      <Button @click="handleAdd" variant="primary"> 新增商品 </Button>
    </div>

    <!-- 統計卡片 -->
    <div class="stats-cards">
      <div class="stat-card">
        <h3>上架商品</h3>
        <p class="number">{{ activeProducts.length }}</p>
      </div>
      <div class="stat-card">
        <h3>下架商品</h3>
        <p class="number">{{ inactiveProducts.length }}</p>
      </div>
      <div class="stat-card alert">
        <h3>低庫存</h3>
        <p class="number">{{ lowStockProducts.length }}</p>
      </div>
    </div>

    <!-- 搜尋和篩選 -->
    <div class="toolbar">
      <Input
        v-model="searchQuery"
        placeholder="搜尋商品名稱..."
        class="search-input"
      />
      <Select
        v-model="statusFilter"
        :options="[
          { value: 'all', label: '全部狀態' },
          { value: 'active', label: '上架中' },
          { value: 'inactive', label: '已下架' },
          { value: 'low-stock', label: '庫存不足' },
        ]"
      />
    </div>

    <!-- 商品表格 -->
    <div v-if="loading" class="loading">載入中...</div>

    <Table
      v-else
      :columns="[
        { key: 'image', label: '圖片', width: '80px' },
        { key: 'name', label: '商品名稱' },
        { key: 'price', label: '價格' },
        { key: 'stock', label: '庫存' },
        { key: 'status', label: '狀態' },
        { key: 'actions', label: '操作', width: '200px' },
      ]"
      :data="filteredProducts"
    >
      <template #cell-image="{ row }">
        <img :src="row.image" class="product-thumbnail" />
      </template>

      <template #cell-price="{ row }"> NT$ {{ row.price }} </template>

      <template #cell-stock="{ row }">
        <span :class="{ 'low-stock': row.stock < 10 }">
          {{ row.stock }}
        </span>
      </template>

      <template #cell-status="{ row }">
        <span class="status-badge" :class="row.status">
          {{ row.status }}
        </span>
      </template>

      <template #cell-actions="{ row }">
        <div class="action-buttons">
          <Button size="small" @click="toggleStatus(row)">
            {{ row.status === "上架中" ? "下架" : "上架" }}
          </Button>
          <Button size="small" variant="secondary" @click="handleEdit(row)">
            編輯
          </Button>
          <Button size="small" variant="danger" @click="handleDelete(row.id)">
            刪除
          </Button>
        </div>
      </template>
    </Table>

    <!-- 新增/編輯 Modal -->
    <Modal v-if="showModal" @close="showModal = false">
      <ProductForm
        :product="editingProduct"
        @save="handleSave"
        @cancel="showModal = false"
      />
    </Modal>
  </div>
</template>

<style scoped>
.products-page {
  padding: 24px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.stat-card.alert {
  background: #fff3cd;
}

.stat-card .number {
  font-size: 32px;
  font-weight: bold;
  margin-top: 8px;
}

.toolbar {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
}

.search-input {
  flex: 1;
}

.product-thumbnail {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 4px;
}

.low-stock {
  color: #dc3545;
  font-weight: bold;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 14px;
}

.status-badge.上架中 {
  background: #d4edda;
  color: #155724;
}

.status-badge.已下架 {
  background: #f8d7da;
  color: #721c24;
}

.action-buttons {
  display: flex;
  gap: 8px;
}

.loading {
  text-align: center;
  padding: 40px;
  color: #6c757d;
}
</style>
```

## 範例 3: Checkout.vue 整合

### 修改後（完整整合購物車和訂單 stores）

```vue
<script setup>
import { ref, computed, onMounted } from "vue";
import { useRouter } from "vue-router";
import { useCartStore } from "@/stores/cart";
import { useOrderStore } from "@/stores/order";
import { useAuthStore } from "@/stores/auth";
import Button from "@/components/common/Button.vue";
import Input from "@/components/common/Input.vue";
import Select from "@/components/common/Select.vue";

const router = useRouter();
const cartStore = useCartStore();
const orderStore = useOrderStore();
const authStore = useAuthStore();

// 結帳步驟
const currentStep = ref(1);

// 檢查是否登入
onMounted(() => {
  if (!authStore.isAuthenticated) {
    router.push("/login?redirect=/checkout");
    return;
  }

  if (cartStore.isEmpty) {
    router.push("/cart");
  }
});

// 從 store 獲取資料
const cartItems = computed(() => cartStore.items);
const totalAmount = computed(() => cartStore.totalAmount);
const itemCount = computed(() => cartStore.itemCount);
const loading = computed(() => orderStore.loading);

// 收件資訊
const checkoutData = ref({
  receiver_name: authStore.user?.name || "",
  receiver_phone: authStore.user?.phone || "",
  receiver_email: authStore.user?.email || "",
  shipping_address: "",
  city: "花蓮市",
  district: "",
  postal_code: "",
  shipping_method: "home_delivery",
  payment_method: "credit_card",
  invoice_type: "personal",
  invoice_number: "",
  note: "",
});

// 配送方式選項
const shippingMethods = [
  { value: "home_delivery", label: "宅配到府", fee: 80 },
  { value: "store_pickup", label: "超商取貨", fee: 60 },
  { value: "self_pickup", label: "門市自取", fee: 0 },
];

// 付款方式選項
const paymentMethods = [
  { value: "credit_card", label: "信用卡" },
  { value: "atm", label: "ATM 轉帳" },
  { value: "cash_on_delivery", label: "貨到付款" },
  { value: "line_pay", label: "LINE Pay" },
];

// 計算運費
const shippingFee = computed(() => {
  const method = shippingMethods.find(
    (m) => m.value === checkoutData.value.shipping_method
  );
  return method?.fee || 0;
});

// 計算總金額
const finalAmount = computed(() => {
  return totalAmount.value + shippingFee.value;
});

// 下一步
function nextStep() {
  if (validateCurrentStep()) {
    currentStep.value++;
  }
}

// 上一步
function prevStep() {
  currentStep.value--;
}

// 驗證當前步驟
function validateCurrentStep() {
  if (currentStep.value === 2) {
    // 驗證收件資訊
    if (!checkoutData.value.receiver_name) {
      alert("請填寫收件人姓名");
      return false;
    }
    if (!checkoutData.value.receiver_phone) {
      alert("請填寫收件人電話");
      return false;
    }
    if (!checkoutData.value.shipping_address) {
      alert("請填寫收件地址");
      return false;
    }
  }
  return true;
}

// 提交訂單
async function submitOrder() {
  try {
    // 準備訂單資料
    const orderData = {
      items: cartItems.value.map((item) => ({
        product_id: item.product.id,
        merchant_id: item.product.merchant_id,
        quantity: item.quantity,
        price: item.product.price,
      })),
      subtotal: totalAmount.value,
      shipping_fee: shippingFee.value,
      total_amount: finalAmount.value,
      ...checkoutData.value,
    };

    // 創建訂單
    const order = await orderStore.createOrder(orderData);

    // 清空購物車
    cartStore.clearCart();

    // 跳轉到訂單完成頁
    currentStep.value = 4;

    // 3 秒後跳轉到訂單詳情
    setTimeout(() => {
      router.push(`/orders/${order.id}`);
    }, 3000);
  } catch (error) {
    alert("訂單提交失敗: " + (error.response?.data?.message || error.message));
  }
}
</script>

<template>
  <div class="checkout-page">
    <div class="container">
      <h1>結帳</h1>

      <!-- 步驟指示器 -->
      <div class="steps">
        <div
          v-for="step in 4"
          :key="step"
          class="step"
          :class="{
            active: currentStep === step,
            completed: currentStep > step,
          }"
        >
          <div class="step-number">{{ step }}</div>
          <div class="step-label">
            {{ ["確認訂單", "填寫資料", "選擇付款", "完成訂單"][step - 1] }}
          </div>
        </div>
      </div>

      <!-- 步驟 1: 確認訂單 -->
      <div v-if="currentStep === 1" class="step-content">
        <h2>確認訂單商品</h2>

        <div class="order-items">
          <div
            v-for="item in cartItems"
            :key="item.product.id"
            class="order-item"
          >
            <img :src="item.product.image" :alt="item.product.name" />
            <div class="item-info">
              <h3>{{ item.product.name }}</h3>
              <p class="merchant">{{ item.merchant.name }}</p>
              <p class="price">
                NT$ {{ item.product.price }} x {{ item.quantity }}
              </p>
            </div>
            <div class="item-total">
              NT$ {{ item.product.price * item.quantity }}
            </div>
          </div>
        </div>

        <div class="order-summary">
          <div class="summary-row">
            <span>商品小計</span>
            <span>NT$ {{ totalAmount }}</span>
          </div>
          <div class="summary-row">
            <span>運費</span>
            <span>NT$ {{ shippingFee }}</span>
          </div>
          <div class="summary-row total">
            <span>訂單總計</span>
            <span>NT$ {{ finalAmount }}</span>
          </div>
        </div>

        <div class="actions">
          <Button variant="secondary" @click="router.push('/cart')">
            返回購物車
          </Button>
          <Button @click="nextStep">下一步</Button>
        </div>
      </div>

      <!-- 步驟 2: 填寫資料 -->
      <div v-if="currentStep === 2" class="step-content">
        <h2>收件資訊</h2>

        <form class="checkout-form">
          <div class="form-row">
            <Input
              v-model="checkoutData.receiver_name"
              label="收件人姓名"
              required
            />
            <Input
              v-model="checkoutData.receiver_phone"
              label="收件人電話"
              type="tel"
              required
            />
          </div>

          <Input
            v-model="checkoutData.receiver_email"
            label="Email"
            type="email"
          />

          <div class="form-row">
            <Select
              v-model="checkoutData.city"
              label="縣市"
              :options="[
                { value: '花蓮市', label: '花蓮市' },
                { value: '吉安鄉', label: '吉安鄉' },
                { value: '壽豐鄉', label: '壽豐鄉' },
              ]"
            />
            <Input v-model="checkoutData.postal_code" label="郵遞區號" />
          </div>

          <Input
            v-model="checkoutData.shipping_address"
            label="詳細地址"
            required
          />

          <Select
            v-model="checkoutData.shipping_method"
            label="配送方式"
            :options="shippingMethods"
          />

          <Input
            v-model="checkoutData.note"
            label="備註"
            type="textarea"
            placeholder="有任何特殊需求請在此填寫..."
          />
        </form>

        <div class="actions">
          <Button variant="secondary" @click="prevStep">上一步</Button>
          <Button @click="nextStep">下一步</Button>
        </div>
      </div>

      <!-- 步驟 3: 選擇付款方式 -->
      <div v-if="currentStep === 3" class="step-content">
        <h2>付款方式</h2>

        <div class="payment-methods">
          <label
            v-for="method in paymentMethods"
            :key="method.value"
            class="payment-method"
          >
            <input
              v-model="checkoutData.payment_method"
              type="radio"
              :value="method.value"
            />
            <span>{{ method.label }}</span>
          </label>
        </div>

        <div class="invoice-section">
          <h3>發票資訊</h3>
          <Select
            v-model="checkoutData.invoice_type"
            :options="[
              { value: 'personal', label: '個人發票' },
              { value: 'company', label: '公司發票' },
            ]"
          />
          <Input
            v-if="checkoutData.invoice_type === 'company'"
            v-model="checkoutData.invoice_number"
            label="統一編號"
          />
        </div>

        <div class="final-summary">
          <h3>訂單總計</h3>
          <div class="summary-detail">
            <p>商品小計: NT$ {{ totalAmount }}</p>
            <p>運費: NT$ {{ shippingFee }}</p>
            <p class="total">總計: NT$ {{ finalAmount }}</p>
          </div>
        </div>

        <div class="actions">
          <Button variant="secondary" @click="prevStep">上一步</Button>
          <Button @click="submitOrder" :loading="loading"> 確認訂單 </Button>
        </div>
      </div>

      <!-- 步驟 4: 完成 -->
      <div v-if="currentStep === 4" class="step-content success">
        <div class="success-icon">✓</div>
        <h2>訂單已送出！</h2>
        <p>我們已收到您的訂單，將盡快為您處理</p>
        <p class="redirect-hint">3 秒後自動跳轉到訂單詳情...</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* 樣式省略 */
</style>
```

## 關鍵改變總結

### 1. 引入 Stores

```javascript
import { useProductStore } from "@/stores/product";
import { useCartStore } from "@/stores/cart";
import { useOrderStore } from "@/stores/order";

const productStore = useProductStore();
const cartStore = useCartStore();
const orderStore = useOrderStore();
```

### 2. 使用 Computed 取代 Ref

```javascript
// 改前
const products = ref([]);

// 改後
const products = computed(() => productStore.products);
const loading = computed(() => productStore.loading);
const error = computed(() => productStore.error);
```

### 3. onMounted 載入資料

```javascript
onMounted(async () => {
  await productStore.fetchProducts();
  // 或帶參數
  await merchantStore.fetchMerchants({ category: "food" });
});
```

### 4. 呼叫 Store Actions

```javascript
// 新增
await productStore.createProduct(productData);

// 更新
await productStore.updateProduct(productId, productData);

// 刪除
await productStore.deleteProduct(productId);
```

### 5. 錯誤處理

```javascript
try {
  await productStore.fetchProducts();
} catch (error) {
  // store 中已經設定 error 狀態
  console.error("載入失敗:", error);
  // 或顯示 productStore.error
}
```

### 6. 加載狀態

```vue
<template>
  <div v-if="productStore.loading">載入中...</div>
  <div v-else-if="productStore.error">{{ productStore.error }}</div>
  <div v-else>
    <!-- 正常內容 -->
  </div>
</template>
```

## 需要更新的頁面清單

以下頁面需要套用類似的改造：

### 商家後台

- [x] `/views/merchant/Products.vue` - 使用 productStore
- [ ] `/views/merchant/Orders.vue` - 使用 orderStore
- [ ] `/views/merchant/Dashboard.vue` - 使用 productStore + orderStore
- [ ] `/views/merchant/Settings.vue` - 使用 authStore

### 管理員後台

- [x] `/views/admin/Merchants.vue` - 使用 adminStore
- [x] `/views/admin/Users.vue` - 使用 adminStore
- [x] `/views/admin/Dashboard.vue` - 使用 adminStore

### 顧客前台

- [x] `/views/MerchantList.vue` - 使用 merchantStore
- [x] `/views/MerchantDetail.vue` - 使用 merchantStore + reviewStore
- [ ] `/views/ProductDetail.vue` - 使用 productStore + reviewStore + cartStore
- [x] `/views/Cart.vue` - 使用 cartStore
- [x] `/views/Checkout.vue` - 使用 cartStore + orderStore + authStore
- [x] `/views/Orders.vue` - 使用 orderStore
- [x] `/views/OrderDetail.vue` - 使用 orderStore

## 下一步

1. 根據這些範例更新所有頁面
2. 測試各個功能流程
3. 確保所有 API 呼叫都正常運作
4. 添加更多錯誤處理和用戶反饋
