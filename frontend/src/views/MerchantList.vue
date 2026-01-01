<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { merchantService } from '@/services/merchant.service'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import Button from '@/components/common/Button.vue'

const router = useRouter()
const route = useRoute()

const loading = ref(true)
const searchQuery = ref(route.query.search || '')

// 英文到中文分類映射
const categoryMapping = {
  'food': '食',
  'fashion': '衣',
  'accommodation': '住',
  'transportation': '行'
}

// 從 URL 獲取分類，如果是英文則轉換為中文
const initialCategory = route.query.category || ''
const categoryFilter = ref(
  categoryMapping[initialCategory] || initialCategory
)
const sortBy = ref('created_at')
const viewMode = ref('grid') // 'grid' or 'list'
const showMap = ref(false)

const categoryOptions = [
  { value: '', label: '全部分類' },
  { value: '食', label: '🍜 食' },
  { value: '衣', label: '👔 衣' },
  { value: '住', label: '🏠 住' },
  { value: '行', label: '🚗 行' }
]

const sortOptions = [
  { value: 'created_at', label: '最新上架' },
  { value: 'rating', label: '評分最高' },
  { value: 'name', label: '名稱排序' }
]

const merchants = ref([])

// 獲取商家列表
const fetchMerchants = async () => {
  try {
    loading.value = true
    const params = {
      sort_by: sortBy.value,
      order: 'desc'
    }
    
    if (searchQuery.value) {
      params.search = searchQuery.value
    }
    
    if (categoryFilter.value) {
      params.category = categoryFilter.value
    }
    
    const response = await merchantService.getMerchants(params)
    if (response.success) {
      merchants.value = Array.isArray(response.data)
        ? response.data
        : (response.data.merchants || [])
    }
  } catch (error) {
    console.error('獲取商家列表失敗:', error)
  } finally {
    loading.value = false
  }
}

// 取得商家封面圖
const getMerchantCover = (merchant) => {
  return merchant.cover_image_url || merchant.logo_url || 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400&h=300&fit=crop'
}

const filteredMerchants = computed(() => {
  return merchants.value
})

const goToMerchant = (id) => {
  router.push(`/merchants/${id}`)
}

// 監聽搜尋和分類變化
const handleSearch = () => {
  fetchMerchants()
}

const handleFilterChange = () => {
  fetchMerchants()
}

// 監聽 route.query 變化，當 URL 參數改變時重新獲取數據
watch(
  () => route.query,
  (newQuery) => {
    // 更新搜索關鍵字
    searchQuery.value = newQuery.search || ''
    
    // 更新分類篩選（支持英文映射）
    const category = newQuery.category || ''
    categoryFilter.value = categoryMapping[category] || category
    
    // 重新獲取數據
    fetchMerchants()
  }
)

onMounted(() => {
  fetchMerchants()
})
</script>

<template>
  <div class="space-y-6">
    <!-- 頁面標題 -->
    <div class="text-center">
      <h1 class="text-4xl font-bold text-neutral-900">探索花蓮在地商家</h1>
      <p class="mt-3 text-lg text-neutral-600">發現花蓮特色店家，支持在地經濟</p>
    </div>

    <!-- 搜尋與篩選區 -->
    <div class="card-nordic">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div class="md:col-span-2">
          <Input
            v-model="searchQuery"
            placeholder="搜尋商家名稱或關鍵字..."
            @keyup.enter="handleSearch"
          />
        </div>
        <Select
          v-model="categoryFilter"
          :options="categoryOptions"
          @change="handleFilterChange"
        />
        <Select
          v-model="sortBy"
          :options="sortOptions"
          @change="handleFilterChange"
        />
      </div>
      
      <!-- 視圖切換 -->
      <div class="flex items-center justify-between mt-4 pt-4 border-t border-neutral-200">
        <div class="flex items-center space-x-2">
          <span class="text-sm text-neutral-600">找到 {{ filteredMerchants.length }} 家商家</span>
        </div>
        <div class="flex items-center space-x-2">
          <button
            @click="viewMode = 'grid'"
            :class="[
              'p-2 rounded-lg transition-colors',
              viewMode === 'grid' ? 'bg-sage-600 text-white' : 'text-neutral-600 hover:bg-neutral-100'
            ]"
          >
            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path d="M5 3a2 2 0 00-2 2v2a2 2 0 002 2h2a2 2 0 002-2V5a2 2 0 00-2-2H5zM5 11a2 2 0 00-2 2v2a2 2 0 002 2h2a2 2 0 002-2v-2a2 2 0 00-2-2H5zM11 5a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V5zM11 13a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z" />
            </svg>
          </button>
          <button
            @click="viewMode = 'list'"
            :class="[
              'p-2 rounded-lg transition-colors',
              viewMode === 'list' ? 'bg-sage-600 text-white' : 'text-neutral-600 hover:bg-neutral-100'
            ]"
          >
            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M3 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm0 4a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1z" clip-rule="evenodd" />
            </svg>
          </button>
          <button
            @click="showMap = !showMap"
            :class="[
              'p-2 rounded-lg transition-colors',
              showMap ? 'bg-sage-600 text-white' : 'text-neutral-600 hover:bg-neutral-100'
            ]"
          >
            <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M12 1.586l-4 4v12.828l4-4V1.586zM3.707 3.293A1 1 0 002 4v10a1 1 0 00.293.707L6 18.414V5.586L3.707 3.293zM17.707 5.293L14 1.586v12.828l2.293 2.293A1 1 0 0018 16V6a1 1 0 00-.293-.707z" clip-rule="evenodd" />
            </svg>
          </button>
        </div>
      </div>
    </div>

    <!-- 地圖區域 -->
    <div v-if="showMap" class="card-nordic h-96 bg-neutral-100 flex items-center justify-center">
      <div class="text-center text-neutral-600">
        <svg class="w-16 h-16 mx-auto mb-4 text-neutral-400" fill="currentColor" viewBox="0 0 20 20">
          <path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd" />
        </svg>
        <p class="text-lg font-medium">Google Maps 整合區域</p>
        <p class="text-sm mt-1">商家位置將顯示在地圖上</p>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div v-for="i in 6" :key="i" class="card-nordic animate-pulse">
        <div class="h-48 bg-neutral-200 rounded-lg mb-4"></div>
        <div class="space-y-2">
          <div class="h-6 bg-neutral-200 rounded w-3/4"></div>
          <div class="h-4 bg-neutral-200 rounded w-1/2"></div>
          <div class="h-4 bg-neutral-200 rounded"></div>
        </div>
      </div>
    </div>

    <!-- 商家列表 - 網格視圖 -->
    <div v-else-if="viewMode === 'grid' && filteredMerchants.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="merchant in filteredMerchants"
        :key="merchant.id"
        class="card-nordic group cursor-pointer hover:shadow-lg transition-shadow"
        @click="goToMerchant(merchant.id)"
      >
        <!-- 商家圖片 -->
        <div class="relative h-48 rounded-lg overflow-hidden mb-4">
          <img 
            :src="getMerchantCover(merchant)" 
            :alt="merchant.name" 
            class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
            @error="$event.target.src='https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400&h=300&fit=crop'"
          />
          <div class="absolute top-3 right-3">
            <span class="px-3 py-1 text-xs font-medium rounded-full bg-green-600 text-white">
              營業中
            </span>
          </div>
        </div>
        
        <!-- 商家資訊 -->
        <div>
          <div class="flex items-start justify-between mb-2">
            <h3 class="text-lg font-bold text-neutral-900 group-hover:text-sage-600 transition-colors">{{ merchant.name }}</h3>
            <span class="px-2 py-1 text-xs bg-primary-100 text-primary-700 rounded-full">{{ merchant.category }}</span>
          </div>
          
          <div class="flex items-center space-x-2 mb-2">
            <div class="flex items-center">
              <svg class="w-4 h-4 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
              <span class="text-sm font-semibold text-neutral-900 ml-1">{{ merchant.rating.toFixed(1) }}</span>
            </div>
            <span class="text-sm text-neutral-500">({{ merchant.review_count }} 則評價)</span>
          </div>
          
          <p class="text-sm text-neutral-600 mb-3 line-clamp-2">{{ merchant.description || '暫無描述' }}</p>
          
          <div v-if="merchant.address" class="flex items-center text-sm text-neutral-500 mb-3">
            <svg class="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd" />
            </svg>
            {{ merchant.address }}
          </div>
        </div>
      </div>
    </div>

    <!-- 商家列表 - 列表視圖 -->
    <div v-else-if="viewMode === 'list' && filteredMerchants.length > 0" class="space-y-4">
      <div
        v-for="merchant in filteredMerchants"
        :key="merchant.id"
        class="card-nordic flex cursor-pointer hover:shadow-lg transition-shadow"
        @click="goToMerchant(merchant.id)"
      >
        <!-- 商家圖片 -->
        <div class="relative w-48 h-48 rounded-lg overflow-hidden flex-shrink-0">
          <img 
            :src="getMerchantCover(merchant)" 
            :alt="merchant.name" 
            class="w-full h-full object-cover"
            @error="$event.target.src='https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400&h=300&fit=crop'"
          />
          <div class="absolute top-3 right-3">
            <span class="px-3 py-1 text-xs font-medium rounded-full bg-green-600 text-white">
              營業中
            </span>
          </div>
        </div>
        
        <!-- 商家資訊 -->
        <div class="flex-1 ml-6">
          <div class="flex items-start justify-between mb-2">
            <div>
              <h3 class="text-xl font-bold text-neutral-900 hover:text-sage-600 transition-colors mb-1">{{ merchant.name }}</h3>
              <span class="px-2 py-1 text-xs bg-primary-100 text-primary-700 rounded-full">{{ merchant.category }}</span>
            </div>
          </div>
          
          <div class="flex items-center space-x-2 mb-3">
            <div class="flex items-center">
              <svg class="w-5 h-5 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
              <span class="font-semibold text-neutral-900 ml-1">{{ merchant.rating.toFixed(1) }}</span>
            </div>
            <span class="text-neutral-500">({{ merchant.review_count }} 則評價)</span>
          </div>
          
          <p class="text-neutral-600 mb-4">{{ merchant.description || '暫無描述' }}</p>
          
          <div v-if="merchant.address" class="flex items-center text-neutral-500 mb-4">
            <svg class="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
              <path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd" />
            </svg>
            {{ merchant.address }}
          </div>
        </div>
      </div>
    </div>

    <!-- 無結果提示 -->
    <div v-else class="text-center py-12">
      <svg class="w-16 h-16 mx-auto text-neutral-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
      </svg>
      <h3 class="text-lg font-semibold text-neutral-900 mb-2">找不到符合的商家</h3>
      <p class="text-neutral-600">請試試其他搜尋條件</p>
    </div>
  </div>
</template>
