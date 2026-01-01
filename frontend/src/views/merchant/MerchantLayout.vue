<script setup>
import { RouterView } from 'vue-router'
</script>

<template>
  <div class="min-h-screen bg-background-light">
    <!-- Merchant Dashboard Layout -->
    <div class="flex">
      <!-- Sidebar -->
      <aside class="w-64 bg-white border-r border-neutral-200 min-h-screen">
        <div class="p-6">
          <h2 class="text-xl font-bold text-neutral-900">商家後台</h2>
        </div>
        <nav class="px-3">
          <router-link to="/merchant/dashboard" class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700">
            📊 儀表板
          </router-link>
          <router-link to="/merchant/products" class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700">
            📦 商品管理
          </router-link>
          <router-link to="/merchant/orders" class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700">
            📋 訂單管理
          </router-link>
          <router-link to="/merchant/settings" class="block px-3 py-2 rounded-nordic hover:bg-neutral-50 text-neutral-700">
            ⚙️ 商家設定
          </router-link>
        </nav>
      </aside>

      <!-- Main Content -->
      <main class="flex-1 p-8">
        <RouterView />
      </main>
    </div>
  </div>
</template>
