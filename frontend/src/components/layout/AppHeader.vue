<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useCartStore } from '@/stores/cart'

const router = useRouter()
const authStore = useAuthStore()
const cartStore = useCartStore()

const mobileMenuOpen = ref(false)
const searchQuery = ref('')
const showSearchBar = ref(false)

const handleLogout = async () => {
  await authStore.logout()
  router.push('/login')
}

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    router.push({
      path: '/merchants',
      query: { search: searchQuery.value.trim() }
    })
    searchQuery.value = ''
    showSearchBar.value = false
  }
}

const toggleSearch = () => {
  showSearchBar.value = !showSearchBar.value
  if (showSearchBar.value) {
    // 使用 nextTick 確保 input 元素已渲染
    setTimeout(() => {
      document.getElementById('search-input')?.focus()
    }, 100)
  }
}
</script>

<template>
  <header class="sticky top-0 z-50 bg-white/95 backdrop-blur-sm border-b border-neutral-200 shadow-nordic">
    <nav class="container-nordic">
      <div class="flex items-center justify-between h-16">
        <!-- Logo -->
        <router-link to="/" class="flex items-center space-x-2 group">
          <div class="w-10 h-10 bg-gradient-to-br from-primary-500 to-primary-700 rounded-nordic flex items-center justify-center">
            <span class="text-white text-xl font-bold">花</span>
          </div>
          <span class="text-xl font-semibold text-neutral-900 tracking-tight">
            花蓮商家網
          </span>
        </router-link>

        <!-- Desktop Navigation -->
        <div class="hidden md:flex items-center space-x-8">
          <router-link 
            to="/" 
            class="text-neutral-700 hover:text-primary-600 transition-colors font-medium"
          >
            首頁
          </router-link>
          <router-link 
            to="/merchants" 
            class="text-neutral-700 hover:text-primary-600 transition-colors font-medium"
          >
            探索商家
          </router-link>
          
          <!-- Categories Dropdown -->
          <div class="relative group">
            <button class="text-neutral-700 hover:text-primary-600 transition-colors font-medium">
              分類
            </button>
            <div class="absolute left-0 mt-2 w-48 bg-white rounded-nordic shadow-nordic-lg opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200">
              <router-link to="/merchants?category=food" class="block px-4 py-3 hover:bg-neutral-50 transition-colors">
                🍜 食 - 餐飲美食
              </router-link>
              <router-link to="/merchants?category=fashion" class="block px-4 py-3 hover:bg-neutral-50 transition-colors">
                👔 衣 - 服飾配件
              </router-link>
              <router-link to="/merchants?category=accommodation" class="block px-4 py-3 hover:bg-neutral-50 transition-colors">
                🏠 住 - 住宿旅館
              </router-link>
              <router-link to="/merchants?category=transportation" class="block px-4 py-3 hover:bg-neutral-50 transition-colors">
                🚗 行 - 交通旅遊
              </router-link>
            </div>
          </div>
        </div>

        <!-- Right Section -->
        <div class="flex items-center space-x-4">
          <!-- Search Bar -->
          <div class="relative hidden md:block">
            <button
              @click="toggleSearch"
              class="p-2 text-neutral-700 hover:text-primary-600 transition-colors"
              title="搜尋"
            >
              <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </button>
            
            <!-- Search Input (Expandable) -->
            <div 
              v-if="showSearchBar"
              class="absolute right-0 top-full mt-2 w-80 bg-white rounded-nordic shadow-nordic-lg p-2 animate-fade-in"
            >
              <form @submit.prevent="handleSearch" class="flex items-center">
                <input
                  id="search-input"
                  v-model="searchQuery"
                  type="text"
                  placeholder="搜尋商家或商品..."
                  class="flex-1 px-4 py-2 border border-neutral-300 rounded-l-nordic focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                />
                <button
                  type="submit"
                  class="px-4 py-2 bg-primary-600 text-white rounded-r-nordic hover:bg-primary-700 transition-colors"
                >
                  搜尋
                </button>
              </form>
            </div>
          </div>

          <!-- Cart -->
          <router-link 
            to="/cart" 
            class="relative p-2 text-neutral-700 hover:text-primary-600 transition-colors"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
            <span 
              v-if="cartStore.itemCount > 0"
              class="absolute -top-1 -right-1 w-5 h-5 bg-primary-600 text-white text-xs rounded-full flex items-center justify-center font-medium"
            >
              {{ cartStore.itemCount }}
            </span>
          </router-link>

          <!-- User Menu -->
          <div v-if="authStore.isAuthenticated" class="relative group">
            <button class="flex items-center space-x-2 p-2 rounded-nordic hover:bg-neutral-100 transition-colors">
              <div class="w-8 h-8 bg-primary-100 rounded-full flex items-center justify-center">
                <span class="text-primary-700 font-medium text-sm">
                  {{ authStore.user?.username?.[0] || 'U' }}
                </span>
              </div>
            </button>
            
            <div class="absolute right-0 mt-2 w-48 bg-white rounded-nordic shadow-nordic-lg opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200">
              <div class="px-4 py-3 border-b border-neutral-100">
                <p class="text-sm font-medium text-neutral-900">{{ authStore.user?.username }}</p>
                <p class="text-xs text-neutral-500">{{ authStore.user?.email }}</p>
              </div>
              
              <router-link to="/profile" class="block px-4 py-2 hover:bg-neutral-50 transition-colors">
                個人資料
              </router-link>
              <router-link to="/orders" class="block px-4 py-2 hover:bg-neutral-50 transition-colors">
                我的訂單
              </router-link>
              
              <div v-if="authStore.isMerchant" class="border-t border-neutral-100">
                <router-link to="/merchant/dashboard" class="block px-4 py-2 hover:bg-neutral-50 transition-colors text-blue-600 font-medium">
                  商家後台
                </router-link>
              </div>
              
              <div v-if="authStore.isAnyAdmin" class="border-t border-neutral-100">
                <router-link to="/admin/dashboard" class="block px-4 py-2 hover:bg-neutral-50 transition-colors text-purple-600 font-medium">
                  {{ authStore.isSuperAdmin ? '超級管理員後台' : '管理員後台' }}
                </router-link>
              </div>
              
              <div class="border-t border-neutral-100">
                <button 
                  @click="handleLogout"
                  class="w-full text-left px-4 py-2 hover:bg-neutral-50 text-red-600 transition-colors"
                >
                  登出
                </button>
              </div>
            </div>
          </div>

          <!-- Login/Register -->
          <div v-else class="flex items-center space-x-2">
            <router-link to="/login" class="btn-outline text-sm py-2">
              登入
            </router-link>
            <router-link to="/register" class="btn-primary text-sm py-2">
              註冊
            </router-link>
          </div>

          <!-- Mobile Menu Button -->
          <button 
            @click="mobileMenuOpen = !mobileMenuOpen"
            class="md:hidden p-2 text-neutral-700 hover:text-primary-600"
          >
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path v-if="!mobileMenuOpen" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
              <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
      </div>

      <!-- Mobile Menu -->
      <div 
        v-if="mobileMenuOpen"
        class="md:hidden py-4 border-t border-neutral-200 animate-fade-in"
      >
        <!-- Mobile Search -->
        <form @submit.prevent="handleSearch" class="mb-4">
          <div class="flex items-center">
            <input
              v-model="searchQuery"
              type="text"
              placeholder="搜尋商家或商品..."
              class="flex-1 px-4 py-2 border border-neutral-300 rounded-l-nordic focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
            <button
              type="submit"
              class="px-4 py-2 bg-primary-600 text-white rounded-r-nordic hover:bg-primary-700 transition-colors"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
            </button>
          </div>
        </form>
        
        <router-link to="/" class="block py-2 text-neutral-700 hover:text-primary-600">
          首頁
        </router-link>
        <router-link to="/merchants" class="block py-2 text-neutral-700 hover:text-primary-600">
          探索商家
        </router-link>
        <div class="border-t border-neutral-100 mt-2 pt-2">
          <p class="text-sm font-medium text-neutral-500 mb-2">分類</p>
          <router-link to="/merchants?category=food" class="block py-2 pl-4 text-neutral-700 hover:text-primary-600">
            🍜 食
          </router-link>
          <router-link to="/merchants?category=fashion" class="block py-2 pl-4 text-neutral-700 hover:text-primary-600">
            👔 衣
          </router-link>
          <router-link to="/merchants?category=accommodation" class="block py-2 pl-4 text-neutral-700 hover:text-primary-600">
            🏠 住
          </router-link>
          <router-link to="/merchants?category=transportation" class="block py-2 pl-4 text-neutral-700 hover:text-primary-600">
            🚗 行
          </router-link>
        </div>
      </div>
    </nav>
  </header>
</template>
