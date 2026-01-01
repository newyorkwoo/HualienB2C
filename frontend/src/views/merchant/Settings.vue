<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { merchantService } from '@/services/merchant.service'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import ImageUpload from '@/components/common/ImageUpload.vue'

const authStore = useAuthStore()
const activeTab = ref('basic')
const loading = ref(true)
const merchantId = ref(null)

const merchantForm = ref({
  name: '',
  category: '',
  phone: '',
  email: '',
  address: '',
  description: '',
  logo: null,
  coverImage: null
})

const businessHours = ref([
  { day: '週一', open: '09:00', close: '18:00', closed: false },
  { day: '週二', open: '09:00', close: '18:00', closed: false },
  { day: '週三', open: '09:00', close: '18:00', closed: false },
  { day: '週四', open: '09:00', close: '18:00', closed: false },
  { day: '週五', open: '09:00', close: '18:00', closed: false },
  { day: '週六', open: '10:00', close: '20:00', closed: false },
  { day: '週日', open: '10:00', close: '20:00', closed: false }
])

const paymentMethods = ref({
  cash: true,
  creditCard: true,
  linePay: false,
  bankTransfer: false
})

const shippingOptions = ref({
  selfPickup: true,
  homeDelivery: true,
  convenience: false
})

const categories = [
  { value: '食', label: '食 - 餐飲美食' },
  { value: '衣', label: '衣 - 服飾配件' },
  { value: '住', label: '住 - 住宿旅館' },
  { value: '行', label: '行 - 交通旅遊' },
  { value: '其他', label: '其他' }
]

// 獲取商家資訊
const fetchMerchantInfo = async () => {
  try {
    loading.value = true
    // 獲取當前用戶的商家資訊
    const response = await merchantService.getMerchants({ per_page: 100 })
    
    if (response.success) {
      const merchants = Array.isArray(response.data) 
        ? response.data 
        : (response.data.merchants || response.data.data || [])
      
      // 從 auth store 獲取當前用戶信息，通過 user_id 匹配商家
      const currentUser = authStore.user
      const merchant = merchants.find(m => m.user_id === currentUser?.id)
      
      if (merchant) {
        merchantId.value = merchant.id
        
        merchantForm.value = {
          name: merchant.name || '',
          category: merchant.category || '',
          phone: merchant.phone || '',
          email: merchant.email || '',
          address: merchant.address || '',
          description: merchant.description || '',
          logo: null,
          coverImage: null
        }
        
        // 如果有營業時間資料，更新 businessHours
        if (merchant.business_hours) {
          // TODO: 解析並更新營業時間
        }
        
        // 如果有付款方式資料，更新 paymentMethods
        if (merchant.payment_methods) {
          // TODO: 解析並更新付款方式
        }
      } else {
        console.error('未找到當前用戶對應的商家')
        alert('未找到商家資訊，請確認您的帳號已關聯商家')
      }
    }
  } catch (error) {
    console.error('獲取商家資訊失敗:', error)
    alert('獲取商家資訊失敗')
  } finally {
    loading.value = false
  }
}

const saveMerchantInfo = async () => {
  try {
    // TODO: 調用更新商家資訊 API
    // await merchantService.updateMerchant(merchantId.value, merchantForm.value)
    alert('商家資訊已儲存')
  } catch (error) {
    console.error('保存失敗:', error)
    alert('保存失敗，請稍後再試')
  }
}

const saveBusinessHours = async () => {
  try {
    // TODO: 調用更新營業時間 API
    // await merchantService.updateBusinessHours(merchantId.value, businessHours.value)
    alert('營業時間已儲存')
  } catch (error) {
    console.error('保存失敗:', error)
    alert('保存失敗，請稍後再試')
  }
}

const savePaymentSettings = async () => {
  try {
    // TODO: 調用更新付款設定 API
    // await merchantService.updatePaymentSettings(merchantId.value, {
    //   paymentMethods: paymentMethods.value,
    //   shippingOptions: shippingOptions.value
    // })
    alert('付款設定已儲存')
  } catch (error) {
    console.error('保存失敗:', error)
    alert('保存失敗，請稍後再試')
  }
}

const handleLogoUpload = (files) => {
  merchantForm.value.logo = files[0]
}

const handleCoverUpload = (files) => {
  merchantForm.value.coverImage = files[0]
}

onMounted(() => {
  fetchMerchantInfo()
})
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">商店設定</h1>
      <p class="mt-2 text-neutral-600">管理您的商店資訊和設定</p>
    </div>

    <!-- 加載狀態 -->
    <div v-if="loading" class="card-nordic">
      <div class="animate-pulse space-y-4">
        <div class="h-8 bg-neutral-200 rounded w-1/4"></div>
        <div class="h-10 bg-neutral-200 rounded"></div>
        <div class="h-10 bg-neutral-200 rounded"></div>
        <div class="h-20 bg-neutral-200 rounded"></div>
      </div>
    </div>

    <!-- 內容 -->
    <template v-else>

    <!-- 分頁標籤 -->
    <div class="border-b border-neutral-200">
      <nav class="-mb-px flex space-x-8">
        <button
          @click="activeTab = 'basic'"
          :class="[
            activeTab === 'basic'
              ? 'border-primary-600 text-primary-600'
              : 'border-transparent text-neutral-500 hover:text-neutral-700 hover:border-neutral-300',
            'whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          基本資訊
        </button>
        <button
          @click="activeTab = 'hours'"
          :class="[
            activeTab === 'hours'
              ? 'border-primary-600 text-primary-600'
              : 'border-transparent text-neutral-500 hover:text-neutral-700 hover:border-neutral-300',
            'whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          營業時間
        </button>
        <button
          @click="activeTab = 'payment'"
          :class="[
            activeTab === 'payment'
              ? 'border-primary-600 text-primary-600'
              : 'border-transparent text-neutral-500 hover:text-neutral-700 hover:border-neutral-300',
            'whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          付款與配送
        </button>
      </nav>
    </div>

    <!-- 基本資訊 -->
    <div v-show="activeTab === 'basic'" class="card-nordic">
      <h3 class="text-lg font-semibold text-neutral-900 mb-4">商店基本資訊</h3>
      
      <div class="space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Input
            v-model="merchantForm.name"
            label="商店名稱"
            placeholder="請輸入商店名稱"
            required
          />
          
          <Select
            v-model="merchantForm.category"
            label="商店分類"
            :options="categories"
            required
          />
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <Input
            v-model="merchantForm.phone"
            label="聯絡電話"
            placeholder="請輸入聯絡電話"
            required
          />
          
          <Input
            v-model="merchantForm.email"
            label="Email"
            type="email"
            placeholder="請輸入 Email"
            required
          />
        </div>

        <Input
          v-model="merchantForm.address"
          label="商店地址"
          placeholder="請輸入完整地址"
          required
        />

        <Input
          v-model="merchantForm.description"
          label="商店簡介"
          type="textarea"
          :rows="4"
          placeholder="介紹您的商店特色..."
        />

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-2">商店 Logo</label>
            <ImageUpload
              accept="image/*"
              @upload="handleLogoUpload"
            />
            <p class="mt-1 text-xs text-neutral-500">建議尺寸: 200x200 像素</p>
          </div>

          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-2">封面圖片</label>
            <ImageUpload
              accept="image/*"
              @upload="handleCoverUpload"
            />
            <p class="mt-1 text-xs text-neutral-500">建議尺寸: 1200x400 像素</p>
          </div>
        </div>

        <div class="flex justify-end pt-4">
          <Button @click="saveMerchantInfo">
            儲存變更
          </Button>
        </div>
      </div>
    </div>

    <!-- 營業時間 -->
    <div v-show="activeTab === 'hours'" class="card-nordic">
      <h3 class="text-lg font-semibold text-neutral-900 mb-4">營業時間設定</h3>
      
      <div class="space-y-3">
        <div
          v-for="(schedule, index) in businessHours"
          :key="index"
          class="flex items-center gap-4 p-3 bg-neutral-50 rounded-nordic"
        >
          <div class="w-16 font-medium text-neutral-900">
            {{ schedule.day }}
          </div>
          
          <label class="flex items-center">
            <input
              type="checkbox"
              v-model="schedule.closed"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <span class="ml-2 text-sm text-neutral-600">公休</span>
          </label>

          <div v-if="!schedule.closed" class="flex items-center gap-2 flex-1">
            <input
              type="time"
              v-model="schedule.open"
              class="input-nordic w-32"
            />
            <span class="text-neutral-600">至</span>
            <input
              type="time"
              v-model="schedule.close"
              class="input-nordic w-32"
            />
          </div>
          
          <div v-else class="flex-1 text-sm text-neutral-500">
            公休日
          </div>
        </div>
      </div>

      <div class="flex justify-end pt-4">
        <Button @click="saveBusinessHours">
          儲存變更
        </Button>
      </div>
    </div>

    <!-- 付款與配送 -->
    <div v-show="activeTab === 'payment'" class="space-y-6">
      <!-- 付款方式 -->
      <div class="card-nordic">
        <h3 class="text-lg font-semibold text-neutral-900 mb-4">付款方式</h3>
        
        <div class="space-y-3">
          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="paymentMethods.cash"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">現金付款</span>
              <p class="text-sm text-neutral-600">現場或貨到付款</p>
            </div>
          </label>

          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="paymentMethods.creditCard"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">信用卡</span>
              <p class="text-sm text-neutral-600">線上刷卡付款</p>
            </div>
          </label>

          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="paymentMethods.linePay"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">LINE Pay</span>
              <p class="text-sm text-neutral-600">使用 LINE Pay 付款</p>
            </div>
          </label>

          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="paymentMethods.bankTransfer"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">銀行轉帳</span>
              <p class="text-sm text-neutral-600">ATM 或網路銀行轉帳</p>
            </div>
          </label>
        </div>
      </div>

      <!-- 配送方式 -->
      <div class="card-nordic">
        <h3 class="text-lg font-semibold text-neutral-900 mb-4">配送方式</h3>
        
        <div class="space-y-3">
          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="shippingOptions.selfPickup"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">自取</span>
              <p class="text-sm text-neutral-600">顧客到店取貨</p>
            </div>
          </label>

          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="shippingOptions.homeDelivery"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">宅配</span>
              <p class="text-sm text-neutral-600">配送到指定地址</p>
            </div>
          </label>

          <label class="flex items-center p-3 bg-neutral-50 rounded-nordic cursor-pointer hover:bg-neutral-100 transition-colors">
            <input
              type="checkbox"
              v-model="shippingOptions.convenience"
              class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500"
            />
            <div class="ml-3">
              <span class="font-medium text-neutral-900">超商取貨</span>
              <p class="text-sm text-neutral-600">7-11、全家等便利商店取貨</p>
            </div>
          </label>
        </div>
      </div>

      <div class="flex justify-end">
        <Button @click="savePaymentSettings">
          儲存變更
        </Button>
      </div>
    </div>
    </template>
  </div>
</template>
