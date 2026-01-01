<script setup>
import { ref, computed, onMounted } from 'vue'
import { merchantService } from '@/services/merchant.service'
import productService from '@/services/product.service'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import Modal from '@/components/common/Modal.vue'
import Table from '@/components/common/Table.vue'
import Pagination from '@/components/common/Pagination.vue'

const loading = ref(true)
const searchQuery = ref('')
const statusFilter = ref('')
const showMerchantModal = ref(false)
const showRejectModal = ref(false)
const selectedMerchant = ref(null)
const rejectReason = ref('')

const statusOptions = [
  { value: '', label: '全部狀態' },
  { value: 'pending', label: '待審核' },
  { value: 'approved', label: '已通過' },
  { value: 'suspended', label: '已停用' },
  { value: 'rejected', label: '已拒絕' }
]

const merchants = ref([])

// 獲取商家列表
const fetchMerchants = async () => {
  try {
    loading.value = true
    const response = await merchantService.getMerchants({ per_page: 100 })
    
    if (response.success) {
      const merchantList = Array.isArray(response.data) 
        ? response.data 
        : (response.data.merchants || [])
      
      // 為每個商家獲取商品數量
      merchants.value = await Promise.all(
        merchantList.map(async (merchant) => {
          try {
            // 獲取該商家的商品數
            const productsResponse = await productService.getProducts({
              merchant_id: merchant.id,
              per_page: 1
            })
            
            const productCount = productsResponse.pagination?.total || 0
            
            return {
              id: merchant.id,
              name: merchant.name,
              owner: merchant.owner_name || '未提供',
              category: merchant.category || '未分類',
              phone: merchant.phone || '未提供',
              email: merchant.email || '未提供',
              address: merchant.address || '未提供',
              status: merchant.status || 'pending',
              appliedAt: new Date(merchant.created_at).toLocaleString('zh-TW'),
              products: productCount,
              orders: 0, // 需要訂單 API
              rating: merchant.rating || 0,
              description: merchant.description || '無描述'
            }
          } catch (error) {
            console.error(`獲取商家 ${merchant.id} 的商品數量失敗:`, error)
            return {
              id: merchant.id,
              name: merchant.name,
              owner: merchant.owner_name || '未提供',
              category: merchant.category || '未分類',
              phone: merchant.phone || '未提供',
              email: merchant.email || '未提供',
              address: merchant.address || '未提供',
              status: merchant.status || 'pending',
              appliedAt: new Date(merchant.created_at).toLocaleString('zh-TW'),
              products: 0,
              orders: 0,
              rating: merchant.rating || 0,
              description: merchant.description || '無描述'
            }
          }
        })
      )
    }
  } catch (error) {
    console.error('獲取商家列表失敗:', error)
  } finally {
    loading.value = false
  }
}

const tableColumns = [
  { key: 'name', label: '商家名稱' },
  { key: 'owner', label: '負責人' },
  { key: 'category', label: '分類' },
  { key: 'products', label: '商品數' },
  { key: 'orders', label: '訂單數' },
  { key: 'status', label: '狀態' },
  { key: 'actions', label: '操作' }
]

const currentPage = ref(1)
const itemsPerPage = 10
const totalPages = computed(() => Math.ceil(filteredMerchants.value.length / itemsPerPage))

const filteredMerchants = computed(() => {
  let result = merchants.value
  
  if (searchQuery.value) {
    result = result.filter(m => 
      m.name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      m.owner.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  }
  
  if (statusFilter.value) {
    result = result.filter(m => m.status === statusFilter.value)
  }
  
  return result
})

const paginatedMerchants = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return filteredMerchants.value.slice(start, end)
})

const statsData = computed(() => {
  return {
    pending: merchants.value.filter(m => m.status === 'pending').length,
    active: merchants.value.filter(m => m.status === 'approved' || m.status === 'active').length,
    suspended: merchants.value.filter(m => m.status === 'suspended').length,
    rejected: merchants.value.filter(m => m.status === 'rejected').length
  }
})

const getStatusColor = (status) => {
  const colors = {
    'pending': 'bg-yellow-100 text-yellow-800',
    'approved': 'bg-green-100 text-green-800',
    'active': 'bg-green-100 text-green-800',
    'suspended': 'bg-red-100 text-red-800',
    'rejected': 'bg-neutral-100 text-neutral-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}

const getStatusText = (status) => {
  const texts = {
    'pending': '待審核',
    'approved': '已通過',
    'active': '已通過',
    'suspended': '已停用',
    'rejected': '已拒絕'
  }
  return texts[status] || status
}

const viewMerchantDetail = (merchant) => {
  selectedMerchant.value = merchant
  showMerchantModal.value = true
}

const approveMerchant = async (merchant) => {
  if (confirm(`確定要通過「${merchant.name}」的申請嗎？`)) {
    try {
      // TODO: 調用後端 API
      // await adminService.approveMerchant(merchant.id)
      merchant.status = 'approved'
      showMerchantModal.value = false
      alert('審核通過成功！')
    } catch (error) {
      console.error('審核失敗:', error)
      alert('審核失敗，請稍後再試')
    }
  }
}

const openRejectModal = (merchant) => {
  selectedMerchant.value = merchant
  rejectReason.value = ''
  showRejectModal.value = true
}

const rejectMerchant = async () => {
  if (!rejectReason.value.trim()) {
    alert('請填寫拒絕原因')
    return
  }
  
  if (selectedMerchant.value) {
    try {
      // TODO: 調用後端 API
      // await adminService.rejectMerchant(selectedMerchant.value.id, rejectReason.value)
      selectedMerchant.value.status = 'rejected'
      showRejectModal.value = false
      showMerchantModal.value = false
      alert('已拒絕申請')
    } catch (error) {
      console.error('拒絕失敗:', error)
      alert('操作失敗，請稍後再試')
    }
  }
}

const suspendMerchant = async (merchant) => {
  const reason = prompt('請輸入停用原因：')
  if (reason) {
    try {
      // TODO: 調用後端 API
      // await adminService.suspendMerchant(merchant.id, reason)
      merchant.status = 'suspended'
      showMerchantModal.value = false
      alert('商家已停用')
    } catch (error) {
      console.error('停用失敗:', error)
      alert('操作失敗，請稍後再試')
    }
  }
}

const activateMerchant = async (merchant) => {
  if (confirm(`確定要啟用「${merchant.name}」嗎？`)) {
    try {
      // TODO: 調用後端 API
      // await adminService.activateMerchant(merchant.id)
      merchant.status = 'approved'
      showMerchantModal.value = false
      alert('商家已啟用')
    } catch (error) {
      console.error('啟用失敗:', error)
      alert('操作失敗，請稍後再試')
    }
  }
}

onMounted(() => {
  fetchMerchants()
})
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">商家管理</h1>
      <p class="mt-2 text-neutral-600">審核和管理平台商家</p>
    </div>

    <!-- 統計卡片 -->
    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div v-for="i in 4" :key="i" class="card-nordic animate-pulse">
        <div class="h-16 bg-neutral-200 rounded"></div>
      </div>
    </div>
    <div v-else class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">待審核</p>
        <p class="text-2xl font-bold text-yellow-600 mt-1">{{ statsData.pending }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">已通過</p>
        <p class="text-2xl font-bold text-green-600 mt-1">{{ statsData.active }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">已停用</p>
        <p class="text-2xl font-bold text-red-600 mt-1">{{ statsData.suspended }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">已拒絕</p>
        <p class="text-2xl font-bold text-neutral-600 mt-1">{{ statsData.rejected }}</p>
      </div>
    </div>

    <!-- 搜尋和篩選 -->
    <div class="card-nordic">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Input
          v-model="searchQuery"
          placeholder="搜尋商家名稱或負責人..."
        />
        <Select
          v-model="statusFilter"
          :options="statusOptions"
        />
      </div>
    </div>

    <!-- 商家列表 -->
    <div v-if="loading" class="card-nordic">
      <div class="animate-pulse space-y-4">
        <div v-for="i in 5" :key="i" class="h-12 bg-neutral-200 rounded"></div>
      </div>
    </div>
    <Table v-else :columns="tableColumns" :data="paginatedMerchants">
      <template #cell-name="{ value }">
        <span class="font-medium text-neutral-900">{{ value }}</span>
      </template>
      <template #cell-status="{ value }">
        <span :class="['px-2 py-1 text-xs font-medium rounded-full', getStatusColor(value)]">
          {{ getStatusText(value) }}
        </span>
      </template>
      <template #cell-actions="{ row }">
        <Button size="sm" variant="outline" @click.stop="viewMerchantDetail(row)">
          查看詳情
        </Button>
      </template>
    </Table>

    <!-- 分頁 -->
    <Pagination
      v-if="totalPages > 1"
      :current-page="currentPage"
      :total-pages="totalPages"
      :total="filteredMerchants.length"
      :per-page="itemsPerPage"
      @page-change="currentPage = $event"
    />

    <!-- 商家詳情 Modal -->
    <Modal
      v-model="showMerchantModal"
      title="商家詳情"
      size="lg"
    >
      <div v-if="selectedMerchant" class="space-y-4">
        <!-- 商家資訊 -->
        <div class="card-nordic bg-neutral-50">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <p class="text-sm text-neutral-600">商家名稱</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.name }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">狀態</p>
              <span :class="['inline-block px-2 py-1 text-xs font-medium rounded-full', getStatusColor(selectedMerchant.status)]">
                {{ getStatusText(selectedMerchant.status) }}
              </span>
            </div>
            <div>
              <p class="text-sm text-neutral-600">負責人</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.owner }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">分類</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.category }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">聯絡電話</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.phone }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">Email</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.email }}</p>
            </div>
            <div class="col-span-2">
              <p class="text-sm text-neutral-600">商家地址</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.address }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">申請時間</p>
              <p class="font-semibold text-neutral-900">{{ selectedMerchant.appliedAt }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">經營數據</p>
              <p class="font-semibold text-neutral-900">
                {{ selectedMerchant.products }} 個商品 • {{ selectedMerchant.orders }} 筆訂單
              </p>
            </div>
          </div>
        </div>

        <!-- 操作按鈕 -->
        <div class="border-t border-neutral-200 pt-4">
          <p class="text-sm font-medium text-neutral-700 mb-3">商家操作</p>
          <div class="flex flex-wrap gap-2">
            <Button
              v-if="selectedMerchant.status === 'pending'"
              size="sm"
              variant="success"
              @click="approveMerchant(selectedMerchant)"
            >
              通過審核
            </Button>
            <Button
              v-if="selectedMerchant.status === 'pending'"
              size="sm"
              variant="danger"
              @click="openRejectModal(selectedMerchant)"
            >
              拒絕申請
            </Button>
            <Button
              v-if="selectedMerchant.status === 'approved' || selectedMerchant.status === 'active'"
              size="sm"
              variant="danger"
              @click="suspendMerchant(selectedMerchant)"
            >
              停用商家
            </Button>
            <Button
              v-if="selectedMerchant.status === 'suspended'"
              size="sm"
              variant="success"
              @click="activateMerchant(selectedMerchant)"
            >
              啟用商家
            </Button>
          </div>
        </div>
      </div>

      <template #footer>
        <div class="flex justify-end">
          <Button variant="outline" @click="showMerchantModal = false">
            關閉
          </Button>
        </div>
      </template>
    </Modal>

    <!-- 拒絕原因 Modal -->
    <Modal
      v-model="showRejectModal"
      title="拒絕申請"
      size="md"
    >
      <div class="space-y-4">
        <p class="text-neutral-700">請說明拒絕「{{ selectedMerchant?.name }}」的原因：</p>
        <Input
          v-model="rejectReason"
          type="textarea"
          :rows="4"
          placeholder="請輸入拒絕原因..."
          required
        />
      </div>

      <template #footer>
        <div class="flex justify-end space-x-3">
          <Button variant="outline" @click="showRejectModal = false">
            取消
          </Button>
          <Button variant="danger" @click="rejectMerchant">
            確認拒絕
          </Button>
        </div>
      </template>
    </Modal>
  </div>
</template>
