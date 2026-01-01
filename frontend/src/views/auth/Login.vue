<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const form = ref({
  email: '',
  password: ''
})

const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  error.value = ''
  loading.value = true
  
  try {
    const result = await authStore.login(form.value)
    
    if (result.success) {
      const redirect = route.query.redirect || '/'
      router.push(redirect)
    } else {
      error.value = result.error || '登入失敗'
    }
  } catch (err) {
    error.value = '登入失敗，請檢查帳號密碼'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-background-warm py-12 px-4">
    <div class="max-w-md w-full">
      <div class="text-center mb-8">
        <h2 class="text-3xl font-bold text-neutral-900">登入</h2>
        <p class="mt-2 text-neutral-600">歡迎回到花蓮商家網</p>
      </div>

      <div class="card-nordic">
        <form @submit.prevent="handleLogin" class="space-y-4">
          <!-- Error Message -->
          <div v-if="error" class="bg-red-50 text-red-600 p-3 rounded-nordic text-sm">
            {{ error }}
          </div>

          <!-- Email -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-1">Email</label>
            <input 
              v-model="form.email" 
              type="email" 
              required
              class="input-nordic"
              placeholder="your@email.com"
            />
          </div>

          <!-- Password -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-1">密碼</label>
            <input 
              v-model="form.password" 
              type="password" 
              required
              class="input-nordic"
              placeholder="請輸入密碼"
            />
          </div>

          <!-- Remember & Forgot -->
          <div class="flex items-center justify-between text-sm">
            <label class="flex items-center">
              <input type="checkbox" class="rounded border-neutral-300 text-primary-600 focus:ring-primary-500" />
              <span class="ml-2 text-neutral-600">記住我</span>
            </label>
            <a href="#" class="text-primary-600 hover:text-primary-700">忘記密碼？</a>
          </div>

          <!-- Submit Button -->
          <button 
            type="submit" 
            :disabled="loading"
            class="w-full btn-primary"
          >
            {{ loading ? '登入中...' : '登入' }}
          </button>
        </form>

        <div class="mt-6 text-center text-sm text-neutral-600">
          還沒有帳號？
          <router-link to="/register" class="text-primary-600 hover:text-primary-700 font-medium">
            立即註冊
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>
