<script setup>
import { ref, onMounted } from 'vue'
import adminService from '@/services/admin.service'
import { merchantService } from '@/services/merchant.service'

const loading = ref(true)

const stats = ref({
  totalMerchants: 0,
  pendingMerchants: 0,
  activeMerchants: 0,
  totalUsers: 0,
  totalOrders: 0,
  totalRevenue: 0,
  monthlyGrowth: 0
})

const recentMerchants = ref([])

const recentActivities = ref([])

// 獲取真實統計數據
const fetchStats = async () => {
  try {
    loading.value = true
    
    // 獲取所有商家
    const merchantsResponse = await merchantService.getMerchants({ per_page: 100 })
    
    if (merchantsResponse.success) {
      const merchants = Array.isArray(merchantsResponse.data) 
        ? merchantsResponse.data 
        : (merchantsResponse.data.merchants || [])
      
      // 計算統計數據
      const totalMerchants = merchants.length
      const pendingMerchants = merchants.filter(m => m.status === 'pending').length
      const activeMerchants = merchants.filter(m => m.status === 'approved').length
      
      // 取最近的商家
      recentMerchants.value = merchants
        .slice(0, 5)
        .map(m => ({
          id: m.id,
          name: m.name,
          category: m.category || '未分類',
          status: m.status || 'pending',
          appliedAt: new Date(m.created_at).toLocaleString('zh-TW')
        }))
      
      stats.value = {
        totalMerchants,
        pendingMerchants,
        activeMerchants,
        totalUsers: 0, // 需要後端 API
        totalOrders: 0, // 需要後端 API
        totalRevenue: 0, // 需要後端 API
        monthlyGrowth: 0
      }
      
      // 生成最近活動
      recentActivities.value = merchants.slice(0, 4).map((m, index) => ({
        type: 'merchant',
        message: `「${m.name}」${m.status === 'approved' ? '已通過審核' : '申請成為商家'}`,
        time: `${(index + 1) * 5} 分鐘前`
      }))
    }
  } catch (error) {
    console.error('獲取統計數據失敗:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchStats()
})

const getStatusColor = (status) => {
  const colors = {
    'pending': 'bg-yellow-100 text-yellow-800',
    'approved': 'bg-green-100 text-green-800',
    'active': 'bg-green-100 text-green-800',
    'rejected': 'bg-red-100 text-red-800',
    'suspended': 'bg-red-100 text-red-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}

const getStatusText = (status) => {
  const texts = {
    'pending': '待審核',
    'approved': '已通過',
    'active': '已通過',
    'rejected': '已拒絕',
    'suspended': '已停用'
  }
  return texts[status] || status
}

const getActivityIcon = (type) => {
  const icons = {
    user: 'M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z',
    merchant: 'M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4',
    order: 'M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z',
    review: 'M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z'
  }
  return icons[type] || icons.user
}
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">管理員儀表板</h1>
      <p class="mt-2 text-neutral-600">平台整體概況與管理</p>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="i in 3" :key="i" class="card-nordic animate-pulse">
        <div class="h-24 bg-neutral-200 rounded"></div>
      </div>
    </div>

    <!-- 統計卡片 -->
    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">總商家數</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.totalMerchants }}</p>
            <p class="text-sm text-yellow-600 mt-2">{{ stats.pendingMerchants }} 個待審核</p>
          </div>
          <div class="p-4 bg-primary-100 rounded-full">
            <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">已通過商家</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.activeMerchants }}</p>
            <p class="text-sm text-green-600 mt-2">營運中商家</p>
          </div>
          <div class="p-4 bg-secondary-100 rounded-full">
            <svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">總用戶數</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.totalUsers || '-' }}</p>
            <p class="text-sm text-neutral-500 mt-2">需要後端 API 支援</p>
          </div>
          <div class="p-4 bg-accent-sand-100 rounded-full">
            <svg class="w-8 h-8 text-accent-sand-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic md:col-span-2 lg:col-span-3">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">總訂單數</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.totalOrders || '-' }}</p>
            <p class="text-sm text-neutral-500 mt-2">需要後端 API 支援</p>
          </div>
          <div class="p-4 bg-green-100 rounded-full">
            <svg class="w-8 h-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
            </svg>
          </div>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- 待審核商家 -->
      <div class="card-nordic">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-semibold text-neutral-900">待審核商家</h3>
          <router-link to="/admin/merchants" class="text-primary-600 hover:text-primary-700 text-sm font-medium">
            查看全部 →
          </router-link>
        </div>
        
        <div class="space-y-3">
          <div
            v-for="merchant in recentMerchants"
            :key="merchant.id"
            class="flex items-center justify-between p-3 bg-neutral-50 rounded-nordic hover:bg-neutral-100 transition-colors"
          >
            <div class="flex-1">
              <p class="font-medium text-neutral-900">{{ merchant.name }}</p>
              <p class="text-sm text-neutral-600">{{ merchant.category }} • {{ merchant.appliedAt }}</p>
            </div>
            <span :class="['px-2 py-1 text-xs font-medium rounded-full', getStatusColor(merchant.status)]">
              {{ getStatusText(merchant.status) }}
            </span>
          </div>
        </div>
      </div>

      <!-- 最近活動 -->
      <div class="card-nordic">
        <h3 class="text-lg font-semibold text-neutral-900 mb-4">最近活動</h3>
        
        <div class="space-y-3">
          <div
            v-for="(activity, index) in recentActivities"
            :key="index"
            class="flex items-start gap-3"
          >
            <div class="p-2 bg-primary-100 rounded-full">
              <svg class="w-4 h-4 text-primary-600" fill="currentColor" viewBox="0 0 24 24">
                <path :d="getActivityIcon(activity.type)" />
              </svg>
            </div>
            <div class="flex-1">
              <p class="text-sm text-neutral-900">{{ activity.message }}</p>
              <p class="text-xs text-neutral-500 mt-1">{{ activity.time }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 快速操作 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <router-link to="/admin/merchants?status=pending" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-yellow-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">審核商家</h4>
          <p class="text-sm text-neutral-600 mt-1">{{ stats.pendingMerchants }} 個待審核</p>
        </div>
      </router-link>

      <router-link to="/admin/merchants" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">商家管理</h4>
          <p class="text-sm text-neutral-600 mt-1">管理所有商家</p>
        </div>
      </router-link>

      <router-link to="/admin/users" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-secondary-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">用戶管理</h4>
          <p class="text-sm text-neutral-600 mt-1">管理所有用戶</p>
        </div>
      </router-link>

      <a href="#" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-accent-sand-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-accent-sand-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">數據分析</h4>
          <p class="text-sm text-neutral-600 mt-1">查看平台數據</p>
        </div>
      </a>
    </div>
  </div>
</template>
