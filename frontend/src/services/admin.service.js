import api from './api'

export default {
  // ========== 商家管理 ==========

  // 獲取所有商家
  async getAllMerchants(params = {}) {
    return api.get('/merchants', { params })
  },

  // 核准商家
  async approveMerchant(merchantId) {
    return api.post(`/merchants/${merchantId}/approve`)
  },

  // 拒絕商家
  async rejectMerchant(merchantId) {
    return api.post(`/merchants/${merchantId}/reject`)
  },

  // 停權商家
  async suspendMerchant(merchantId) {
    return api.post(`/merchants/${merchantId}/suspend`)
  },

  // ========== 用戶管理 ==========

  // 獲取所有用戶
  async getAllUsers(params = {}) {
    return api.get('/users', { params })
  },

  // 獲取用戶詳情
  async getUser(userId) {
    return api.get(`/users/${userId}`)
  },

  // 更新用戶角色
  async updateUserRole(userId, role) {
    return api.patch(`/users/${userId}/role`, { role })
  },

  // 停用用戶
  async suspendUser(userId) {
    return api.post(`/users/${userId}/suspend`)
  },

  // 啟用用戶
  async activateUser(userId) {
    return api.post(`/users/${userId}/activate`)
  },

  // ========== 平台統計 ==========

  // 獲取用戶統計
  async getUserStats() {
    return api.get('/users/stats/summary')
  },

  // 獲取平台整體統計（需要後端實現）
  async getPlatformStats() {
    // 組合多個統計數據
    const [userStats] = await Promise.all([
      this.getUserStats()
    ])

    return {
      success: true,
      data: {
        users: userStats.data,
        // 可以添加更多統計數據
      }
    }
  }
}
