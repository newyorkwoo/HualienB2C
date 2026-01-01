<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import Button from '@/components/common/Button.vue'
import Input from '@/components/common/Input.vue'

const authStore = useAuthStore()
const loading = ref(false)
const showPasswordSection = ref(false)

// 个人资料表单
const profileForm = ref({
  name: '',
  email: '',
  phone: '',
  avatar: ''
})

// 密码修改表单
const passwordForm = ref({
  currentPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const passwordError = ref('')
const successMessage = ref('')

// 获取当前用户信息
onMounted(() => {
  // 从 authStore 获取用户信息
  profileForm.value = {
    name: authStore.user?.username || authStore.user?.name || '',
    email: authStore.user?.email || '',
    phone: authStore.user?.phone || '',
    avatar: authStore.user?.avatar_url || ''
  }
})

// 角色显示
const roleText = computed(() => {
  const roles = {
    'customer': '一般用戶',
    'user': '一般用戶',
    'merchant': '商家',
    'admin': '管理員',
    'super_admin': '超級管理員'
  }
  return roles[authStore.userRole] || authStore.userRole
})

// 更新个人资料
const updateProfile = async () => {
  try {
    loading.value = true
    // TODO: 调用后端 API 更新个人资料
    // await userService.updateProfile(profileForm.value)
    
    successMessage.value = '個人資料已更新'
    setTimeout(() => {
      successMessage.value = ''
    }, 3000)
  } catch (error) {
    console.error('更新個人資料失敗:', error)
    alert('更新失敗，請稍後再試')
  } finally {
    loading.value = false
  }
}

// 修改密码
const changePassword = async () => {
  passwordError.value = ''
  
  // 验证
  if (!passwordForm.value.currentPassword) {
    passwordError.value = '請輸入當前密碼'
    return
  }
  
  if (!passwordForm.value.newPassword) {
    passwordError.value = '請輸入新密碼'
    return
  }
  
  if (passwordForm.value.newPassword.length < 6) {
    passwordError.value = '新密碼至少需要 6 個字符'
    return
  }
  
  if (passwordForm.value.newPassword !== passwordForm.value.confirmPassword) {
    passwordError.value = '兩次輸入的新密碼不一致'
    return
  }
  
  try {
    loading.value = true
    // TODO: 调用后端 API 修改密码
    // await userService.changePassword({
    //   current_password: passwordForm.value.currentPassword,
    //   new_password: passwordForm.value.newPassword
    // })
    
    // 重置表单
    passwordForm.value = {
      currentPassword: '',
      newPassword: '',
      confirmPassword: ''
    }
    
    successMessage.value = '密碼已成功修改'
    showPasswordSection.value = false
    
    setTimeout(() => {
      successMessage.value = ''
    }, 3000)
  } catch (error) {
    console.error('修改密碼失敗:', error)
    passwordError.value = error.response?.data?.message || '修改密碼失敗，請檢查當前密碼是否正確'
  } finally {
    loading.value = false
  }
}

// 取消修改密码
const cancelChangePassword = () => {
  showPasswordSection.value = false
  passwordForm.value = {
    currentPassword: '',
    newPassword: '',
    confirmPassword: ''
  }
  passwordError.value = ''
}
</script>

<template>
  <div class="max-w-4xl mx-auto space-y-6">
    <!-- 标题 -->
    <div>
      <h1 class="text-3xl font-bold text-neutral-900">個人資料</h1>
      <p class="mt-2 text-neutral-600">管理您的帳號資訊與安全設定</p>
    </div>

    <!-- 成功消息 -->
    <div v-if="successMessage" class="card-nordic bg-green-50 border-2 border-green-200">
      <div class="flex items-center">
        <svg class="w-6 h-6 text-green-600 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
        </svg>
        <p class="text-green-800 font-medium">{{ successMessage }}</p>
      </div>
    </div>

    <!-- 基本资料 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-6">基本資料</h2>
      
      <div class="space-y-4">
        <!-- 角色 -->
        <div>
          <label class="block text-sm font-medium text-neutral-700 mb-2">角色</label>
          <div class="px-4 py-3 bg-neutral-50 rounded-nordic border-2 border-neutral-200">
            <span class="text-neutral-900 font-medium">{{ roleText }}</span>
          </div>
        </div>

        <!-- 姓名 -->
        <div>
          <label for="name" class="block text-sm font-medium text-neutral-700 mb-2">姓名</label>
          <Input
            id="name"
            v-model="profileForm.name"
            placeholder="請輸入姓名"
          />
        </div>

        <!-- Email -->
        <div>
          <label for="email" class="block text-sm font-medium text-neutral-700 mb-2">Email</label>
          <Input
            id="email"
            v-model="profileForm.email"
            type="email"
            placeholder="請輸入 Email"
            disabled
          />
          <p class="mt-1 text-sm text-neutral-500">Email 無法修改</p>
        </div>

        <!-- 电话 -->
        <div>
          <label for="phone" class="block text-sm font-medium text-neutral-700 mb-2">聯絡電話</label>
          <Input
            id="phone"
            v-model="profileForm.phone"
            placeholder="請輸入聯絡電話"
          />
        </div>

        <!-- 保存按钮 -->
        <div class="flex justify-end pt-4">
          <Button
            @click="updateProfile"
            :loading="loading"
          >
            儲存變更
          </Button>
        </div>
      </div>
    </div>

    <!-- 安全设置 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-6">安全設定</h2>
      
      <div v-if="!showPasswordSection">
        <div class="flex items-center justify-between p-4 bg-neutral-50 rounded-nordic">
          <div>
            <p class="font-medium text-neutral-900">密碼</p>
            <p class="text-sm text-neutral-600 mt-1">••••••••</p>
          </div>
          <Button
            variant="outline"
            @click="showPasswordSection = true"
          >
            修改密碼
          </Button>
        </div>
      </div>

      <div v-else class="space-y-4">
        <!-- 错误消息 -->
        <div v-if="passwordError" class="p-4 bg-red-50 border-2 border-red-200 rounded-nordic">
          <p class="text-red-800 text-sm">{{ passwordError }}</p>
        </div>

        <!-- 当前密码 -->
        <div>
          <label for="currentPassword" class="block text-sm font-medium text-neutral-700 mb-2">
            當前密碼 <span class="text-red-500">*</span>
          </label>
          <Input
            id="currentPassword"
            v-model="passwordForm.currentPassword"
            type="password"
            placeholder="請輸入當前密碼"
          />
        </div>

        <!-- 新密码 -->
        <div>
          <label for="newPassword" class="block text-sm font-medium text-neutral-700 mb-2">
            新密碼 <span class="text-red-500">*</span>
          </label>
          <Input
            id="newPassword"
            v-model="passwordForm.newPassword"
            type="password"
            placeholder="請輸入新密碼（至少 6 個字符）"
          />
        </div>

        <!-- 确认新密码 -->
        <div>
          <label for="confirmPassword" class="block text-sm font-medium text-neutral-700 mb-2">
            確認新密碼 <span class="text-red-500">*</span>
          </label>
          <Input
            id="confirmPassword"
            v-model="passwordForm.confirmPassword"
            type="password"
            placeholder="請再次輸入新密碼"
          />
        </div>

        <!-- 提示 -->
        <div class="card-nordic bg-blue-50">
          <p class="text-sm text-blue-800">
            <strong>密碼要求：</strong>
            <br />• 至少 6 個字符
            <br />• 建議包含大小寫字母、數字和特殊字符
          </p>
        </div>

        <!-- 按钮 -->
        <div class="flex justify-end space-x-3 pt-4">
          <Button
            variant="outline"
            @click="cancelChangePassword"
            :disabled="loading"
          >
            取消
          </Button>
          <Button
            @click="changePassword"
            :loading="loading"
          >
            確認修改
          </Button>
        </div>
      </div>
    </div>

    <!-- 账号信息 -->
    <div class="card-nordic">
      <h2 class="text-xl font-semibold text-neutral-900 mb-6">帳號資訊</h2>
      
      <div class="space-y-3 text-sm">
        <div class="flex justify-between py-2 border-b border-neutral-200">
          <span class="text-neutral-600">帳號 ID</span>
          <span class="text-neutral-900 font-medium">{{ authStore.user?.id || '-' }}</span>
        </div>
        <div class="flex justify-between py-2 border-b border-neutral-200">
          <span class="text-neutral-600">註冊時間</span>
          <span class="text-neutral-900 font-medium">
            {{ authStore.user?.created_at ? new Date(authStore.user.created_at).toLocaleDateString('zh-TW') : '-' }}
          </span>
        </div>
        <div class="flex justify-between py-2">
          <span class="text-neutral-600">最後登入</span>
          <span class="text-neutral-900 font-medium">
            {{ authStore.user?.last_login_at ? new Date(authStore.user.last_login_at).toLocaleString('zh-TW') : '-' }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>
