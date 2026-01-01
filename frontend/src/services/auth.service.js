import api from './api'

export const authService = {
  // 註冊
  async register(data) {
    return api.post('/auth/register', data)
  },

  // 登入（使用 form-data 格式）
  async login(credentials) {
    const formData = new URLSearchParams()
    formData.append('username', credentials.email || credentials.username)
    formData.append('password', credentials.password)

    return api.post('/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    })
  },

  // 登出
  async logout() {
    return api.post('/auth/logout')
  },

  // 刷新 Token
  async refreshToken(refreshToken) {
    return api.post('/auth/refresh', { refresh_token: refreshToken })
  },

  // 獲取當前用戶資訊
  async getCurrentUser() {
    return api.get('/users/me')
  }
}
