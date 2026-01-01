<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCartStore } from '@/stores/cart'
import productService from '@/services/product.service'
import { merchantService } from '@/services/merchant.service'
import Button from '@/components/common/Button.vue'

const route = useRoute()
const router = useRouter()
const cartStore = useCartStore()

const loading = ref(true)
const selectedImageIndex = ref(0)
const quantity = ref(1)
const activeTab = ref('description') // 'description', 'spec', 'reviews'

const product = ref(null)
const merchant = ref(null)
const reviews = ref([])

// 獲取商品詳情
const fetchProductDetail = async () => {
  try {
    loading.value = true
    const productId = route.params.id
    
    const response = await productService.getProduct(productId)
    if (response.success && response.data) {
      product.value = response.data
      
      // 獲取商家資訊
      if (product.value.merchant_id) {
        const merchantResponse = await merchantService.getMerchant(product.value.merchant_id)
        if (merchantResponse.success && merchantResponse.data) {
          merchant.value = merchantResponse.data
        }
      }
    }
  } catch (error) {
    console.error('獲取商品詳情失敗:', error)
  } finally {
    loading.value = false
  }
}

// 解析商品圖片
const productImages = computed(() => {
  if (!product.value?.images) {
    return ['https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&h=600&fit=crop']
  }
  try {
    const images = typeof product.value.images === 'string' 
      ? JSON.parse(product.value.images) 
      : product.value.images
    return Array.isArray(images) && images.length > 0 
      ? images 
      : ['https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&h=600&fit=crop']
  } catch {
    return ['https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&h=600&fit=crop']
  }
})

// 解析規格資訊
const specifications = computed(() => {
  if (!product.value?.specifications) return []
  try {
    const specs = typeof product.value.specifications === 'string'
      ? JSON.parse(product.value.specifications)
      : product.value.specifications
    return Object.entries(specs).map(([label, value]) => ({ label, value }))
  } catch {
    return []
  }
})

const selectedImage = computed(() => productImages.value[selectedImageIndex.value])

const discountPercentage = computed(() => {
  if (!product.value?.original_price || !product.value?.price) return 0
  return Math.round((1 - product.value.price / product.value.original_price) * 100)
})

const formatPrice = (price) => {
  return new Intl.NumberFormat('zh-TW', {
    style: 'currency',
    currency: 'TWD',
    minimumFractionDigits: 0
  }).format(price)
}

const addToCart = () => {
  if (!product.value || !merchant.value) return
  
  cartStore.addItem({
    productId: product.value.id,
    name: product.value.name,
    price: product.value.price,
    image: productImages.value[0],
    quantity: quantity.value,
    merchantId: merchant.value.id,
    merchantName: merchant.value.name
  })
  
  alert('已加入購物車')
}

const buyNow = () => {
  addToCart()
  router.push('/checkout')
}

const goToMerchant = () => {
  if (merchant.value) {
    router.push(`/merchants/${merchant.value.id}`)
  }
}

onMounted(() => {
  fetchProductDetail()
})
</script>

<template>
  <div v-if="loading" class="space-y-6">
    <!-- Loading skeleton -->
    <div class="animate-pulse space-y-6">
      <div class="h-10 w-32 bg-neutral-200 rounded"></div>
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div class="space-y-4">
          <div class="h-96 bg-neutral-200 rounded-lg"></div>
          <div class="grid grid-cols-4 gap-4">
            <div v-for="i in 4" :key="i" class="h-24 bg-neutral-200 rounded-lg"></div>
          </div>
        </div>
        <div class="space-y-4">
          <div class="h-12 bg-neutral-200 rounded w-3/4"></div>
          <div class="h-8 bg-neutral-200 rounded w-1/2"></div>
          <div class="h-32 bg-neutral-200 rounded"></div>
        </div>
      </div>
    </div>
  </div>

  <div v-else-if="product" class="space-y-6">
    <!-- 返回按鈕 -->
    <Button variant="outline" @click="router.back()">
      <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
      </svg>
      返回
    </Button>

    <!-- 商品主體 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 左側：圖片畫廊 -->
      <div class="space-y-4">
        <!-- 主圖 -->
        <div class="card-nordic p-0 overflow-hidden">
          <img 
            :src="selectedImage" 
            :alt="product.name" 
            class="w-full h-96 object-cover"
            @error="$event.target.src='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&h=600&fit=crop'"
          />
        </div>
        
        <!-- 縮圖 -->
        <div class="grid grid-cols-4 gap-4">
          <button
            v-for="(image, index) in productImages"
            :key="index"
            @click="selectedImageIndex = index"
            :class="[
              'rounded-lg overflow-hidden border-2 transition-colors',
              selectedImageIndex === index ? 'border-sage-600' : 'border-transparent hover:border-neutral-300'
            ]"
          >
            <img 
              :src="image" 
              :alt="`圖片 ${index + 1}`" 
              class="w-full h-24 object-cover"
              @error="$event.target.src='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=150&h=150&fit=crop'"
            />
          </button>
        </div>
      </div>

      <!-- 右側：商品資訊 -->
      <div class="space-y-6">
        <!-- 商品名稱 -->
        <div>
          <h1 class="text-3xl font-bold text-neutral-900 mb-2">{{ product.name }}</h1>
          <div class="flex items-center space-x-4">
            <div class="flex items-center">
              <svg class="w-5 h-5 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
              <span class="ml-1 font-semibold">{{ product.rating.toFixed(1) }}</span>
            </div>
            <span class="text-neutral-600">{{ product.review_count }} 則評價</span>
            <span class="text-neutral-600">已售 {{ product.sales_count }}</span>
          </div>
        </div>

        <!-- 價格 -->
        <div class="card-nordic bg-sand-50">
          <div class="flex items-baseline space-x-3">
            <span class="text-4xl font-bold text-terra-600">{{ formatPrice(product.price) }}</span>
            <span v-if="product.original_price" class="text-lg text-neutral-500 line-through">{{ formatPrice(product.original_price) }}</span>
            <span v-if="discountPercentage" class="px-2 py-1 bg-red-600 text-white text-sm font-medium rounded-full">
              {{ discountPercentage }}% OFF
            </span>
          </div>
        </div>

        <!-- 商家資訊 -->
        <div v-if="merchant" class="card-nordic bg-neutral-50 cursor-pointer hover:bg-neutral-100 transition-colors" @click="goToMerchant">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-neutral-600 mb-1">販售商家</p>
              <p class="font-semibold text-neutral-900">{{ merchant.name }}</p>
            </div>
            <div class="flex items-center text-sm text-neutral-600">
              <svg class="w-4 h-4 text-yellow-400 mr-1" fill="currentColor" viewBox="0 0 20 20">
                <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
              </svg>
              {{ merchant.rating.toFixed(1) }}
              <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
              </svg>
            </div>
          </div>
        </div>

        <!-- 庫存狀況 -->
        <div class="card-nordic">
          <div class="flex items-center justify-between mb-2">
            <span class="text-neutral-700">庫存</span>
            <span :class="product.stock > 10 ? 'text-green-600' : 'text-red-600'">
              {{ product.stock > 10 ? '充足' : `僅剩 ${product.stock} 件` }}
            </span>
          </div>
        </div>

        <!-- 數量選擇 -->
        <div class="card-nordic">
          <label class="block text-neutral-700 mb-3">數量</label>
          <div class="flex items-center space-x-4">
            <button
              @click="quantity = Math.max(1, quantity - 1)"
              class="w-10 h-10 rounded-lg border border-neutral-300 hover:bg-neutral-100 transition-colors flex items-center justify-center"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 12H4" />
              </svg>
            </button>
            <input
              v-model.number="quantity"
              type="number"
              min="1"
              :max="product.stock"
              class="w-20 h-10 text-center border border-neutral-300 rounded-lg focus:ring-2 focus:ring-sage-500 focus:border-transparent"
            />
            <button
              @click="quantity = Math.min(product.stock, quantity + 1)"
              class="w-10 h-10 rounded-lg border border-neutral-300 hover:bg-neutral-100 transition-colors flex items-center justify-center"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
              </svg>
            </button>
          </div>
        </div>

        <!-- 標籤 -->
        <div class="flex flex-wrap gap-2">
          <span
            v-for="tag in product.tags"
            :key="tag"
            class="px-3 py-1 bg-sand-100 text-sand-800 rounded-full text-sm"
          >
            {{ tag }}
          </span>
        </div>

        <!-- 操作按鈕 -->
        <div class="flex space-x-3">
          <Button variant="outline" class="flex-1" @click="addToCart">
            <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
            加入購物車
          </Button>
          <Button variant="primary" class="flex-1" @click="buyNow">
            立即購買
          </Button>
        </div>
      </div>
    </div>

    <!-- 商品詳情標籤 -->
    <div class="card-nordic">
      <div class="flex space-x-4 border-b border-neutral-200">
        <button
          @click="activeTab = 'description'"
          :class="[
            'px-4 py-3 font-medium transition-colors relative',
            activeTab === 'description' ? 'text-sage-600' : 'text-neutral-600 hover:text-neutral-900'
          ]"
        >
          商品說明
          <div v-if="activeTab === 'description'" class="absolute bottom-0 left-0 right-0 h-0.5 bg-sage-600"></div>
        </button>
        <button
          @click="activeTab = 'spec'"
          :class="[
            'px-4 py-3 font-medium transition-colors relative',
            activeTab === 'spec' ? 'text-sage-600' : 'text-neutral-600 hover:text-neutral-900'
          ]"
        >
          規格資訊
          <div v-if="activeTab === 'spec'" class="absolute bottom-0 left-0 right-0 h-0.5 bg-sage-600"></div>
        </button>
        <button
          @click="activeTab = 'reviews'"
          :class="[
            'px-4 py-3 font-medium transition-colors relative',
            activeTab === 'reviews' ? 'text-sage-600' : 'text-neutral-600 hover:text-neutral-900'
          ]"
        >
          顧客評價 ({{ reviews.length }})
          <div v-if="activeTab === 'reviews'" class="absolute bottom-0 left-0 right-0 h-0.5 bg-sage-600"></div>
        </button>
      </div>

      <!-- 商品說明 -->
      <div v-if="activeTab === 'description'" class="py-6">
        <p class="text-neutral-700 leading-relaxed">{{ product.description }}</p>
      </div>

      <!-- 規格資訊 -->
      <div v-if="activeTab === 'spec'" class="py-6">
        <div v-if="specifications.length > 0" class="space-y-3">
          <div
            v-for="spec in specifications"
            :key="spec.label"
            class="flex py-3 border-b border-neutral-100 last:border-0"
          >
            <span class="w-32 text-neutral-600">{{ spec.label }}</span>
            <span class="flex-1 text-neutral-900 font-medium">{{ spec.value }}</span>
          </div>
        </div>
        <div v-else class="text-center text-neutral-500 py-8">
          暫無規格資訊
        </div>
      </div>

      <!-- 顧客評價 -->
      <div v-if="activeTab === 'reviews'" class="py-6">
        <div v-if="reviews.length > 0" class="space-y-4">
          <div v-for="review in reviews" :key="review.id" class="pb-4 border-b border-neutral-100 last:border-0">
            <div class="flex items-start justify-between mb-2">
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
        <div v-else class="text-center text-neutral-500 py-8">
          尚無評價
        </div>
      </div>
    </div>
  </div>

  <div v-else class="text-center py-12">
    <p class="text-lg text-neutral-600">找不到商品</p>
  </div>
</template>
