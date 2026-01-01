import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authService } from '@/services/auth.service'

export const useAuthStore = defineStore('auth', () => {
  // State
  const user = ref(null)
  const token = ref(localStorage.getItem('token') || null)
  const refreshToken = ref(localStorage.getItem('refreshToken') || null)

  // Getters
  const isAuthenticated = computed(() => !!token.value)
  const userRole = computed(() => user.value?.role || null)
  const isMerchant = computed(() => userRole.value === 'merchant')
  const isAdmin = computed(() => userRole.value === 'admin')
  const isSuperAdmin = computed(() => userRole.value === 'super_admin')
  const isCustomer = computed(() => userRole.value === 'customer' || userRole.value === 'user')
  
  // 檢查是否有指定權限（支持多角色）
  const hasRole = (roles) => {
    if (!userRole.value) return false
    if (Array.isArray(roles)) {
      return roles.includes(userRole.value)
    }
    return userRole.value === roles
  }
  
  // 檢查是否為管理員（包含超級管理員）
  const isAnyAdmin = computed(() => isAdmin.value || isSuperAdmin.value)

  // Actions
  async function login(credentials) {
    try {
      const response = await authService.login(credentials)
      
      if (response.success) {
        token.value = response.data.token
        refreshToken.value = response.data.refresh_token
        user.value = response.data.user

        // 儲存到 localStorage
        localStorage.setItem('token', token.value)
        localStorage.setItem('refreshToken', refreshToken.value)
        localStorage.setItem('user', JSON.stringify(user.value))

        return { success: true }
      }
    } catch (error) {
      console.error('登入失敗:', error)
      return { success: false, error: error.message || '登入失敗' }
    }
  }

  async function register(data) {
    try {
      const response = await authService.register(data)
      
      if (response.success) {
        // 註冊成功後自動登入
        if (response.data.token) {
          token.value = response.data.token
          user.value = response.data.user
          localStorage.setItem('token', token.value)
          localStorage.setItem('user', JSON.stringify(user.value))
        }
        return { success: true }
      }
    } catch (error) {
      console.error('註冊失敗:', error)
      return { success: false, error: error.message || '註冊失敗' }
    }
  }

  async function logout() {
    try {
      await authService.logout()
    } catch (error) {
      console.error('登出 API 呼叫失敗:', error)
    } finally {
      // 清除本地資料
      user.value = null
      token.value = null
      refreshToken.value = null
      localStorage.removeItem('token')
      localStorage.removeItem('refreshToken')
      localStorage.removeItem('user')
    }
  }

  async function fetchCurrentUser() {
    try {
      const response = await authService.getCurrentUser()
      if (response.success) {
        user.value = response.data
        localStorage.setItem('user', JSON.stringify(user.value))
      }
    } catch (error) {
      console.error('獲取用戶資訊失敗:', error)
      // 如果獲取失敗，清除登入狀態
      logout()
    }
  }

  // 初始化：從 localStorage 恢復用戶資訊
  function initialize() {
    const storedUser = localStorage.getItem('user')
    if (storedUser && token.value) {
      try {
        user.value = JSON.parse(storedUser)
      } catch (error) {
        console.error('解析用戶資訊失敗:', error)
        logout()
      }
    }
  }

  // 執行初始化
  initialize()

  return {
    // State
    user,
    token,
    refreshToken,
    // Getters
    isAuthenticated,
    userRole,
    isMerchant,
    isAdmin,
    isSuperAdmin,
    isCustomer,
    isAnyAdmin,
    hasRole,
    // Actions
    login,
    register,
    logout,
    fetchCurrentUser,
    initialize
  }
})
