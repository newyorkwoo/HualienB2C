<script setup>
import { ref, computed, onMounted } from 'vue'
import { merchantService } from '@/services/merchant.service'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import Modal from '@/components/common/Modal.vue'
import Table from '@/components/common/Table.vue'
import Pagination from '@/components/common/Pagination.vue'

const loading = ref(true)
const searchQuery = ref('')
const roleFilter = ref('')
const statusFilter = ref('')
const showUserModal = ref(false)
const showRoleModal = ref(false)
const selectedUser = ref(null)
const newRole = ref('')

const roleOptions = [
  { value: '', label: '全部角色' },
  { value: 'customer', label: '一般用戶' },
  { value: 'user', label: '一般用戶' },
  { value: 'merchant', label: '商家' },
  { value: 'admin', label: '管理員' },
  { value: 'super_admin', label: '超級管理員' }
]

const statusOptions = [
  { value: '', label: '全部狀態' },
  { value: 'active', label: '正常' },
  { value: 'approved', label: '正常' },
  { value: 'suspended', label: '已停用' }
]

const users = ref([])

// 商家測試帳號資料映射（僅用於開發環境）
// 生產環境請移除此映射，密碼不應在前端顯示
const merchantAccountMap = {
  '曾記麻糬總店': { email: 'zengji@example.com', phone: '03-8351029' },
  '七星潭海景民宿': { email: 'qixingtan@example.com', phone: '03-8221234' },
  '太魯閣晶英酒店': { email: 'silksplace@example.com', phone: '03-8691155' },
  '東大門國際觀光夜市': { email: 'dongdamen@example.com', phone: '03-8320073' }
}

// 獲取用戶列表（從商家資料中獲取）
const fetchUsers = async () => {
  try {
    loading.value = true
    const response = await merchantService.getMerchants({ per_page: 100 })
    
    if (response.success) {
      const merchantList = Array.isArray(response.data) 
        ? response.data 
        : (response.data.merchants || [])
      
      // 將商家資料轉換為用戶資料
      users.value = merchantList.map((merchant) => {
        const accountInfo = merchantAccountMap[merchant.name] || {}
        return {
          id: merchant.id,
          name: merchant.name,
          email: accountInfo.email || merchant.email || '未提供',
          phone: accountInfo.phone || merchant.phone || '未提供',
          role: 'merchant', // 商家角色
          status: merchant.status === 'approved' ? 'active' : merchant.status,
          joinedAt: new Date(merchant.created_at).toLocaleString('zh-TW'),
          orders: 0, // TODO: 從訂單 API 獲取
          totalSpent: 0,
          merchantName: merchant.name, // 商家名稱
          category: merchant.category, // 商家分類
          merchantId: merchant.id
        }
      })
      
      // 添加測試用戶和管理員帳號
      users.value.push(
        // 一般用戶
        {
          id: 1001,
          name: '王小明',
          email: 'wang@example.com',
          phone: '0912-345678',
          role: 'customer',
          status: 'active',
          joinedAt: '2024-01-15 10:30',
          orders: 15,
          totalSpent: 12500
        },
        {
          id: 1002,
          name: '張大同',
          email: 'zhang@example.com',
          phone: '0934-567890',
          role: 'customer',
          status: 'active',
          joinedAt: '2024-01-05 09:15',
          orders: 28,
          totalSpent: 25800
        },
        // 管理員
        {
          id: 2001,
          name: '一般管理員',
          email: 'admin@example.com',
          phone: '0956-789012',
          role: 'admin',
          status: 'active',
          joinedAt: '2023-12-01 08:00',
          orders: 0,
          totalSpent: 0
        },
        // 超級管理員
        {
          id: 2002,
          name: '超級管理員',
          email: 'superadmin@example.com',
          phone: '0967-890123',
          role: 'super_admin',
          status: 'active',
          joinedAt: '2023-11-01 08:00',
          orders: 0,
          totalSpent: 0
        }
      )
    }
  } catch (error) {
    console.error('獲取用戶列表失敗:', error)
  } finally {
    loading.value = false
  }
}

const tableColumns = [
  { key: 'name', label: '商家名稱' },
  { key: 'category', label: '分類' },
  { key: 'email', label: 'Email' },
  { key: 'phone', label: '電話' },
  { key: 'role', label: '角色' },
  { key: 'status', label: '狀態' },
  { key: 'actions', label: '操作' }
]

const currentPage = ref(1)
const itemsPerPage = 10
const totalPages = computed(() => Math.ceil(filteredUsers.value.length / itemsPerPage))

const filteredUsers = computed(() => {
  let result = users.value
  
  if (searchQuery.value) {
    result = result.filter(u => 
      u.name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      u.email.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  }
  
  if (roleFilter.value) {
    result = result.filter(u => u.role === roleFilter.value)
  }
  
  if (statusFilter.value) {
    result = result.filter(u => u.status === statusFilter.value)
  }
  
  return result
})

const paginatedUsers = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return filteredUsers.value.slice(start, end)
})

const statsData = computed(() => {
  return {
    total: users.value.length,
    customers: users.value.filter(u => u.role === 'customer').length,
    merchants: users.value.filter(u => u.role === 'merchant').length,
    suspended: users.value.filter(u => u.status === 'suspended').length
  }
})

const getRoleColor = (role) => {
  const colors = {
    'customer': 'bg-blue-100 text-blue-800',
    'user': 'bg-blue-100 text-blue-800',
    'merchant': 'bg-sage-100 text-sage-800',
    'admin': 'bg-purple-100 text-purple-800',
    'super_admin': 'bg-red-100 text-red-800'
  }
  return colors[role] || 'bg-neutral-100 text-neutral-800'
}

const getRoleText = (role) => {
  const texts = {
    'customer': '一般用戶',
    'user': '一般用戶',
    'merchant': '商家',
    'admin': '管理員',
    'super_admin': '超級管理員'
  }
  return texts[role] || role
}

const getStatusColor = (status) => {
  const colors = {
    'active': 'bg-green-100 text-green-800',
    'approved': 'bg-green-100 text-green-800',
    'suspended': 'bg-red-100 text-red-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}

const getStatusText = (status) => {
  const texts = {
    'active': '正常',
    'approved': '正常',
    'suspended': '已停用'
  }
  return texts[status] || status
}

const viewUserDetail = (user) => {
  selectedUser.value = user
  showUserModal.value = true
}

const openRoleModal = (user) => {
  selectedUser.value = user
  newRole.value = user.role
  showRoleModal.value = true
}

const changeUserRole = async () => {
  if (!newRole.value) {
    alert('請選擇角色')
    return
  }
  
  if (selectedUser.value) {
    try {
      // TODO: 調用後端 API
      // await adminService.changeUserRole(selectedUser.value.id, newRole.value)
      selectedUser.value.role = newRole.value
      showRoleModal.value = false
      showUserModal.value = false
      alert('角色已變更')
    } catch (error) {
      console.error('變更失敗:', error)
      alert('變更失敗，請稍後再試')
    }
  }
}

const suspendUser = (user) => {
  const reason = prompt('請輸入停用原因：')
  if (reason) {
    // TODO: 調用後端 API
    user.status = 'suspended'
    showUserModal.value = false
  }
}

const activateUser = async (user) => {
  if (confirm(`確定要啟用用戶「${user.name}」嗎？`)) {
    try {
      // TODO: 調用後端 API
      // await adminService.activateUser(user.id)
      user.status = 'active'
      showUserModal.value = false
      alert('用戶已啟用')
    } catch (error) {
      console.error('啟用失敗:', error)
      alert('啟用失敗，請稍後再試')
    }
  }
}

onMounted(() => {
  fetchUsers()
})
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">用戶管理</h1>
      <p class="mt-2 text-neutral-600">管理平台所有用戶</p>
    </div>

    <!-- 統計卡片 -->
    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div v-for="i in 4" :key="i" class="card-nordic animate-pulse">
        <div class="h-16 bg-neutral-200 rounded"></div>
      </div>
    </div>
    <div v-else class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">總用戶數</p>
        <p class="text-2xl font-bold text-sage-600 mt-1">{{ statsData.total }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">一般用戶</p>
        <p class="text-2xl font-bold text-blue-600 mt-1">{{ statsData.customers }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">商家用戶</p>
        <p class="text-2xl font-bold text-green-600 mt-1">{{ statsData.merchants }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">已停用</p>
        <p class="text-2xl font-bold text-red-600 mt-1">{{ statsData.suspended }}</p>
      </div>
    </div>

    <!-- 搜尋和篩選 -->
    <div class="card-nordic">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Input
          v-model="searchQuery"
          placeholder="搜尋姓名或 Email..."
        />
        <Select
          v-model="roleFilter"
          :options="roleOptions"
        />
        <Select
          v-model="statusFilter"
          :options="statusOptions"
        />
      </div>
    </div>

    <!-- 用戶列表 -->
    <div v-if="loading" class="card-nordic">
      <div class="animate-pulse space-y-4">
        <div v-for="i in 5" :key="i" class="h-12 bg-neutral-200 rounded"></div>
      </div>
    </div>
    <Table v-else :columns="tableColumns" :data="paginatedUsers">
      <template #cell-name="{ value }">
        <span class="font-medium text-neutral-900">{{ value }}</span>
      </template>
      <template #cell-category="{ value }">
        <span v-if="value" class="px-2 py-1 text-xs font-medium bg-primary-100 text-primary-700 rounded-full">
          {{ value }}
        </span>
        <span v-else class="text-neutral-400">-</span>
      </template>
      <template #cell-role="{ value }">
        <span :class="['px-2 py-1 text-xs font-medium rounded-full', getRoleColor(value)]">
          {{ getRoleText(value) }}
        </span>
      </template>
      <template #cell-status="{ value }">
        <span :class="['px-2 py-1 text-xs font-medium rounded-full', getStatusColor(value)]">
          {{ getStatusText(value) }}
        </span>
      </template>
      <template #cell-actions="{ row }">
        <Button size="sm" variant="outline" @click.stop="viewUserDetail(row)">
          查看詳情
        </Button>
      </template>
    </Table>

    <!-- 分頁 -->
    <Pagination
      v-if="totalPages > 1"
      :current-page="currentPage"
      :total-pages="totalPages"
      :total="filteredUsers.length"
      :per-page="itemsPerPage"
      @page-change="currentPage = $event"
    />

    <!-- 用戶詳情 Modal -->
    <Modal
      v-model="showUserModal"
      title="用戶詳情"
      size="lg"
    >
      <div v-if="selectedUser" class="space-y-4">
        <!-- 用戶資訊 -->
        <div class="card-nordic bg-neutral-50">
          <div class="grid grid-cols-2 gap-4">
            <div>
              <p class="text-sm text-neutral-600">姓名</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.name }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">角色</p>
              <span :class="['inline-block px-2 py-1 text-xs font-medium rounded-full', getRoleColor(selectedUser.role)]">
                {{ getRoleText(selectedUser.role) }}
              </span>
            </div>
            <div>
              <p class="text-sm text-neutral-600">Email</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.email }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">聯絡電話</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.phone }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">註冊時間</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.joinedAt }}</p>
            </div>
            <div>
              <p class="text-sm text-neutral-600">狀態</p>
              <span :class="['inline-block px-2 py-1 text-xs font-medium rounded-full', getStatusColor(selectedUser.status)]">
                {{ getStatusText(selectedUser.status) }}
              </span>
            </div>
            <!-- 商家專屬資訊 -->
            <div v-if="selectedUser.role === 'merchant' && selectedUser.merchantName" class="col-span-2">
              <p class="text-sm text-neutral-600">商家名稱</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.merchantName }}</p>
            </div>
            <div v-if="selectedUser.role === 'merchant' && selectedUser.category">
              <p class="text-sm text-neutral-600">商家分類</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.category }}</p>
            </div>
            <!-- 一般用戶資訊 -->
            <div v-if="selectedUser.role === 'customer' || selectedUser.role === 'user'">
              <p class="text-sm text-neutral-600">訂單數量</p>
              <p class="font-semibold text-neutral-900">{{ selectedUser.orders }} 筆</p>
            </div>
            <div v-if="selectedUser.role === 'customer' || selectedUser.role === 'user'">
              <p class="text-sm text-neutral-600">累計消費</p>
              <p class="font-semibold text-neutral-900">NT$ {{ selectedUser.totalSpent.toLocaleString() }}</p>
            </div>
          </div>
        </div>

        <!-- 操作按鈕 -->
        <div class="border-t border-neutral-200 pt-4">
          <p class="text-sm font-medium text-neutral-700 mb-3">用戶操作</p>
          <div class="flex flex-wrap gap-2">
            <Button
              size="sm"
              variant="primary"
              @click="openRoleModal(selectedUser)"
            >
              變更角色
            </Button>
            <Button
              v-if="selectedUser.status === 'active'"
              size="sm"
              variant="danger"
              @click="suspendUser(selectedUser)"
            >
              停用用戶
            </Button>
            <Button
              v-if="selectedUser.status === 'suspended'"
              size="sm"
              variant="success"
              @click="activateUser(selectedUser)"
            >
              啟用用戶
            </Button>
          </div>
        </div>
      </div>

      <template #footer>
        <div class="flex justify-end">
          <Button variant="outline" @click="showUserModal = false">
            關閉
          </Button>
        </div>
      </template>
    </Modal>

    <!-- 變更角色 Modal -->
    <Modal
      v-model="showRoleModal"
      title="變更用戶角色"
      size="md"
    >
      <div class="space-y-4">
        <p class="text-neutral-700">選擇「{{ selectedUser?.name }}」的新角色：</p>
        <Select
          v-model="newRole"
          :options="roleOptions.filter(opt => opt.value !== '')"
        />
        <div class="card-nordic bg-yellow-50">
          <p class="text-sm text-yellow-800">
            <strong>提醒：</strong>變更角色可能會影響用戶的權限和功能存取。
          </p>
        </div>
      </div>

      <template #footer>
        <div class="flex justify-end space-x-3">
          <Button variant="outline" @click="showRoleModal = false">
            取消
          </Button>
          <Button variant="primary" @click="changeUserRole">
            確認變更
          </Button>
        </div>
      </template>
    </Modal>
  </div>
</template>
