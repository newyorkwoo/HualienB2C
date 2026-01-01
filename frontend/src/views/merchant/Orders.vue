<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { merchantService } from '@/services/merchant.service'
import { orderService } from '@/services/order.service'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import Modal from '@/components/common/Modal.vue'
import Table from '@/components/common/Table.vue'
import Pagination from '@/components/common/Pagination.vue'

const loading = ref(true)
const searchQuery = ref('')
const statusFilter = ref('')
const showOrderDetailModal = ref(false)
const selectedOrder = ref(null)
const merchantId = ref(null)

const statusOptions = [
  { value: '', label: '全部狀態' },
  { value: 'pending', label: '待處理' },
  { value: 'processing', label: '處理中' },
  { value: 'shipping', label: '配送中' },
  { value: 'completed', label: '已完成' },
  { value: 'cancelled', label: '已取消' }
]

const statusMap = {
  'pending': '待處理',
  'processing': '處理中',
  'shipping': '配送中',
  'completed': '已完成',
  'cancelled': '已取消'
}

const orders = ref([])

const tableColumns = [
  { key: 'id', label: '訂單編號' },
  { key: 'customer', label: '客戶' },
  { key: 'total', label: '金額' },
  { key: 'status', label: '狀態' },
  { key: 'createdAt', label: '訂單時間' },
  { key: 'actions', label: '操作' }
]

const currentPage = ref(1)
const itemsPerPage = 10
const totalPages = computed(() => Math.ceil(filteredOrders.value.length / itemsPerPage))

const filteredOrders = computed(() => {
  let result = orders.value
  
  if (searchQuery.value) {
    result = result.filter(o => 
      o.id.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      o.customer.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  }
  
  if (statusFilter.value) {
    result = result.filter(o => o.status === statusFilter.value)
  }
  
  return result
})

const paginatedOrders = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return filteredOrders.value.slice(start, end)
})

const getStatusColor = (status) => {
  const colors = {
    '待處理': 'bg-yellow-100 text-yellow-800',
    '處理中': 'bg-blue-100 text-blue-800',
    '配送中': 'bg-purple-100 text-purple-800',
    '已完成': 'bg-green-100 text-green-800',
    '已取消': 'bg-red-100 text-red-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}

const viewOrderDetail = (order) => {
  selectedOrder.value = order
  showOrderDetailModal.value = true
}

const updateOrderStatus = (newStatus) => {
  if (selectedOrder.value) {
    const order = orders.value.find(o => o.id === selectedOrder.value.id)
    if (order) {
      order.status = newStatus
      showOrderDetailModal.value = false
    }
  }
}

const statsData = computed(() => {
  return {
    pending: orders.value.filter(o => o.status === '待處理').length,
    processing: orders.value.filter(o => o.status === '處理中').length,
    shipping: orders.value.filter(o => o.status === '配送中').length,
    completed: orders.value.filter(o => o.status === '已完成').length
  }
})

// 獲取當前商家的訂單
const fetchOrders = async () => {
  try {
    loading.value = true
    
    // 獲取當前商家 ID
    const authStore = useAuthStore()
    const currentUser = authStore.user
    
    const merchantResponse = await merchantService.getMerchants({ per_page: 100 })
    if (merchantResponse.success) {
      const merchants = Array.isArray(merchantResponse.data)
        ? merchantResponse.data
        : (merchantResponse.data.merchants || merchantResponse.data.data || [])
      
      const currentMerchant = merchants.find(m => m.user_id === currentUser?.id)
      
      if (currentMerchant) {
        merchantId.value = currentMerchant.id
        
        // 獲取該商家的訂單
        const ordersResponse = await orderService.getOrders({ 
          merchant_id: merchantId.value,
          per_page: 100
        })
        
        if (ordersResponse.success) {
          const rawOrders = Array.isArray(ordersResponse.data)
            ? ordersResponse.data
            : (ordersResponse.data.orders || [])
          
          // 轉換訂單數據格式
          orders.value = rawOrders.map(o => ({
            id: o.order_number || `#${o.id}`,
            customer: o.customer_name || o.user?.username || '未知',
            phone: o.shipping_phone || o.user?.phone || '',
            items: o.items || [],
            total: o.total_amount,
            status: statusMap[o.status] || o.status,
            createdAt: new Date(o.created_at).toLocaleString('zh-TW', { 
              year: 'numeric', 
              month: '2-digit', 
              day: '2-digit',
              hour: '2-digit',
              minute: '2-digit'
            }),
            address: o.shipping_address || '',
            rawStatus: o.status
          }))
        }
      } else {
        alert('未找到商家資訊')
      }
    }
  } catch (error) {
    console.error('獲取訂單列表失敗:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchOrders()
})
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">訂單管理</h1>
      <p class="mt-2 text-neutral-600">查看和處理您的訂單</p>
    </div>

    <!-- 統計卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">待處理</p>
            <p class="text-2xl font-bold text-yellow-600 mt-1">{{ statsData.pending }}</p>
          </div>
          <div class="p-3 bg-yellow-100 rounded-full">
            <svg class="w-6 h-6 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">處理中</p>
            <p class="text-2xl font-bold text-blue-600 mt-1">{{ statsData.processing }}</p>
          </div>
          <div class="p-3 bg-blue-100 rounded-full">
            <svg class="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">配送中</p>
            <p class="text-2xl font-bold text-purple-600 mt-1">{{ statsData.shipping }}</p>
          </div>
          <div class="p-3 bg-purple-100 rounded-full">
            <svg class="w-6 h-6 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path d="M9 17a2 2 0 11-4 0 2 2 0 014 0zM19 17a2 2 0 11-4 0 2 2 0 014 0z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16V6a1 1 0 00-1-1H4a1 1 0 00-1 1v10a1 1 0 001 1h1m8-1a1 1 0 01-1 1H9m4-1V8a1 1 0 011-1h2.586a1 1 0 01.707.293l3.414 3.414a1 1 0 01.293.707V16a1 1 0 01-1 1h-1m-6-1a1 1 0 001 1h1M5 17a2 2 0 104 0m-4 0a2 2 0 114 0m6 0a2 2 0 104 0m-4 0a2 2 0 114 0" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">已完成</p>
            <p class="text-2xl font-bold text-green-600 mt-1">{{ statsData.completed }}</p>
          </div>
          <div class="p-3 bg-green-100 rounded-full">
            <svg class="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
        </div>
      </div>
    </div>

    <!-- 搜尋和篩選 -->
    <div class="card-nordic">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Input
          v-model="searchQuery"
          placeholder="搜尋訂單編號或客戶名稱..."
        />
        <Select
          v-model="statusFilter"
          :options="statusOptions"
        />
      </div>
    </div>

    <!-- 訂單列表 -->
    <Table :columns="tableColumns" :data="paginatedOrders">
      <template #cell-id="{ value }">
        <span class="font-medium text-primary-600">{{ value }}</span>
      </template>
      <template #cell-total="{ value }">
        <span class="font-semibold">NT$ {{ value }}</span>
      </template>
      <template #cell-status="{ value }">
        <span :class="['px-2 py-1 text-xs font-medium rounded-full', getStatusColor(value)]">
          {{ value }}
        </span>
      </template>
      <template #cell-actions="{ row }">
        <Button size="sm" variant="outline" @click.stop="viewOrderDetail(row)">
          查看詳情
        </Button>
      </template>
    </Table>

    <!-- 分頁 -->
    <Pagination
      v-if="totalPages > 1"
      :current-page="currentPage"
      :total-pages="totalPages"
      :total="filteredOrders.length"
      :per-page="itemsPerPage"
      @page-change="currentPage = $event"
    />

    <!-- 訂單詳情 Modal -->
    <Modal
      v-model="showOrderDetailModal"
      title="訂單詳情"
      size="lg"
    >
      <div v-if="selectedOrder" class="space-y-4">
        <!-- 訂單資訊 -->
        <div class="card-nordic bg-neutral-50">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <p class="text-sm text-neutral-600">訂單編號</p>
              <p class="font-semibold text-neutral-900">{{ selectedOrder.id }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">訂單狀態</p>
              <span :class="['inline-block px-2 py-1 text-xs font-medium rounded-full', getStatusColor(selectedOrder.status)]">
                {{ selectedOrder.status }}
              </span>
            </div>
            <div>
              <p class="text-sm text-neutral-600">客戶姓名</p>
              <p class="font-semibold text-neutral-900">{{ selectedOrder.customer }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">聯絡電話</p>
              <p class="font-semibold text-neutral-900">{{ selectedOrder.phone }}</p>
            </div>
            <div class="col-span-2">
              <p class="text-sm text-neutral-600">配送地址</p>
              <p class="font-semibold text-neutral-900">{{ selectedOrder.address }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">訂單時間</p>
              <p class="font-semibold text-neutral-900">{{ selectedOrder.createdAt }}</p>
            </div>
          </div>
        </div>

        <!-- 商品列表 -->
        <div>
          <h4 class="font-semibold text-neutral-900 mb-3">訂單商品</h4>
          <div class="space-y-2">
            <div
              v-for="(item, index) in selectedOrder.items"
              :key="index"
              class="flex justify-between items-center p-3 bg-neutral-50 rounded-nordic"
            >
              <div>
                <p class="font-medium text-neutral-900">{{ item.product }}</p>
                <p class="text-sm text-neutral-600">數量: {{ item.quantity }}</p>
              </div>
              <div class="text-right">
                <p class="font-semibold text-neutral-900">NT$ {{ item.price }}</p>
                <p class="text-sm text-neutral-600">小計: NT$ {{ item.price * item.quantity }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- 訂單總計 -->
        <div class="border-t border-neutral-200 pt-4">
          <div class="flex justify-between items-center">
            <span class="text-lg font-semibold text-neutral-900">訂單總額</span>
            <span class="text-2xl font-bold text-primary-600">NT$ {{ selectedOrder.total }}</span>
          </div>
        </div>

        <!-- 狀態更新按鈕 -->
        <div v-if="selectedOrder.status !== '已完成' && selectedOrder.status !== '已取消'" class="border-t border-neutral-200 pt-4">
          <p class="text-sm font-medium text-neutral-700 mb-3">更新訂單狀態</p>
          <div class="flex flex-wrap gap-2">
            <Button
              v-if="selectedOrder.status === '待處理'"
              size="sm"
              @click="updateOrderStatus('處理中')"
            >
              開始處理
            </Button>
            <Button
              v-if="selectedOrder.status === '處理中'"
              size="sm"
              @click="updateOrderStatus('配送中')"
            >
              開始配送
            </Button>
            <Button
              v-if="selectedOrder.status === '配送中'"
              size="sm"
              variant="success"
              @click="updateOrderStatus('已完成')"
            >
              完成訂單
            </Button>
            <Button
              size="sm"
              variant="danger"
              @click="updateOrderStatus('已取消')"
            >
              取消訂單
            </Button>
          </div>
        </div>
      </div>

      <template #footer>
        <div class="flex justify-end">
          <Button variant="outline" @click="showOrderDetailModal = false">
            關閉
          </Button>
        </div>
      </template>
    </Modal>
  </div>
</template>
