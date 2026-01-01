<template>
  <div class="min-h-screen bg-sand-50 py-8">
    <div class="max-w-4xl mx-auto px-4">
      <h1 class="text-3xl font-bold text-stone-gray-800 mb-8">前後端整合測試</h1>

      <!-- 測試結果總覽 -->
      <div class="bg-white rounded-lg shadow-sm p-6 mb-6">
        <h2 class="text-xl font-semibold mb-4">測試結果</h2>
        <div class="grid grid-cols-3 gap-4">
          <div class="text-center">
            <div class="text-3xl font-bold text-sage-600">{{ passedTests }}</div>
            <div class="text-sm text-stone-gray-600">通過</div>
          </div>
          <div class="text-center">
            <div class="text-3xl font-bold text-terra-600">{{ failedTests }}</div>
            <div class="text-sm text-stone-gray-600">失敗</div>
          </div>
          <div class="text-center">
            <div class="text-3xl font-bold text-stone-gray-600">{{ totalTests }}</div>
            <div class="text-sm text-stone-gray-600">總計</div>
          </div>
        </div>
      </div>

      <!-- 測試項目 -->
      <div class="space-y-4">
        <div
          v-for="test in tests"
          :key="test.name"
          class="bg-white rounded-lg shadow-sm p-4"
        >
          <div class="flex items-center justify-between mb-2">
            <h3 class="font-semibold text-stone-gray-800">{{ test.name }}</h3>
            <span
              v-if="test.status === 'passed'"
              class="px-3 py-1 bg-sage-100 text-sage-700 rounded-full text-sm"
            >
              ✓ 通過
            </span>
            <span
              v-else-if="test.status === 'failed'"
              class="px-3 py-1 bg-terra-100 text-terra-700 rounded-full text-sm"
            >
              ✗ 失敗
            </span>
            <span
              v-else-if="test.status === 'running'"
              class="px-3 py-1 bg-stone-gray-100 text-stone-gray-700 rounded-full text-sm"
            >
              ⟳ 測試中...
            </span>
            <span
              v-else
              class="px-3 py-1 bg-stone-gray-100 text-stone-gray-600 rounded-full text-sm"
            >
              ○ 待測試
            </span>
          </div>
          
          <p class="text-sm text-stone-gray-600 mb-2">{{ test.description }}</p>
          
          <div v-if="test.result" class="mt-2 p-3 bg-sand-50 rounded text-xs">
            <pre class="whitespace-pre-wrap">{{ test.result }}</pre>
          </div>
          
          <div v-if="test.error" class="mt-2 p-3 bg-terra-50 rounded text-xs text-terra-700">
            <strong>錯誤:</strong> {{ test.error }}
          </div>
        </div>
      </div>

      <!-- 操作按鈕 -->
      <div class="mt-6 flex gap-4">
        <button
          @click="runAllTests"
          :disabled="isRunning"
          class="px-6 py-3 bg-sage-600 text-white rounded-lg hover:bg-sage-700 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {{ isRunning ? '測試中...' : '執行所有測試' }}
        </button>
        
        <button
          @click="clearResults"
          class="px-6 py-3 bg-stone-gray-200 text-stone-gray-700 rounded-lg hover:bg-stone-gray-300"
        >
          清除結果
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { authService } from '@/services/auth.service'
import { merchantService } from '@/services/merchant.service'
import productService from '@/services/product.service'
import { orderService } from '@/services/order.service'
import { reviewService } from '@/services/review.service'

const isRunning = ref(false)

const tests = ref([
  {
    name: '1. 後端健康檢查',
    description: '檢查後端服務是否正常運行',
    status: 'pending',
    result: null,
    error: null,
    fn: async () => {
      const response = await fetch('http://localhost:8000/health')
      const data = await response.json()
      return data
    }
  },
  {
    name: '2. 用戶註冊',
    description: '測試用戶註冊功能',
    status: 'pending',
    result: null,
    error: null,
    fn: async () => {
      const testUser = {
        email: `test${Date.now()}@example.com`,
        username: '測試用戶',
        password: 'test123456',
        role: 'customer'
      }
      const response = await authService.register(testUser)
      return response
    }
  },
  {
    name: '3. 用戶登入',
    description: '測試用戶登入功能',
    status: 'pending',
    result: null,
    error: null,
    fn: async () => {
      const credentials = {
        email: 'test@example.com',
        password: 'test123456'
      }
      const response = await authService.login(credentials)
      return response
    }
  },
  {
    name: '4. 獲取商家列表',
    description: '測試獲取商家列表 API',
    status: 'pending',
    result: null,
    error: null,
    fn: async () => {
      const response = await merchantService.getMerchants({ page: 1, per_page: 5 })
      return response
    }
  },
  {
    name: '5. 獲取商品列表',
    description: '測試獲取商品列表 API',
    status: 'pending',
    result: null,
    error: null,
    fn: async () => {
      const response = await productService.getProducts({ page: 1, per_page: 5 })
      return response
    }
  }
])

const passedTests = computed(() => tests.value.filter(t => t.status === 'passed').length)
const failedTests = computed(() => tests.value.filter(t => t.status === 'failed').length)
const totalTests = computed(() => tests.value.length)

async function runTest(test) {
  test.status = 'running'
  test.result = null
  test.error = null

  try {
    const result = await test.fn()
    test.status = 'passed'
    test.result = JSON.stringify(result, null, 2)
  } catch (error) {
    test.status = 'failed'
    test.error = error.message || JSON.stringify(error, null, 2)
  }
}

async function runAllTests() {
  isRunning.value = true
  
  for (const test of tests.value) {
    await runTest(test)
    // 延遲一下，避免請求過快
    await new Promise(resolve => setTimeout(resolve, 500))
  }
  
  isRunning.value = false
}

function clearResults() {
  tests.value.forEach(test => {
    test.status = 'pending'
    test.result = null
    test.error = null
  })
}
</script>
