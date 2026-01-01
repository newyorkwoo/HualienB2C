<script setup>
import { RouterView } from 'vue-router'
import AppHeader from '@/components/layout/AppHeader.vue'
import AppFooter from '@/components/layout/AppFooter.vue'
</script>

<template>
  <div class="min-h-screen flex flex-col bg-background-light">
    <AppHeader />
    
    <main class="flex-grow">
      <RouterView />
    </main>
    
    <AppFooter />
  </div>
</template>

<style scoped>
/* 北歐風格全局樣式 */
</style>
