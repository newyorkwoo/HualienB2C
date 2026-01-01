<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'

const router = useRouter()

const searchQuery = ref('')
const statusFilter = ref('')

const statusOptions = [
  { value: '', label: '全部訂單' },
  { value: 'pending', label: '待處理' },
  { value: 'processing', label: '處理中' },
  { value: 'shipping', label: '配送中' },
  { value: 'completed', label: '已完成' },
  { value: 'cancelled', label: '已取消' }
]

const orders = ref([
  {
    id: '20240129001',
    date: '2024-01-29 14:30',
    merchant: '花蓮美食小舖',
    items: [
      { name: '花蓮麻糬禮盒', quantity: 2, price: 350 }
    ],
    total: 700,
    status: 'shipping',
    shippingMethod: '宅配到府',
    paymentMethod: '信用卡'
  },
  {
    id: '20240128002',
    date: '2024-01-28 10:15',
    merchant: '手作工藝坊',
    items: [
      { name: '手工編織包', quantity: 1, price: 680 },
      { name: '木雕小物', quantity: 3, price: 180 }
    ],
    total: 1220,
    status: 'completed',
    shippingMethod: '超商取貨',
    paymentMethod: 'LINE Pay'
  },
  {
    id: '20240127003',
    date: '2024-01-27 16:45',
    merchant: '在地服飾店',
    items: [
      { name: '休閒襯衫', quantity: 2, price: 890 }
    ],
    total: 1780,
    status: 'processing',
    shippingMethod: '宅配到府',
    paymentMethod: '貨到付款'
  },
  {
    id: '20240126004',
    date: '2024-01-26 09:20',
    merchant: '有機農場直送',
    items: [
      { name: '有機蔬菜箱', quantity: 1, price: 450 }
    ],
    total: 450,
    status: 'pending',
    shippingMethod: '門市自取',
    paymentMethod: '銀行轉帳'
  }
])

const filteredOrders = computed(() => {
  let result = orders.value
  
  if (searchQuery.value) {
    result = result.filter(order => 
      order.id.includes(searchQuery.value) ||
      order.merchant.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  }
  
  if (statusFilter.value) {
    result = result.filter(order => order.status === statusFilter.value)
  }
  
  return result
})

const getStatusColor = (status) => {
  const colors = {
    'pending': 'bg-yellow-100 text-yellow-800',
    'processing': 'bg-blue-100 text-blue-800',
    'shipping': 'bg-purple-100 text-purple-800',
    'completed': 'bg-green-100 text-green-800',
    'cancelled': 'bg-red-100 text-red-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}

const getStatusText = (status) => {
  const texts = {
    'pending': '待處理',
    'processing': '處理中',
    'shipping': '配送中',
    'completed': '已完成',
    'cancelled': '已取消'
  }
  return texts[status] || status
}

const goToOrderDetail = (orderId) => {
  router.push(`/order/${orderId}`)
}

const cancelOrder = (order) => {
  if (confirm(`確定要取消訂單 ${order.id} 嗎？`)) {
    order.status = 'cancelled'
  }
}

const reorder = (order) => {
  // 實際應用時將商品加回購物車
  alert('商品已加入購物車')
  router.push('/cart')
}
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">我的訂單</h1>
      <p class="mt-2 text-neutral-600">查看和管理您的所有訂單</p>
    </div>

    <!-- 搜尋和篩選 -->
    <div class="card-nordic">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Input
          v-model="searchQuery"
          placeholder="搜尋訂單編號或商家名稱..."
        />
        <Select
          v-model="statusFilter"
          :options="statusOptions"
        />
      </div>
    </div>

    <!-- 訂單列表 -->
    <div v-if="filteredOrders.length === 0" class="card-nordic text-center py-12">
      <svg class="w-16 h-16 mx-auto text-neutral-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
      </svg>
      <p class="text-lg text-neutral-600">找不到相關訂單</p>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="order in filteredOrders"
        :key="order.id"
        class="card-nordic"
      >
        <!-- 訂單標題 -->
        <div class="flex items-center justify-between pb-4 border-b border-neutral-200">
          <div class="flex items-center space-x-4">
            <div>
              <p class="text-sm text-neutral-600">訂單編號</p>
              <p class="font-semibold text-neutral-900">{{ order.id }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">下單時間</p>
              <p class="font-medium text-neutral-900">{{ order.date }}</p>
            </div>
          </div>
          <span :class="['px-3 py-1 text-sm font-medium rounded-full', getStatusColor(order.status)]">
            {{ getStatusText(order.status) }}
          </span>
        </div>

        <!-- 訂單內容 -->
        <div class="py-4">
          <div class="flex items-start justify-between mb-3">
            <div class="flex items-center space-x-2">
              <svg class="w-5 h-5 text-sage-600" fill="currentColor" viewBox="0 0 20 20">
                <path fill-rule="evenodd" d="M10 2a4 4 0 00-4 4v1H5a1 1 0 00-.994.89l-1 9A1 1 0 004 18h12a1 1 0 00.994-1.11l-1-9A1 1 0 0015 7h-1V6a4 4 0 00-4-4zm2 5V6a2 2 0 10-4 0v1h4zm-6 3a1 1 0 112 0 1 1 0 01-2 0zm7-1a1 1 0 100 2 1 1 0 000-2z" clip-rule="evenodd" />
              </svg>
              <span class="font-medium text-neutral-900">{{ order.merchant }}</span>
            </div>
            <button
              @click="goToOrderDetail(order.id)"
              class="text-sage-600 hover:text-sage-700 transition-colors text-sm font-medium"
            >
              查看詳情 →
            </button>
          </div>

          <div class="space-y-2">
            <div
              v-for="(item, index) in order.items"
              :key="index"
              class="flex items-center justify-between text-sm"
            >
              <span class="text-neutral-700">{{ item.name }} x {{ item.quantity }}</span>
              <span class="text-neutral-900 font-medium">NT$ {{ item.price * item.quantity }}</span>
            </div>
          </div>

          <div class="flex items-center justify-between mt-4 pt-4 border-t border-neutral-100">
            <div class="flex items-center space-x-6 text-sm text-neutral-600">
              <span>配送：{{ order.shippingMethod }}</span>
              <span>付款：{{ order.paymentMethod }}</span>
            </div>
            <div class="text-right">
              <p class="text-sm text-neutral-600">訂單總額</p>
              <p class="text-xl font-bold text-terra-600">NT$ {{ order.total }}</p>
            </div>
          </div>
        </div>

        <!-- 操作按鈕 -->
        <div class="flex items-center justify-end space-x-3 pt-4 border-t border-neutral-200">
          <Button
            v-if="order.status === 'pending' || order.status === 'processing'"
            size="sm"
            variant="outline"
            @click="cancelOrder(order)"
          >
            取消訂單
          </Button>
          <Button
            v-if="order.status === 'completed'"
            size="sm"
            variant="outline"
            @click="reorder(order)"
          >
            再次購買
          </Button>
          <Button
            size="sm"
            variant="primary"
            @click="goToOrderDetail(order.id)"
          >
            訂單詳情
          </Button>
        </div>
      </div>
    </div>
  </div>
</template>
