import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

// 簡單的內存緩存
const apiCache = new Map()
const CACHE_TTL = 5 * 60 * 1000 // 5 分鐘

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json',
  }
})

// 生成緩存鍵
const getCacheKey = (config) => {
  return `${config.method}:${config.url}:${JSON.stringify(config.params || {})}`
}

// 請求攔截器：添加 Token 和緩存檢查
api.interceptors.request.use(
  (config) => {
    const authStore = useAuthStore()
    if (authStore.token) {
      config.headers.Authorization = `Bearer ${authStore.token}`
    }

    // 只對 GET 請求使用緩存
    if (config.method === 'get' && !config.skipCache) {
      const cacheKey = getCacheKey(config)
      const cached = apiCache.get(cacheKey)
      
      if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
        // 返回緩存的響應
        config.adapter = () => Promise.resolve({
          data: cached.data,
          status: 200,
          statusText: 'OK (cached)',
          headers: {},
          config
        })
      }
    }

    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 響應攔截器：處理響應和錯誤，並緩存 GET 請求結果
api.interceptors.response.use(
  (response) => {
    // 緩存 GET 請求的響應
    if (response.config.method === 'get' && !response.config.skipCache) {
      const cacheKey = getCacheKey(response.config)
      apiCache.set(cacheKey, {
        data: response.data,
        timestamp: Date.now()
      })
    }

    // 直接返回響應數據
    // 後端統一格式：{ success: true, data: {...}, message: "..." }
    return response.data
  },
  async (error) => {
    const authStore = useAuthStore()

    if (error.response) {
      const { status, data } = error.response

      // 處理 401 未授權
      if (status === 401) {
        // 嘗試刷新 Token
        if (authStore.refreshToken) {
          try {
            const response = await axios.post(
              `${import.meta.env.VITE_API_BASE_URL}/auth/refresh`,
              { refresh_token: authStore.refreshToken }
            )

            if (response.data.success) {
              // 更新 Token
              authStore.token = response.data.data.token
              localStorage.setItem('token', response.data.data.token)

              // 重試原請求
              error.config.headers.Authorization = `Bearer ${response.data.data.token}`
              return axios.request(error.config)
            }
          } catch (refreshError) {
            // 刷新失敗，登出
            authStore.logout()
            window.location.href = '/login'
          }
        } else {
          // 沒有 refresh token，直接登出
          authStore.logout()
          window.location.href = '/login'
        }
      }

      // 處理 403 無權限
      if (status === 403) {
        console.error('無權限訪問:', data.detail || '權限不足')
      }

      // 處理 404 未找到
      if (status === 404) {
        console.error('資源未找到:', data.detail || '請求的資源不存在')
      }

      // 處理 422 驗證錯誤
      if (status === 422) {
        console.error('資料驗證失敗:', data.detail || '請檢查輸入資料')
      }

      // 返回錯誤訊息
      return Promise.reject({
        status,
        message: data.detail || data.message || '請求失敗',
        data
      })
    }

    // 網路錯誤或其他錯誤
    return Promise.reject({
      status: 0,
      message: error.message || '網路錯誤，請檢查網路連接',
      data: null
    })
  }
)

// 導出清除緩存的方法
export const clearApiCache = (pattern) => {
  if (pattern) {
    // 清除符合模式的緩存
    for (const key of apiCache.keys()) {
      if (key.includes(pattern)) {
        apiCache.delete(key)
      }
    }
  } else {
    // 清除所有緩存
    apiCache.clear()
  }
}

export default api
