<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { merchantService } from '@/services/merchant.service'
import productService from '@/services/product.service'

const router = useRouter()
const searchQuery = ref('')
const latestMerchants = ref([])
const featuredProducts = ref([])
const loading = ref(true)

// 獲取最新商家和商品
const fetchLatestData = async () => {
  try {
    loading.value = true
    
    // 獲取最新商家（最多3家）
    const merchantsResponse = await merchantService.getMerchants({
      limit: 3,
      sort_by: 'created_at',
      order: 'desc'
    })
    
    console.log('商家響應:', merchantsResponse)
    
    if (merchantsResponse.success) {
      // 後端返回格式：{ success: true, data: [...], pagination: {...} }
      const merchants = Array.isArray(merchantsResponse.data) 
        ? merchantsResponse.data 
        : (merchantsResponse.data.merchants || [])
      
      // 去重：使用 Map 根據 id 去重，保留第一次出現的商家
      const uniqueMerchants = Array.from(
        new Map(merchants.map(m => [m.id, m])).values()
      )
      
      latestMerchants.value = uniqueMerchants
      
      console.log('最新商家:', latestMerchants.value)
      
      // 如果有商家，獲取第一家商家的商品
      if (latestMerchants.value.length > 0) {
        const firstMerchant = latestMerchants.value[0]
        const productsResponse = await productService.getProducts({
          merchant_id: firstMerchant.id,
          limit: 6,
          is_active: true
        })
        
        console.log('商品響應:', productsResponse)
        
        if (productsResponse.success) {
          featuredProducts.value = Array.isArray(productsResponse.data)
            ? productsResponse.data
            : (productsResponse.data.products || [])
        }
      }
    }
  } catch (error) {
    console.error('獲取資料失敗:', error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    router.push({ path: '/merchants', query: { search: searchQuery.value } })
  }
}

const viewMerchant = (merchantId) => {
  router.push(`/merchants/${merchantId}`)
}

const viewProduct = (productId) => {
  router.push(`/products/${productId}`)
}

// 格式化價格
const formatPrice = (price) => {
  return new Intl.NumberFormat('zh-TW', {
    style: 'currency',
    currency: 'TWD',
    minimumFractionDigits: 0
  }).format(price)
}

// 取得商品圖片
const getProductImage = (product) => {
  if (!product || !product.images) {
    return 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop'
  }
  
  try {
    const images = JSON.parse(product.images)
    if (Array.isArray(images) && images.length > 0) {
      return images[0]
    }
    return 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop'
  } catch (e) {
    console.error('Error parsing product images:', e, product)
    return product.thumbnail_url || 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop'
  }
}

// 取得商家封面圖
const getMerchantCover = (merchant) => {
  return merchant.cover_image_url || merchant.logo_url || 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=800&h=600&fit=crop'
}

onMounted(() => {
  fetchLatestData()
})
</script>

<template>
  <div class="min-h-screen">
    <!-- Hero Section - Featured Merchant -->
    <section class="relative bg-gradient-to-br from-primary-50 via-background-warm to-accent-sand overflow-hidden">
      <!-- Decorative Elements -->
      <div class="absolute top-0 left-0 w-64 h-64 bg-primary-200 rounded-full filter blur-3xl opacity-20 -translate-x-1/2 -translate-y-1/2"></div>
      <div class="absolute bottom-0 right-0 w-96 h-96 bg-secondary-200 rounded-full filter blur-3xl opacity-20 translate-x-1/3 translate-y-1/3"></div>
      
      <div class="container-nordic relative z-10 py-12">
        <!-- Loading State -->
        <div v-if="loading" class="animate-pulse">
          <div class="grid md:grid-cols-2 gap-8 items-center">
            <div class="aspect-[4/3] bg-neutral-200 rounded-nordic"></div>
            <div class="space-y-4">
              <div class="h-8 bg-neutral-200 rounded w-3/4"></div>
              <div class="h-4 bg-neutral-200 rounded w-1/2"></div>
              <div class="h-24 bg-neutral-200 rounded"></div>
            </div>
          </div>
        </div>

        <!-- Featured Merchant Content -->
        <div v-else-if="latestMerchants.length > 0" class="grid md:grid-cols-2 gap-12 items-center">
          <!-- Merchant Image -->
          <div 
            @click="viewMerchant(latestMerchants[0].id)"
            class="group cursor-pointer"
          >
            <div class="aspect-[4/3] overflow-hidden rounded-nordic shadow-nordic-lg">
              <img
                :src="getMerchantCover(latestMerchants[0])"
                :alt="latestMerchants[0].name"
                class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                @error="$event.target.src='https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=800&h=600&fit=crop'"
              />
            </div>
          </div>

          <!-- Merchant Info -->
          <div class="space-y-6">
            <div>
              <div class="flex items-center space-x-3 mb-3">
                <span class="px-3 py-1 bg-primary-600 text-white text-sm font-medium rounded-nordic">
                  ⭐ 本月精選
                </span>
                <span 
                  v-if="latestMerchants[0].category"
                  class="px-3 py-1 bg-white/80 backdrop-blur-sm text-neutral-700 text-sm font-medium rounded-nordic"
                >
                  {{ latestMerchants[0].category }}
                </span>
              </div>
              <h1 class="text-4xl md:text-5xl font-bold text-neutral-900 mb-4 tracking-tight">
                {{ latestMerchants[0].name }}
              </h1>
              <p class="text-lg text-neutral-600 leading-relaxed mb-6">
                {{ latestMerchants[0].description || '花蓮在地優質商家，提供最佳商品與服務' }}
              </p>
            </div>

            <!-- Merchant Stats -->
            <div class="flex items-center space-x-6">
              <div class="flex items-center">
                <svg class="w-6 h-6 text-yellow-400 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                </svg>
                <span class="text-2xl font-bold text-neutral-900">
                  {{ latestMerchants[0].rating?.toFixed(1) || '5.0' }}
                </span>
                <span class="text-neutral-500 ml-2">
                  ({{ latestMerchants[0].review_count || 0 }} 評價)
                </span>
              </div>
              
              <div v-if="featuredProducts.length > 0" class="flex items-center text-neutral-600">
                <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4" />
                </svg>
                <span class="font-medium">{{ featuredProducts.length }} 項商品</span>
              </div>
            </div>

            <!-- Address -->
            <div v-if="latestMerchants[0].address" class="flex items-start text-neutral-600">
              <svg class="w-5 h-5 mr-2 mt-0.5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
              <span>{{ latestMerchants[0].address }}</span>
            </div>

            <!-- CTA Buttons -->
            <div class="flex flex-wrap gap-4 pt-4">
              <button
                @click="viewMerchant(latestMerchants[0].id)"
                class="px-8 py-3 bg-primary-600 text-white rounded-nordic font-semibold hover:bg-primary-700 hover:shadow-nordic-lg transition-all"
              >
                查看商品
              </button>
              <router-link
                to="/merchants"
                class="px-8 py-3 bg-white text-neutral-700 rounded-nordic font-semibold hover:shadow-nordic-lg transition-all border-2 border-neutral-200"
              >
                探索更多商家
              </router-link>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-else class="text-center py-16">
          <div class="text-6xl mb-4">🏪</div>
          <p class="text-neutral-600 text-xl">目前還沒有精選商家</p>
        </div>
      </div>
    </section>

    <!-- Featured Merchants Section -->
    <section class="py-16 bg-background-warm">
      <div class="container-nordic">
        <div class="flex justify-between items-center mb-8">
          <div>
            <h2 class="text-3xl font-bold text-neutral-900 mb-2">最新商家</h2>
            <p class="text-neutral-600">花蓮在地最新加入的店家</p>
          </div>
          <router-link to="/merchants" class="btn-outline">
            查看更多
          </router-link>
        </div>

        <!-- Loading State -->
        <div v-if="loading" class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div v-for="i in 3" :key="i" class="card-nordic animate-pulse">
            <div class="aspect-video bg-neutral-200 rounded-nordic mb-4"></div>
            <div class="space-y-2">
              <div class="h-6 bg-neutral-200 rounded w-3/4"></div>
              <div class="h-4 bg-neutral-200 rounded w-1/2"></div>
            </div>
          </div>
        </div>

        <!-- Merchants List -->
        <div v-else-if="latestMerchants.length > 1" class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div
            v-for="merchant in latestMerchants.slice(1)"
            :key="merchant.id"
            @click="viewMerchant(merchant.id)"
            class="card-nordic hover-lift cursor-pointer overflow-hidden group"
          >
            <!-- Merchant Cover Image -->
            <div class="aspect-video overflow-hidden rounded-nordic mb-4">
              <img
                :src="getMerchantCover(merchant)"
                :alt="merchant.name"
                class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                @error="$event.target.src='https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400&h=300&fit=crop'"
              />
            </div>

            <!-- Merchant Info -->
            <div class="space-y-2">
              <div class="flex items-start justify-between">
                <h3 class="text-xl font-semibold text-neutral-900 group-hover:text-primary-600 transition-colors">
                  {{ merchant.name }}
                </h3>
                <span 
                  v-if="merchant.category"
                  class="px-2 py-1 text-xs font-medium bg-primary-100 text-primary-700 rounded-nordic"
                >
                  {{ merchant.category }}
                </span>
              </div>
              
              <p class="text-sm text-neutral-600 line-clamp-2">
                {{ merchant.description || '暫無描述' }}
              </p>

              <!-- Rating -->
              <div class="flex items-center space-x-2">
                <div class="flex items-center">
                  <svg class="w-5 h-5 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                  <span class="ml-1 text-sm font-medium text-neutral-900">
                    {{ merchant.rating?.toFixed(1) || '5.0' }}
                  </span>
                </div>
                <span class="text-sm text-neutral-500">
                  ({{ merchant.review_count || 0 }} 評價)
                </span>
              </div>

              <!-- Address -->
              <div v-if="merchant.address" class="flex items-center text-sm text-neutral-500">
                <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
                <span class="line-clamp-1">{{ merchant.address }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Empty State -->
        <div v-else class="text-center py-12">
          <div class="text-6xl mb-4">🏪</div>
          <p class="text-neutral-600">目前還沒有商家</p>
        </div>
      </div>
    </section>

    <!-- Featured Products Section -->
    <section v-if="featuredProducts.length > 0" class="py-16 bg-white">
      <div class="container-nordic">
        <div class="flex justify-between items-center mb-8">
          <div>
            <h2 class="text-3xl font-bold text-neutral-900 mb-2">精選商品</h2>
            <p class="text-neutral-600">來自 {{ latestMerchants[0]?.name }} 的熱門商品</p>
          </div>
          <button 
            v-if="latestMerchants[0]"
            @click="viewMerchant(latestMerchants[0].id)"
            class="btn-outline"
          >
            查看店家
          </button>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <div
            v-for="product in featuredProducts"
            :key="product.id"
            @click="viewProduct(product.id)"
            class="card-nordic hover-lift cursor-pointer overflow-hidden group"
          >
            <!-- Product Image -->
            <div class="aspect-square overflow-hidden rounded-nordic mb-4 bg-neutral-100">
              <img
                :src="getProductImage(product)"
                :alt="product.name"
                class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                @error="$event.target.src='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop'"
              />
            </div>

            <!-- Product Info -->
            <div class="space-y-2">
              <div class="flex items-start justify-between gap-2">
                <h3 class="text-lg font-semibold text-neutral-900 group-hover:text-primary-600 transition-colors line-clamp-2 flex-1">
                  {{ product.name }}
                </h3>
                <span 
                  v-if="product.is_featured"
                  class="flex-shrink-0 px-2 py-1 text-xs font-medium bg-yellow-100 text-yellow-700 rounded-nordic"
                >
                  ⭐ 精選
                </span>
              </div>

              <p class="text-sm text-neutral-600 line-clamp-2">
                {{ product.description || '暫無描述' }}
              </p>

              <!-- Price -->
              <div class="flex items-baseline space-x-2">
                <span class="text-2xl font-bold text-primary-600">
                  {{ formatPrice(product.price) }}
                </span>
                <span 
                  v-if="product.original_price && product.original_price > product.price"
                  class="text-sm text-neutral-400 line-through"
                >
                  {{ formatPrice(product.original_price) }}
                </span>
              </div>

              <!-- Stock Info -->
              <div class="flex items-center justify-between text-sm">
                <span 
                  v-if="product.stock > 0"
                  class="text-neutral-500"
                >
                  庫存: {{ product.stock }}
                </span>
                <span 
                  v-else
                  class="text-red-500 font-medium"
                >
                  已售完
                </span>
                
                <span v-if="product.sales_count" class="text-neutral-400">
                  已售 {{ product.sales_count }}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="py-16 bg-white">
      <div class="container-nordic">
        <div class="text-center mb-12">
          <h2 class="text-3xl font-bold text-neutral-900 mb-3">平台特色</h2>
          <p class="text-neutral-600">為什麼選擇花蓮商家網</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-nordic flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 20l-5.447-2.724A1 1 0 013 16.382V5.618a1 1 0 011.447-.894L9 7m0 13l6-3m-6 3V7m6 10l4.553 2.276A1 1 0 0021 18.382V7.618a1 1 0 00-.553-.894L15 4m0 13V4m0 0L9 7" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-neutral-900 mb-2">地圖導航</h3>
            <p class="text-neutral-600">整合 Google Maps，輕鬆找到附近商家</p>
          </div>

          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-nordic flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-neutral-900 mb-2">線上購物</h3>
            <p class="text-neutral-600">隨時隨地瀏覽商品，快速下單</p>
          </div>

          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-nordic flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z" />
              </svg>
            </div>
            <h3 class="text-xl font-semibold text-neutral-900 mb-2">評價系統</h3>
            <p class="text-neutral-600">真實用戶評價，幫助您做出最佳選擇</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="py-16 bg-gradient-to-r from-primary-600 to-primary-700">
      <div class="container-nordic text-center">
        <h2 class="text-3xl font-bold text-white mb-4">準備開始探索了嗎？</h2>
        <p class="text-primary-100 text-lg mb-8">立即註冊，享受更多會員專屬優惠</p>
        <div class="flex justify-center space-x-4">
          <router-link to="/register" class="px-8 py-3 bg-white text-primary-700 rounded-nordic font-semibold hover:shadow-nordic-lg transition-all">
            立即註冊
          </router-link>
          <router-link to="/merchants" class="px-8 py-3 bg-primary-800 text-white rounded-nordic font-semibold hover:bg-primary-900 transition-all">
            開始探索
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>
