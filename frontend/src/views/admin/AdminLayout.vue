<script setup>
import { RouterView } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
</script>

<template>
  <div class="min-h-screen bg-background-light">
    <div class="flex">
      <aside class="w-64 bg-white border-r border-neutral-200 min-h-screen">
        <div class="p-6">
          <h2 class="text-xl font-bold text-neutral-900">
            {{ authStore.isSuperAdmin ? '超級管理員後台' : '管理員後台' }}
          </h2>
          <p class="text-xs text-neutral-500 mt-1">
            {{ authStore.user?.username }}
          </p>
        </div>
        <nav class="px-3 space-y-1">
          <router-link 
            to="/admin/dashboard" 
            class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700 transition-colors"
            active-class="bg-primary-50 text-primary-700 font-medium"
          >
            📊 儀表板
          </router-link>
          <router-link 
            to="/admin/merchants" 
            class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700 transition-colors"
            active-class="bg-primary-50 text-primary-700 font-medium"
          >
            🏪 商家管理
          </router-link>
          <router-link 
            to="/admin/users" 
            class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700 transition-colors"
            active-class="bg-primary-50 text-primary-700 font-medium"
          >
            👥 用戶管理
          </router-link>
          
          <!-- 超級管理員專屬 -->
          <template v-if="authStore.isSuperAdmin">
            <div class="my-2 border-t border-neutral-200"></div>
            <div class="px-3 py-2 text-xs font-semibold text-neutral-500 uppercase">
              超級管理員專屬
            </div>
            <router-link 
              to="/admin/admins" 
              class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700 transition-colors"
              active-class="bg-purple-50 text-purple-700 font-medium"
            >
              👨‍💼 管理員管理
            </router-link>
            <router-link 
              to="/admin/settings" 
              class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700 transition-colors"
              active-class="bg-purple-50 text-purple-700 font-medium"
            >
              ⚙️ 系統設定
            </router-link>
          </template>
          
          <div class="my-2 border-t border-neutral-200"></div>
          <router-link 
            to="/" 
            class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700 transition-colors"
          >
            🏠 返回首頁
          </router-link>
        </nav>
      </aside>
      <main class="flex-1 p-8">
        <RouterView />
      </main>
    </div>
  </div>
</template>
