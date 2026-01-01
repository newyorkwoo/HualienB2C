<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { merchantService } from '@/services/merchant.service'
import productService from '@/services/product.service'
import Button from '@/components/common/Button.vue'
import Modal from '@/components/common/Modal.vue'

const route = useRoute()
const router = useRouter()

const loading = ref(true)
const activeTab = ref('products') // 'products', 'about', 'reviews'
const showReviewModal = ref(false)
const newReview = ref({
  rating: 5,
  comment: ''
})

const merchant = ref(null)
const products = ref([])
const reviews = ref([])

// 獲取商家詳情
const fetchMerchantDetail = async () => {
  try {
    loading.value = true
    const merchantId = route.params.id
    
    // 獲取商家信息
    const merchantResponse = await merchantService.getMerchant(merchantId)
    if (merchantResponse.success) {
      merchant.value = merchantResponse.data
    }
    
    // 獲取商家商品
    const productsResponse = await productService.getProducts({
      merchant_id: merchantId,
      is_active: true
    })
    if (productsResponse.success) {
      products.value = Array.isArray(productsResponse.data)
        ? productsResponse.data
        : (productsResponse.data.products || [])
    }
  } catch (error) {
    console.error('獲取商家資料失敗:', error)
  } finally {
    loading.value = false
  }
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
    const images = typeof product.images === 'string' ? JSON.parse(product.images) : product.images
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
const getMerchantCover = () => {
  return merchant.value?.cover_image_url || merchant.value?.logo_url || 'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=1200&h=400&fit=crop'
}

const ratingDistribution = computed(() => {
  const dist = { 5: 0, 4: 0, 3: 0, 2: 0, 1: 0 }
  reviews.value.forEach(r => dist[r.rating]++)
  return dist
})

const goToProduct = (productId) => {
  router.push(`/products/${productId}`)
}

const submitReview = () => {
  if (!newReview.value.comment.trim()) {
    alert('請填寫評價內容')
    return
  }
  
  reviews.value.unshift({
    id: reviews.value.length + 1,
    user: '當前用戶',
    rating: newReview.value.rating,
    comment: newReview.value.comment,
    date: new Date().toISOString().split('T')[0],
    images: []
  })
  
  showReviewModal.value = false
  newReview.value = { rating: 5, comment: '' }
}

onMounted(() => {
  fetchMerchantDetail()
})
</script>

<template>
  <div class="space-y-6">
    <!-- Loading State -->
    <div v-if="loading" class="animate-pulse">
      <div class="h-80 bg-neutral-200 rounded-2xl mb-6"></div>
      <div class="h-12 bg-neutral-200 rounded w-1/3 mb-6"></div>
      <div class="grid grid-cols-4 gap-6">
        <div v-for="i in 4" :key="i" class="h-64 bg-neutral-200 rounded-2xl"></div>
      </div>
    </div>

    <!-- Content -->
    <template v-else-if="merchant">
      <!-- 返回按鈕 -->
      <Button variant="outline" @click="router.back()">
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
        </svg>
        返回列表
      </Button>

      <!-- 商家封面 -->
      <div class="relative h-80 rounded-2xl overflow-hidden">
        <img 
          :src="getMerchantCover()" 
          :alt="merchant.name" 
          class="w-full h-full object-cover"
          @error="$event.target.src='https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=1200&h=400&fit=crop'"
        />
        <div class="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent"></div>
        <div class="absolute bottom-6 left-6 right-6 text-white">
          <div class="flex items-center space-x-3 mb-2">
            <span class="px-3 py-1 text-sm font-medium rounded-full bg-green-600">
              營業中
            </span>
            <span class="px-3 py-1 text-sm font-medium rounded-full bg-white/20 backdrop-blur-sm">
              {{ merchant.category }}
            </span>
          </div>
          <h1 class="text-4xl font-bold">{{ merchant.name }}</h1>
          <div class="flex items-center mt-2 space-x-4">
            <div class="flex items-center">
              <svg class="w-5 h-5 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
              <span class="ml-1 font-semibold">{{ merchant.rating.toFixed(1) }}</span>
            </div>
            <span>({{ merchant.review_count }} 則評價)</span>
          </div>
        </div>
      </div>

      <!-- 標籤頁導航 -->
      <div class="card-nordic">
        <div class="flex space-x-4 border-b border-neutral-200">
          <button
            @click="activeTab = 'products'"
            :class="[
              'px-4 py-3 font-medium transition-colors relative',
              activeTab === 'products' ? 'text-sage-600' : 'text-neutral-600 hover:text-neutral-900'
            ]"
          >
            商品列表
            <div v-if="activeTab === 'products'" class="absolute bottom-0 left-0 right-0 h-0.5 bg-sage-600"></div>
          </button>
          <button
            @click="activeTab = 'about'"
            :class="[
              'px-4 py-3 font-medium transition-colors relative',
              activeTab === 'about' ? 'text-sage-600' : 'text-neutral-600 hover:text-neutral-900'
            ]"
          >
            商家資訊
            <div v-if="activeTab === 'about'" class="absolute bottom-0 left-0 right-0 h-0.5 bg-sage-600"></div>
          </button>
          <button
            @click="activeTab = 'reviews'"
            :class="[
              'px-4 py-3 font-medium transition-colors relative',
              activeTab === 'reviews' ? 'text-sage-600' : 'text-neutral-600 hover:text-neutral-900'
            ]"
          >
            顧客評價
            <div v-if="activeTab === 'reviews'" class="absolute bottom-0 left-0 right-0 h-0.5 bg-sage-600"></div>
          </button>
        </div>
      </div>

      <!-- 商品列表 -->
      <div v-if="activeTab === 'products'">
        <div v-if="products.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div
            v-for="product in products"
            :key="product.id"
            class="card-nordic group cursor-pointer hover:shadow-lg transition-shadow"
            @click="goToProduct(product.id)"
          >
            <div class="relative h-48 rounded-lg overflow-hidden mb-4">
              <img 
                :src="getProductImage(product)" 
                :alt="product.name" 
                class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                @error="$event.target.src='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop'"
              />
            </div>
            <h3 class="font-bold text-neutral-900 mb-2 group-hover:text-sage-600 transition-colors">{{ product.name }}</h3>
            <div class="flex items-center justify-between">
              <span class="text-lg font-bold text-terra-600">{{ formatPrice(product.price) }}</span>
              <span class="text-sm text-neutral-500">已售 {{ product.sales_count }}</span>
            </div>
            <div class="mt-2 text-sm text-neutral-600">
              庫存：{{ product.stock }} 件
            </div>
          </div>
        </div>
        <div v-else class="text-center py-16">
          <div class="text-6xl mb-4">📦</div>
          <p class="text-neutral-600 text-xl">目前還沒有商品</p>
        </div>
      </div>

      <!-- 商家資訊 -->
      <div v-if="activeTab === 'about'" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div class="lg:col-span-2 space-y-6">
          <!-- 關於商家 -->
          <div class="card-nordic">
            <h2 class="text-xl font-bold text-neutral-900 mb-4">關於我們</h2>
            <p class="text-neutral-700 leading-relaxed">{{ merchant.description || '暫無描述' }}</p>
          </div>

          <!-- 營業時間 -->
          <div v-if="merchant.business_hours" class="card-nordic">
            <h2 class="text-xl font-bold text-neutral-900 mb-4">營業時間</h2>
            <p class="text-neutral-700">{{ merchant.business_hours }}</p>
          </div>
        </div>

        <div class="space-y-6">
          <!-- 聯絡資訊 -->
          <div class="card-nordic">
            <h2 class="text-xl font-bold text-neutral-900 mb-4">聯絡資訊</h2>
            <div class="space-y-3">
              <div v-if="merchant.address" class="flex items-start">
                <svg class="w-5 h-5 text-sage-600 mt-0.5 mr-3 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M5.05 4.05a7 7 0 119.9 9.9L10 18.9l-4.95-4.95a7 7 0 010-9.9zM10 11a2 2 0 100-4 2 2 0 000 4z" clip-rule="evenodd" />
                </svg>
                <span class="text-neutral-700">{{ merchant.address }}</span>
              </div>
              <div v-if="merchant.phone" class="flex items-center">
                <svg class="w-5 h-5 text-sage-600 mr-3 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M2 3a1 1 0 011-1h2.153a1 1 0 01.986.836l.74 4.435a1 1 0 01-.54 1.06l-1.548.773a11.037 11.037 0 006.105 6.105l.774-1.548a1 1 0 011.059-.54l4.435.74a1 1 0 01.836.986V17a1 1 0 01-1 1h-2C7.82 18 2 12.18 2 5V3z" />
                </svg>
                <span class="text-neutral-700">{{ merchant.phone }}</span>
              </div>
              <div v-if="merchant.email" class="flex items-center">
                <svg class="w-5 h-5 text-sage-600 mr-3 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M2.003 5.884L10 9.882l7.997-3.998A2 2 0 0016 4H4a2 2 0 00-1.997 1.884z" />
                  <path d="M18 8.118l-8 4-8-4V14a2 2 0 002 2h12a2 2 0 002-2V8.118z" />
                </svg>
                <span class="text-neutral-700">{{ merchant.email }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 顧客評價 -->
      <div v-if="activeTab === 'reviews'" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 評價統計 -->
        <div class="card-nordic">
          <div class="text-center mb-6">
            <div class="text-5xl font-bold text-neutral-900">{{ merchant.rating.toFixed(1) }}</div>
            <div class="flex justify-center my-2">
              <svg v-for="i in 5" :key="i" class="w-6 h-6 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
            </div>
            <div class="text-neutral-600">{{ merchant.review_count }} 則評價</div>
          </div>

          <div v-if="reviews.length > 0" class="space-y-2 mb-6">
            <div v-for="rating in [5, 4, 3, 2, 1]" :key="rating" class="flex items-center">
              <span class="text-sm text-neutral-600 w-8">{{ rating }}星</span>
              <div class="flex-1 h-2 bg-neutral-200 rounded-full mx-2 overflow-hidden">
                <div
                  class="h-full bg-yellow-400 rounded-full"
                  :style="{ width: `${(ratingDistribution[rating] / reviews.length) * 100}%` }"
                ></div>
              </div>
              <span class="text-sm text-neutral-600 w-8 text-right">{{ ratingDistribution[rating] }}</span>
            </div>
          </div>

          <Button variant="primary" class="w-full" @click="showReviewModal = true">
            撰寫評價
          </Button>
        </div>

        <!-- 評價列表 -->
        <div class="lg:col-span-2">
          <div v-if="reviews.length > 0" class="space-y-4">
            <div v-for="review in reviews" :key="review.id" class="card-nordic">
              <div class="flex items-start justify-between mb-3">
                <div>
                  <div class="font-semibold text-neutral-900">{{ review.user }}</div>
                  <div class="text-sm text-neutral-500">{{ review.date }}</div>
                </div>
                <div class="flex">
                  <svg v-for="i in review.rating" :key="i" class="w-4 h-4 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                  </svg>
                </div>
              </div>
              <p class="text-neutral-700">{{ review.comment }}</p>
            </div>
          </div>
          <div v-else class="text-center py-16">
            <div class="text-6xl mb-4">⭐</div>
            <p class="text-neutral-600 text-xl">目前還沒有評價</p>
            <p class="text-neutral-500 mt-2">成為第一位評價者吧！</p>
          </div>
        </div>
      </div>
    </template>

    <!-- Empty State -->
    <div v-else class="text-center py-16">
      <div class="text-6xl mb-4">🏪</div>
      <p class="text-neutral-600 text-xl">找不到商家資料</p>
    </div>

    <!-- 撰寫評價 Modal -->
    <Modal
      v-model="showReviewModal"
      title="撰寫評價"
      size="md"
    >
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">評分</label>
          <div class="flex space-x-2">
            <button
              v-for="i in 5"
              :key="i"
              @click="newReview.rating = i"
              class="transition-colors"
            >
              <svg
                class="w-8 h-8"
                :class="i <= newReview.rating ? 'text-yellow-400' : 'text-neutral-300'"
                fill="currentColor"
                viewBox="0 0 20 20"
              >
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
            </button>
          </div>
        </div>
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">評價內容</label>
          <textarea
            v-model="newReview.comment"
            rows="4"
            class="w-full px-4 py-3 border border-neutral-300 rounded-lg focus:ring-2 focus:ring-sage-500 focus:border-transparent"
            placeholder="分享您的購物體驗..."
          ></textarea>
        </div>
      </div>

      <template #footer>
        <div class="flex justify-end space-x-3">
          <Button variant="outline" @click="showReviewModal = false">
            取消
          </Button>
          <Button variant="primary" @click="submitReview">
            提交評價
          </Button>
        </div>
      </template>
    </Modal>
  </div>
</template>
