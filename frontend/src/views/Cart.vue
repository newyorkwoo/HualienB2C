<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useCartStore } from '@/stores/cart'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'

const router = useRouter()
const cartStore = useCartStore()

const selectedItems = ref([])
const couponCode = ref('')

const cartItems = computed(() => cartStore.items)

const isAllSelected = computed({
  get: () => selectedItems.value.length === cartItems.value.length && cartItems.value.length > 0,
  set: (value) => {
    if (value) {
      selectedItems.value = cartItems.value.map(item => item.productId)
    } else {
      selectedItems.value = []
    }
  }
})

const selectedTotal = computed(() => {
  return cartItems.value
    .filter(item => selectedItems.value.includes(item.productId))
    .reduce((sum, item) => sum + item.price * item.quantity, 0)
})

const selectedCount = computed(() => {
  return cartItems.value
    .filter(item => selectedItems.value.includes(item.productId))
    .reduce((sum, item) => sum + item.quantity, 0)
})

const updateQuantity = (productId, quantity) => {
  if (quantity < 1) return
  cartStore.updateQuantity(productId, quantity)
}

const removeItem = (productId) => {
  if (confirm('確定要移除此商品？')) {
    cartStore.removeItem(productId)
    selectedItems.value = selectedItems.value.filter(id => id !== productId)
  }
}

const removeSelected = () => {
  if (selectedItems.value.length === 0) {
    alert('請選擇要刪除的商品')
    return
  }
  
  if (confirm(`確定要移除 ${selectedItems.value.length} 件商品？`)) {
    selectedItems.value.forEach(productId => {
      cartStore.removeItem(productId)
    })
    selectedItems.value = []
  }
}

const applyCoupon = () => {
  if (!couponCode.value.trim()) {
    alert('請輸入優惠券代碼')
    return
  }
  // 實際應用時呼叫 API 驗證優惠券
  alert('優惠券功能尚未實現')
}

const goToCheckout = () => {
  if (selectedItems.value.length === 0) {
    alert('請選擇要結帳的商品')
    return
  }
  router.push('/checkout')
}

const goToProduct = (productId) => {
  router.push(`/product/${productId}`)
}
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">購物車</h1>
      <p class="mt-2 text-neutral-600">您有 {{ cartItems.length }} 件商品</p>
    </div>

    <div v-if="cartItems.length === 0" class="card-nordic text-center py-16">
      <svg class="w-24 h-24 mx-auto text-neutral-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
      </svg>
      <p class="text-xl text-neutral-600 mb-4">購物車還是空的</p>
      <Button variant="primary" @click="router.push('/merchants')">
        去逛逛
      </Button>
    </div>

    <div v-else class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <!-- 左側：商品清單 -->
      <div class="lg:col-span-2 space-y-4">
        <!-- 全選和批量操作 -->
        <div class="card-nordic flex items-center justify-between">
          <label class="flex items-center cursor-pointer">
            <input
              v-model="isAllSelected"
              type="checkbox"
              class="w-5 h-5 text-sage-600 rounded focus:ring-sage-500 border-neutral-300"
            />
            <span class="ml-3 text-neutral-700">全選 ({{ cartItems.length }})</span>
          </label>
          <Button
            size="sm"
            variant="outline"
            @click="removeSelected"
            :disabled="selectedItems.length === 0"
          >
            刪除所選
          </Button>
        </div>

        <!-- 商品列表 -->
        <div class="space-y-3">
          <div
            v-for="item in cartItems"
            :key="item.productId"
            class="card-nordic"
          >
            <div class="flex items-start space-x-4">
              <!-- 選擇框 -->
              <input
                v-model="selectedItems"
                :value="item.productId"
                type="checkbox"
                class="w-5 h-5 text-sage-600 rounded focus:ring-sage-500 border-neutral-300 mt-1"
              />

              <!-- 商品圖片 -->
              <div
                class="w-24 h-24 rounded-lg overflow-hidden flex-shrink-0 cursor-pointer"
                @click="goToProduct(item.productId)"
              >
                <img :src="item.image" :alt="item.name" class="w-full h-full object-cover" />
              </div>

              <!-- 商品資訊 -->
              <div class="flex-1 min-w-0">
                <h3
                  class="font-semibold text-neutral-900 mb-1 cursor-pointer hover:text-sage-600 transition-colors"
                  @click="goToProduct(item.productId)"
                >
                  {{ item.name }}
                </h3>
                <p class="text-sm text-neutral-600 mb-2">{{ item.merchantName }}</p>
                <p class="text-lg font-bold text-terra-600">NT$ {{ item.price }}</p>
              </div>

              <!-- 數量控制 -->
              <div class="flex flex-col items-end space-y-2">
                <div class="flex items-center space-x-2">
                  <button
                    @click="updateQuantity(item.productId, item.quantity - 1)"
                    class="w-8 h-8 rounded border border-neutral-300 hover:bg-neutral-100 transition-colors flex items-center justify-center"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 12H4" />
                    </svg>
                  </button>
                  <span class="w-12 text-center font-medium">{{ item.quantity }}</span>
                  <button
                    @click="updateQuantity(item.productId, item.quantity + 1)"
                    class="w-8 h-8 rounded border border-neutral-300 hover:bg-neutral-100 transition-colors flex items-center justify-center"
                  >
                    <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                    </svg>
                  </button>
                </div>
                <p class="text-sm font-bold text-neutral-900">NT$ {{ item.price * item.quantity }}</p>
                <button
                  @click="removeItem(item.productId)"
                  class="text-sm text-red-600 hover:text-red-700 transition-colors"
                >
                  刪除
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 右側：結帳資訊 -->
      <div class="lg:col-span-1">
        <div class="card-nordic sticky top-6 space-y-4">
          <h2 class="text-xl font-bold text-neutral-900">訂單摘要</h2>

          <!-- 優惠券 -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-2">優惠券代碼</label>
            <div class="flex space-x-2">
              <Input
                v-model="couponCode"
                placeholder="輸入優惠券代碼"
                class="flex-1"
              />
              <Button variant="outline" @click="applyCoupon">
                使用
              </Button>
            </div>
          </div>

          <!-- 價格明細 -->
          <div class="border-t border-neutral-200 pt-4 space-y-3">
            <div class="flex justify-between text-neutral-700">
              <span>已選商品 ({{ selectedCount }})</span>
              <span>NT$ {{ selectedTotal }}</span>
            </div>
            <div class="flex justify-between text-neutral-700">
              <span>運費</span>
              <span class="text-green-600">免運費</span>
            </div>
            <div class="flex justify-between text-neutral-700">
              <span>優惠折扣</span>
              <span>-NT$ 0</span>
            </div>
            <div class="border-t border-neutral-200 pt-3 flex justify-between items-baseline">
              <span class="text-lg font-semibold text-neutral-900">總計</span>
              <span class="text-2xl font-bold text-terra-600">NT$ {{ selectedTotal }}</span>
            </div>
          </div>

          <!-- 結帳按鈕 -->
          <Button
            variant="primary"
            size="lg"
            class="w-full"
            @click="goToCheckout"
            :disabled="selectedItems.length === 0"
          >
            前往結帳 ({{ selectedCount }})
          </Button>

          <!-- 提示資訊 -->
          <div class="card-nordic bg-sage-50 text-sm text-sage-800">
            <svg class="w-5 h-5 inline mr-2" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd" />
            </svg>
            滿 NT$ 1,000 免運費
          </div>
        </div>
      </div>
    </div>

    <!-- 推薦商品 -->
    <div v-if="cartItems.length > 0" class="card-nordic">
      <h2 class="text-xl font-bold text-neutral-900 mb-4">您可能還喜歡</h2>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div v-for="i in 4" :key="i" class="cursor-pointer group">
          <div class="h-32 bg-neutral-200 rounded-lg mb-2 group-hover:opacity-80 transition-opacity"></div>
          <p class="text-sm text-neutral-700 group-hover:text-sage-600 transition-colors">推薦商品 {{ i }}</p>
          <p class="text-sm font-bold text-terra-600">NT$ 299</p>
        </div>
      </div>
    </div>
  </div>
</template>
