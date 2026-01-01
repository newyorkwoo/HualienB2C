<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useCartStore } from '@/stores/cart'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'

const router = useRouter()
const cartStore = useCartStore()

const currentStep = ref(1) // 1: 確認訂單, 2: 填寫資料, 3: 付款方式, 4: 完成

const orderForm = ref({
  // 收件人資訊
  receiverName: '',
  receiverPhone: '',
  receiverEmail: '',
  
  // 配送資訊
  shippingMethod: 'home', // 'home', 'store', 'pickup'
  city: '',
  district: '',
  address: '',
  
  // 付款資訊
  paymentMethod: 'credit', // 'credit', 'line_pay', 'cash', 'bank'
  
  // 備註
  note: ''
})

const shippingMethods = [
  { value: 'home', label: '宅配到府', fee: 0 },
  { value: 'store', label: '超商取貨', fee: 0 },
  { value: 'pickup', label: '門市自取', fee: 0 }
]

const paymentMethods = [
  { value: 'credit', label: '信用卡', icon: '💳' },
  { value: 'line_pay', label: 'LINE Pay', icon: '💚' },
  { value: 'cash', label: '貨到付款', icon: '💵' },
  { value: 'bank', label: '銀行轉帳', icon: '🏦' }
]

const cities = [
  { value: '', label: '選擇縣市' },
  { value: '台北市', label: '台北市' },
  { value: '新北市', label: '新北市' },
  { value: '花蓮縣', label: '花蓮縣' },
  { value: '台東縣', label: '台東縣' }
]

const cartItems = computed(() => cartStore.items)

const subtotal = computed(() => {
  return cartItems.value.reduce((sum, item) => sum + item.price * item.quantity, 0)
})

const shippingFee = computed(() => {
  const method = shippingMethods.find(m => m.value === orderForm.value.shippingMethod)
  return method ? method.fee : 0
})

const total = computed(() => subtotal.value + shippingFee.value)

const validateStep1 = () => {
  if (cartItems.value.length === 0) {
    alert('購物車是空的')
    return false
  }
  return true
}

const validateStep2 = () => {
  if (!orderForm.value.receiverName.trim()) {
    alert('請填寫收件人姓名')
    return false
  }
  if (!orderForm.value.receiverPhone.trim()) {
    alert('請填寫收件人電話')
    return false
  }
  if (orderForm.value.shippingMethod === 'home') {
    if (!orderForm.value.city || !orderForm.value.address.trim()) {
      alert('請填寫完整配送地址')
      return false
    }
  }
  return true
}

const nextStep = () => {
  if (currentStep.value === 1 && !validateStep1()) return
  if (currentStep.value === 2 && !validateStep2()) return
  
  if (currentStep.value < 4) {
    currentStep.value++
  }
}

const prevStep = () => {
  if (currentStep.value > 1) {
    currentStep.value--
  }
}

const submitOrder = () => {
  // 實際應用時呼叫 API 建立訂單
  currentStep.value = 4
  
  // 清空購物車
  cartStore.clearCart()
  
  // 3秒後跳轉到訂單列表
  setTimeout(() => {
    router.push('/orders')
  }, 3000)
}
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">結帳</h1>
      <p class="mt-2 text-neutral-600">請確認訂單資訊並完成付款</p>
    </div>

    <!-- 步驟指示器 -->
    <div class="card-nordic">
      <div class="flex items-center justify-between">
        <div
          v-for="step in 4"
          :key="step"
          class="flex items-center flex-1"
        >
          <div class="flex flex-col items-center flex-1">
            <div
              :class="[
                'w-10 h-10 rounded-full flex items-center justify-center font-semibold transition-colors',
                step <= currentStep ? 'bg-sage-600 text-white' : 'bg-neutral-200 text-neutral-600'
              ]"
            >
              {{ step }}
            </div>
            <span
              :class="[
                'mt-2 text-sm',
                step <= currentStep ? 'text-sage-600 font-medium' : 'text-neutral-600'
              ]"
            >
              {{
                step === 1 ? '確認訂單' :
                step === 2 ? '填寫資料' :
                step === 3 ? '付款方式' : '完成'
              }}
            </span>
          </div>
          <div
            v-if="step < 4"
            :class="[
              'flex-1 h-1 mx-4',
              step < currentStep ? 'bg-sage-600' : 'bg-neutral-200'
            ]"
          ></div>
        </div>
      </div>
    </div>

    <!-- 步驟 1: 確認訂單 -->
    <div v-if="currentStep === 1" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <div class="lg:col-span-2 space-y-4">
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">訂單商品</h2>
          <div class="space-y-3">
            <div
              v-for="item in cartItems"
              :key="item.productId"
              class="flex items-start space-x-4 pb-4 border-b border-neutral-100 last:border-0"
            >
              <img :src="item.image" :alt="item.name" class="w-20 h-20 rounded-lg object-cover" />
              <div class="flex-1">
                <h3 class="font-semibold text-neutral-900">{{ item.name }}</h3>
                <p class="text-sm text-neutral-600">{{ item.merchantName }}</p>
                <p class="text-sm text-neutral-600 mt-1">數量：{{ item.quantity }}</p>
              </div>
              <div class="text-right">
                <p class="font-bold text-terra-600">NT$ {{ item.price * item.quantity }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div>
        <div class="card-nordic sticky top-6">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">訂單摘要</h2>
          <div class="space-y-3">
            <div class="flex justify-between text-neutral-700">
              <span>商品小計</span>
              <span>NT$ {{ subtotal }}</span>
            </div>
            <div class="flex justify-between text-neutral-700">
              <span>運費</span>
              <span class="text-green-600">免運費</span>
            </div>
            <div class="border-t border-neutral-200 pt-3 flex justify-between items-baseline">
              <span class="text-lg font-semibold text-neutral-900">總計</span>
              <span class="text-2xl font-bold text-terra-600">NT$ {{ total }}</span>
            </div>
          </div>
          <Button variant="primary" size="lg" class="w-full mt-6" @click="nextStep">
            繼續結帳
          </Button>
        </div>
      </div>
    </div>

    <!-- 步驟 2: 填寫資料 -->
    <div v-if="currentStep === 2" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <div class="lg:col-span-2 space-y-6">
        <!-- 收件人資訊 -->
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">收件人資訊</h2>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-neutral-700 mb-2">姓名 *</label>
              <Input v-model="orderForm.receiverName" placeholder="請輸入收件人姓名" required />
            </div>
            <div>
              <label class="block text-sm font-medium text-neutral-700 mb-2">電話 *</label>
              <Input v-model="orderForm.receiverPhone" placeholder="請輸入手機號碼" required />
            </div>
            <div class="md:col-span-2">
              <label class="block text-sm font-medium text-neutral-700 mb-2">Email</label>
              <Input v-model="orderForm.receiverEmail" type="email" placeholder="請輸入電子郵件" />
            </div>
          </div>
        </div>

        <!-- 配送方式 -->
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">配送方式</h2>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <label
              v-for="method in shippingMethods"
              :key="method.value"
              :class="[
                'card-nordic cursor-pointer transition-all',
                orderForm.shippingMethod === method.value ? 'border-2 border-sage-600 bg-sage-50' : 'border border-neutral-200'
              ]"
            >
              <input
                v-model="orderForm.shippingMethod"
                :value="method.value"
                type="radio"
                class="sr-only"
              />
              <div class="text-center">
                <p class="font-semibold text-neutral-900">{{ method.label }}</p>
                <p class="text-sm text-neutral-600 mt-1">
                  {{ method.fee === 0 ? '免運費' : `NT$ ${method.fee}` }}
                </p>
              </div>
            </label>
          </div>
        </div>

        <!-- 配送地址 -->
        <div v-if="orderForm.shippingMethod === 'home'" class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">配送地址</h2>
          <div class="space-y-4">
            <div class="grid grid-cols-2 gap-4">
              <Select v-model="orderForm.city" :options="cities" />
              <Input v-model="orderForm.district" placeholder="區/鄉鎮" />
            </div>
            <Input v-model="orderForm.address" placeholder="詳細地址" />
          </div>
        </div>

        <!-- 訂單備註 -->
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">訂單備註</h2>
          <Input
            v-model="orderForm.note"
            type="textarea"
            :rows="3"
            placeholder="如有特殊需求請在此說明..."
          />
        </div>
      </div>

      <div>
        <div class="card-nordic sticky top-6">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">訂單摘要</h2>
          <div class="space-y-3">
            <div class="flex justify-between text-neutral-700">
              <span>商品小計</span>
              <span>NT$ {{ subtotal }}</span>
            </div>
            <div class="flex justify-between text-neutral-700">
              <span>運費</span>
              <span>NT$ {{ shippingFee }}</span>
            </div>
            <div class="border-t border-neutral-200 pt-3 flex justify-between items-baseline">
              <span class="text-lg font-semibold text-neutral-900">總計</span>
              <span class="text-2xl font-bold text-terra-600">NT$ {{ total }}</span>
            </div>
          </div>
          <div class="space-y-3 mt-6">
            <Button variant="primary" size="lg" class="w-full" @click="nextStep">
              下一步
            </Button>
            <Button variant="outline" size="lg" class="w-full" @click="prevStep">
              上一步
            </Button>
          </div>
        </div>
      </div>
    </div>

    <!-- 步驟 3: 付款方式 -->
    <div v-if="currentStep === 3" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <div class="lg:col-span-2">
        <div class="card-nordic">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">選擇付款方式</h2>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <label
              v-for="method in paymentMethods"
              :key="method.value"
              :class="[
                'card-nordic cursor-pointer transition-all',
                orderForm.paymentMethod === method.value ? 'border-2 border-sage-600 bg-sage-50' : 'border border-neutral-200'
              ]"
            >
              <input
                v-model="orderForm.paymentMethod"
                :value="method.value"
                type="radio"
                class="sr-only"
              />
              <div class="flex items-center space-x-3">
                <span class="text-3xl">{{ method.icon }}</span>
                <span class="font-semibold text-neutral-900">{{ method.label }}</span>
              </div>
            </label>
          </div>

          <div class="card-nordic bg-yellow-50 mt-6">
            <p class="text-sm text-yellow-800">
              <strong>提醒：</strong>
              <span v-if="orderForm.paymentMethod === 'bank'">
                選擇銀行轉帳後，將提供匯款資訊，請於3天內完成付款。
              </span>
              <span v-else-if="orderForm.paymentMethod === 'cash'">
                選擇貨到付款將收取額外手續費 NT$ 30。
              </span>
              <span v-else>
                訂單成立後將導向至付款頁面。
              </span>
            </p>
          </div>
        </div>
      </div>

      <div>
        <div class="card-nordic sticky top-6">
          <h2 class="text-xl font-bold text-neutral-900 mb-4">訂單摘要</h2>
          <div class="space-y-3">
            <div class="flex justify-between text-neutral-700">
              <span>商品小計</span>
              <span>NT$ {{ subtotal }}</span>
            </div>
            <div class="flex justify-between text-neutral-700">
              <span>運費</span>
              <span>NT$ {{ shippingFee }}</span>
            </div>
            <div class="border-t border-neutral-200 pt-3 flex justify-between items-baseline">
              <span class="text-lg font-semibold text-neutral-900">總計</span>
              <span class="text-2xl font-bold text-terra-600">NT$ {{ total }}</span>
            </div>
          </div>
          <div class="space-y-3 mt-6">
            <Button variant="primary" size="lg" class="w-full" @click="submitOrder">
              確認送出訂單
            </Button>
            <Button variant="outline" size="lg" class="w-full" @click="prevStep">
              上一步
            </Button>
          </div>
        </div>
      </div>
    </div>

    <!-- 步驟 4: 完成 -->
    <div v-if="currentStep === 4" class="card-nordic text-center py-12">
      <svg class="w-24 h-24 mx-auto text-green-600 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
      <h2 class="text-3xl font-bold text-neutral-900 mb-2">訂單建立成功！</h2>
      <p class="text-lg text-neutral-600 mb-6">感謝您的購買，我們將盡快為您處理訂單</p>
      <div class="card-nordic bg-sage-50 max-w-md mx-auto mb-6">
        <div class="space-y-2 text-left">
          <div class="flex justify-between">
            <span class="text-neutral-700">訂單編號</span>
            <span class="font-semibold text-neutral-900">#20240129001</span>
          </div>
          <div class="flex justify-between">
            <span class="text-neutral-700">訂單金額</span>
            <span class="font-semibold text-terra-600">NT$ {{ total }}</span>
          </div>
          <div class="flex justify-between">
            <span class="text-neutral-700">付款方式</span>
            <span class="font-semibold text-neutral-900">
              {{ paymentMethods.find(m => m.value === orderForm.paymentMethod)?.label }}
            </span>
          </div>
        </div>
      </div>
      <div class="space-x-3">
        <Button variant="primary" @click="router.push('/orders')">
          查看訂單
        </Button>
        <Button variant="outline" @click="router.push('/merchants')">
          繼續購物
        </Button>
      </div>
      <p class="text-sm text-neutral-500 mt-4">將在 3 秒後自動跳轉到訂單列表...</p>
    </div>
  </div>
</template>
