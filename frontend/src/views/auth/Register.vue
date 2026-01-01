<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = ref({
  email: '',
  password: '',
  username: '',
  phone: '',
  role: 'customer'
})

const loading = ref(false)
const error = ref('')

const handleRegister = async () => {
  error.value = ''
  loading.value = true
  
  try {
    const result = await authStore.register(form.value)
    
    if (result.success) {
      router.push('/')
    } else {
      error.value = result.error || '註冊失敗'
    }
  } catch (err) {
    error.value = '註冊失敗，請稍後再試'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-background-warm py-12 px-4">
    <div class="max-w-md w-full">
      <div class="text-center mb-8">
        <h2 class="text-3xl font-bold text-neutral-900">註冊帳號</h2>
        <p class="mt-2 text-neutral-600">開始探索花蓮在地商家</p>
      </div>

      <div class="card-nordic">
        <form @submit.prevent="handleRegister" class="space-y-4">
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

          <!-- Username -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-1">姓名</label>
            <input 
              v-model="form.username" 
              type="text"
              class="input-nordic"
              placeholder="您的姓名"
            />
          </div>

          <!-- Phone -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-1">電話</label>
            <input 
              v-model="form.phone" 
              type="tel"
              class="input-nordic"
              placeholder="0912345678"
            />
          </div>

          <!-- Password -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-1">密碼</label>
            <input 
              v-model="form.password" 
              type="password" 
              required
              minlength="6"
              class="input-nordic"
              placeholder="至少 6 個字元"
            />
          </div>

          <!-- Role -->
          <div>
            <label class="block text-sm font-medium text-neutral-700 mb-1">帳號類型</label>
            <select v-model="form.role" class="input-nordic">
              <option value="customer">一般用戶</option>
              <option value="merchant">商家</option>
            </select>
          </div>

          <!-- Submit Button -->
          <button 
            type="submit" 
            :disabled="loading"
            class="w-full btn-primary"
          >
            {{ loading ? '註冊中...' : '註冊' }}
          </button>
        </form>

        <div class="mt-6 text-center text-sm text-neutral-600">
          已有帳號？
          <router-link to="/login" class="text-primary-600 hover:text-primary-700 font-medium">
            立即登入
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>
