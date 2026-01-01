<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { merchantService } from '@/services/merchant.service'
import productService from '@/services/product.service'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'
import Select from '@/components/common/Select.vue'
import Modal from '@/components/common/Modal.vue'
import ImageUpload from '@/components/common/ImageUpload.vue'
import Table from '@/components/common/Table.vue'
import Pagination from '@/components/common/Pagination.vue'

const loading = ref(true)
const searchQuery = ref('')
const selectedCategory = ref('')
const showProductModal = ref(false)
const editingProduct = ref(null)
const merchantId = ref(null)

const productForm = ref({
  name: '',
  category: '',
  price: '',
  stock: '',
  description: '',
  images: []
})

const categories = [
  { value: '食品', label: '食品' },
  { value: '服飾', label: '服飾' },
  { value: '工藝品', label: '工藝品' },
  { value: '其他', label: '其他' }
]

const products = ref([])

const tableColumns = [
  { key: 'name', label: '商品名稱' },
  { key: 'category', label: '分類' },
  { key: 'price', label: '價格' },
  { key: 'stock', label: '庫存' },
  { key: 'status', label: '狀態' },
  { key: 'sales', label: '銷量' },
  { key: 'actions', label: '操作' }
]

const currentPage = ref(1)
const itemsPerPage = 10
const totalPages = computed(() => Math.ceil(filteredProducts.value.length / itemsPerPage))

const filteredProducts = computed(() => {
  let result = products.value
  
  if (searchQuery.value) {
    result = result.filter(p => 
      p.name.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  }
  
  if (selectedCategory.value) {
    result = result.filter(p => p.category === selectedCategory.value)
  }
  
  return result
})

const paginatedProducts = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  const end = start + itemsPerPage
  return filteredProducts.value.slice(start, end)
})

// 獲取商家商品列表
const fetchProducts = async () => {
  try {
    loading.value = true
    
    // 獲取當前登錄商家的信息
    // 注意：這裡需要獲取當前用戶關聯的商家，而不是列表的第一個
    const merchantResponse = await merchantService.getMerchants({ 
      per_page: 100  // 獲取更多商家，確保能找到當前用戶的商家
    })
    
    if (merchantResponse.success) {
      const merchants = Array.isArray(merchantResponse.data)
        ? merchantResponse.data
        : (merchantResponse.data.merchants || merchantResponse.data.data || [])
      
      // 從 auth store 獲取當前用戶信息
      const authStore = useAuthStore()
      const currentUser = authStore.user
      
      // 查找當前用戶對應的商家（通過 user_id 匹配）
      const currentMerchant = merchants.find(m => m.user_id === currentUser?.id)
      
      if (currentMerchant) {
        merchantId.value = currentMerchant.id
        
        // 獲取該商家的所有商品
        const productsResponse = await productService.getProducts({
          merchant_id: merchantId.value
        })
        
        if (productsResponse.success) {
          const rawProducts = Array.isArray(productsResponse.data)
            ? productsResponse.data
            : (productsResponse.data.products || [])
          
          // 轉換產品數據格式
          products.value = rawProducts.map(p => ({
            id: p.id,
            name: p.name,
            category: p.category,
            price: p.price,
            stock: p.stock_quantity || 0,
            status: p.is_active ? '上架中' : '已下架',
            sales: 0, // TODO: 從訂單統計獲取
            description: p.description,
            images: p.images
          }))
        }
      } else {
        console.error('未找到當前用戶對應的商家')
        alert('未找到商家資訊，請確認您的帳號已關聯商家')
      }
    }
  } catch (error) {
    console.error('獲取商品列表失敗:', error)
    alert('獲取商品列表失敗')
  } finally {
    loading.value = false
  }
}

const openAddModal = () => {
  editingProduct.value = null
  productForm.value = {
    name: '',
    category: '',
    price: '',
    stock: '',
    description: '',
    images: []
  }
  showProductModal.value = true
}

const openEditModal = (product) => {
  editingProduct.value = product
  productForm.value = { ...product }
  showProductModal.value = true
}

const saveProduct = () => {
  if (editingProduct.value) {
    // 更新商品
    const index = products.value.findIndex(p => p.id === editingProduct.value.id)
    if (index !== -1) {
      products.value[index] = { ...products.value[index], ...productForm.value }
    }
  } else {
    // 新增商品
    products.value.push({
      id: Date.now(),
      ...productForm.value,
      price: Number(productForm.value.price),
      stock: Number(productForm.value.stock),
      status: '上架中',
      sales: 0
    })
  }
  showProductModal.value = false
}

const deleteProduct = (product) => {
  if (confirm(`確定要刪除「${product.name}」嗎？`)) {
    const index = products.value.findIndex(p => p.id === product.id)
    if (index !== -1) {
      products.value.splice(index, 1)
    }
  }
}

const toggleStatus = (product) => {
  product.status = product.status === '上架中' ? '已下架' : '上架中'
}

const handleImageUpload = (files) => {
  productForm.value.images = files
}

onMounted(() => {
  fetchProducts()
})
</script>

<template>
  <div class="space-y-6">
    <!-- Loading State -->
    <div v-if="loading" class="space-y-6">
      <div class="animate-pulse">
        <div class="h-10 bg-neutral-200 rounded w-1/3 mb-6"></div>
        <div class="h-64 bg-neutral-200 rounded-2xl"></div>
      </div>
    </div>

    <!-- Content -->
    <template v-else>
    <!-- 標題和新增按鈕 -->
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-3xl font-bold text-neutral-900">商品管理</h1>
        <p class="mt-2 text-neutral-600">管理您的商品資訊</p>
      </div>
      <Button @click="openAddModal">
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        新增商品
      </Button>
    </div>

    <!-- 搜尋和篩選 -->
    <div class="card-nordic">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Input
          v-model="searchQuery"
          placeholder="搜尋商品名稱..."
        />
        <Select
          v-model="selectedCategory"
          :options="[{ value: '', label: '全部分類' }, ...categories]"
          placeholder="選擇分類"
        />
      </div>
    </div>

    <!-- 統計卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">全部商品</p>
        <p class="text-2xl font-bold text-neutral-900 mt-1">{{ products.length }}</p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">上架中</p>
        <p class="text-2xl font-bold text-green-600 mt-1">
          {{ products.filter(p => p.status === '上架中').length }}
        </p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">已下架</p>
        <p class="text-2xl font-bold text-neutral-600 mt-1">
          {{ products.filter(p => p.status === '已下架').length }}
        </p>
      </div>
      <div class="card-nordic">
        <p class="text-sm text-neutral-600">庫存不足</p>
        <p class="text-2xl font-bold text-red-600 mt-1">
          {{ products.filter(p => p.stock < 10).length }}
        </p>
      </div>
    </div>

    <!-- 商品列表 -->
    <Table :columns="tableColumns" :data="paginatedProducts">
      <template #cell-price="{ value }">
        NT$ {{ value }}
      </template>
      <template #cell-stock="{ value }">
        <span :class="value < 10 ? 'text-red-600 font-semibold' : 'text-neutral-900'">
          {{ value }}
        </span>
      </template>
      <template #cell-status="{ value }">
        <span :class="[
          'px-2 py-1 text-xs font-medium rounded-full',
          value === '上架中' ? 'bg-green-100 text-green-800' : 'bg-neutral-100 text-neutral-800'
        ]">
          {{ value }}
        </span>
      </template>
      <template #cell-actions="{ row }">
        <div class="flex items-center space-x-2">
          <button
            @click.stop="openEditModal(row)"
            class="text-primary-600 hover:text-primary-700"
            title="編輯"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
            </svg>
          </button>
          <button
            @click.stop="toggleStatus(row)"
            :class="row.status === '上架中' ? 'text-yellow-600 hover:text-yellow-700' : 'text-green-600 hover:text-green-700'"
            :title="row.status === '上架中' ? '下架' : '上架'"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
            </svg>
          </button>
          <button
            @click.stop="deleteProduct(row)"
            class="text-red-600 hover:text-red-700"
            title="刪除"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
            </svg>
          </button>
        </div>
      </template>
    </Table>

    <!-- 分頁 -->
    <Pagination
      v-if="totalPages > 1"
      :current-page="currentPage"
      :total-pages="totalPages"
      :total="filteredProducts.length"
      :per-page="itemsPerPage"
      @page-change="currentPage = $event"
    />

    <!-- 商品編輯 Modal -->
    <Modal
      v-model="showProductModal"
      :title="editingProduct ? '編輯商品' : '新增商品'"
      size="lg"
    >
      <div class="space-y-4">
        <Input
          v-model="productForm.name"
          label="商品名稱"
          placeholder="請輸入商品名稱"
          required
        />
        
        <Select
          v-model="productForm.category"
          label="商品分類"
          :options="categories"
          placeholder="選擇分類"
          required
        />
        
        <div class="grid grid-cols-2 gap-4">
          <Input
            v-model="productForm.price"
            label="價格"
            type="number"
            placeholder="0"
            required
          />
          <Input
            v-model="productForm.stock"
            label="庫存"
            type="number"
            placeholder="0"
            required
          />
        </div>
        
        <Input
          v-model="productForm.description"
          label="商品描述"
          type="textarea"
          :rows="4"
          placeholder="請輸入商品描述..."
        />
        
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">商品圖片</label>
          <ImageUpload
            multiple
            @upload="handleImageUpload"
          />
        </div>
      </div>
      
      <template #footer>
        <div class="flex justify-end space-x-3">
          <Button variant="outline" @click="showProductModal = false">
            取消
          </Button>
          <Button @click="saveProduct">
            {{ editingProduct ? '儲存' : '新增' }}
          </Button>
        </div>
      </template>
    </Modal>
    </template>
  </div>
</template>
