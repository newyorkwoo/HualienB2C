<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { merchantService } from '@/services/merchant.service'
import { orderService } from '@/services/order.service'
import productService from '@/services/product.service'

const loading = ref(true)
const merchantId = ref(null)

const stats = ref({
  todayOrders: 0,
  todayRevenue: 0,
  totalProducts: 0,
  totalOrders: 0,
  pendingOrders: 0,
  rating: 0
})

const recentOrders = ref([])

const statusMap = {
  'pending': '待處理',
  'processing': '處理中',
  'shipping': '配送中',
  'completed': '已完成',
  'cancelled': '已取消'
}

const getRelativeTime = (date) => {
  const now = new Date()
  const orderDate = new Date(date)
  const diff = Math.floor((now - orderDate) / 1000 / 60) // 分鐘差
  
  if (diff < 60) return `${diff}分鐘前`
  if (diff < 1440) return `${Math.floor(diff / 60)}小時前`
  return `${Math.floor(diff / 1440)}天前`
}

const fetchDashboardData = async () => {
  try {
    loading.value = true
    
    // 獲取當前商家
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
        
        // 獲取商家統計
        stats.value.rating = currentMerchant.rating || 0
        
        // 獲取商品數量
        const productsResponse = await productService.getProducts({ 
          merchant_id: merchantId.value 
        })
        if (productsResponse.success) {
          const products = Array.isArray(productsResponse.data)
            ? productsResponse.data
            : (productsResponse.data.products || [])
          stats.value.totalProducts = products.length
        }
        
        // 獲取訂單數據
        const ordersResponse = await orderService.getOrders({ 
          merchant_id: merchantId.value,
          per_page: 100
        })
        
        if (ordersResponse.success) {
          const orders = Array.isArray(ordersResponse.data)
            ? ordersResponse.data
            : (ordersResponse.data.orders || [])
          
          stats.value.totalOrders = orders.length
          stats.value.pendingOrders = orders.filter(o => o.status === 'pending').length
          
          // 計算今日訂單和營收
          const today = new Date()
          today.setHours(0, 0, 0, 0)
          
          const todayOrders = orders.filter(o => new Date(o.created_at) >= today)
          stats.value.todayOrders = todayOrders.length
          stats.value.todayRevenue = todayOrders.reduce((sum, o) => sum + (o.total_amount || 0), 0)
          
          // 取最近4筆訂單
          recentOrders.value = orders
            .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
            .slice(0, 4)
            .map(o => ({
              id: o.order_number || `#${o.id}`,
              customer: o.customer_name || o.user?.username || '未知',
              amount: o.total_amount,
              status: statusMap[o.status] || o.status,
              time: getRelativeTime(o.created_at)
            }))
        }
      }
    }
  } catch (error) {
    console.error('獲取儀表板數據失敗:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchDashboardData()
})

const getStatusColor = (status) => {
  const colors = {
    '待處理': 'bg-yellow-100 text-yellow-800',
    '處理中': 'bg-blue-100 text-blue-800',
    '已完成': 'bg-green-100 text-green-800',
    '已取消': 'bg-red-100 text-red-800'
  }
  return colors[status] || 'bg-neutral-100 text-neutral-800'
}
</script>

<template>
  <div class="space-y-6">
    <!-- 標題 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">儀表板</h1>
      <p class="mt-2 text-neutral-600">歡迎回來，查看您的商店概況</p>
    </div>

    <!-- 統計卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">今日訂單</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.todayOrders }}</p>
            <p class="text-sm text-green-600 mt-2">↑ 12% 較昨日</p>
          </div>
          <div class="p-4 bg-primary-100 rounded-full">
            <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">今日營收</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">NT$ {{ stats.todayRevenue.toLocaleString() }}</p>
            <p class="text-sm text-green-600 mt-2">↑ 8% 較昨日</p>
          </div>
          <div class="p-4 bg-secondary-100 rounded-full">
            <svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">待處理訂單</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.pendingOrders }}</p>
            <p class="text-sm text-neutral-500 mt-2">需要立即處理</p>
          </div>
          <div class="p-4 bg-yellow-100 rounded-full">
            <svg class="w-8 h-8 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">商品總數</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.totalProducts }}</p>
            <p class="text-sm text-neutral-500 mt-2">上架中商品</p>
          </div>
          <div class="p-4 bg-accent-sand-100 rounded-full">
            <svg class="w-8 h-8 text-accent-sand-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">累積訂單</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.totalOrders }}</p>
            <p class="text-sm text-neutral-500 mt-2">歷史總計</p>
          </div>
          <div class="p-4 bg-neutral-100 rounded-full">
            <svg class="w-8 h-8 text-neutral-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
          </div>
        </div>
      </div>

      <div class="card-nordic">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-sm text-neutral-600">商店評分</p>
            <p class="text-3xl font-bold text-neutral-900 mt-2">{{ stats.rating }}</p>
            <div class="flex items-center mt-2">
              <svg v-for="i in 5" :key="i" class="w-5 h-5" :class="i <= stats.rating ? 'text-yellow-400' : 'text-neutral-300'" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
            </div>
          </div>
          <div class="p-4 bg-yellow-100 rounded-full">
            <svg class="w-8 h-8 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z" />
            </svg>
          </div>
        </div>
      </div>
    </div>

    <!-- 最近訂單 -->
    <div class="card-nordic">
      <div class="flex items-center justify-between mb-4">
        <h3 class="text-lg font-semibold text-neutral-900">最近訂單</h3>
        <router-link to="/merchant/orders" class="text-primary-600 hover:text-primary-700 text-sm font-medium">
          查看全部 →
        </router-link>
      </div>
      
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-neutral-200">
          <thead class="bg-neutral-50">
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">訂單編號</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">客戶</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">金額</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">狀態</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-neutral-500 uppercase">時間</th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-neutral-200">
            <tr v-for="order in recentOrders" :key="order.id" class="hover:bg-neutral-50">
              <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-neutral-900">{{ order.id }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-neutral-500">{{ order.customer }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-neutral-900">NT$ {{ order.amount }}</td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span :class="['px-2 py-1 text-xs font-medium rounded-full', getStatusColor(order.status)]">
                  {{ order.status }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-neutral-500">{{ order.time }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- 快速操作 -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      <router-link to="/merchant/products" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">新增商品</h4>
          <p class="text-sm text-neutral-600 mt-1">上架新商品</p>
        </div>
      </router-link>

      <router-link to="/merchant/orders" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-secondary-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">查看訂單</h4>
          <p class="text-sm text-neutral-600 mt-1">處理客戶訂單</p>
        </div>
      </router-link>

      <router-link to="/merchant/settings" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-accent-sand-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-accent-sand-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">商店設定</h4>
          <p class="text-sm text-neutral-600 mt-1">管理商店資訊</p>
        </div>
      </router-link>

      <a href="#" class="card-nordic hover:shadow-nordic-lg transition-shadow text-center">
        <div class="p-4">
          <div class="w-12 h-12 bg-yellow-100 rounded-full flex items-center justify-center mx-auto mb-3">
            <svg class="w-6 h-6 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <h4 class="font-semibold text-neutral-900">幫助中心</h4>
          <p class="text-sm text-neutral-600 mt-1">查看使用指南</p>
        </div>
      </a>
    </div>
  </div>
</template>
