import api from './api'

export const merchantService = {
  // 獲取商家列表
  async getMerchants(params = {}) {
    return api.get('/merchants', { params })
  },

  // 獲取單一商家
  async getMerchant(id) {
    return api.get(`/merchants/${id}`)
  },

  // 創建商家
  async createMerchant(data) {
    return api.post('/merchants', data)
  },

  // 更新商家
  async updateMerchant(id, data) {
    return api.patch(`/merchants/${id}`, data)
  },

  // 獲取商家統計
  async getMerchantStats(id) {
    return api.get(`/merchants/${id}/stats`)
  },

  // 獲取附近商家
  async getNearbyMerchants(latitude, longitude, radius = 5, category = null) {
    const params = { latitude, longitude, radius }
    if (category) {
      params.category = category
    }
    return api.get('/merchants/nearby', { params })
  },

  // 核准商家（管理員）
  async approveMerchant(id) {
    return api.post(`/merchants/${id}/approve`)
  },

  // 拒絕商家（管理員）
  async rejectMerchant(id) {
    return api.post(`/merchants/${id}/reject`)
  },

  // 停權商家（管理員）
  async suspendMerchant(id) {
    return api.post(`/merchants/${id}/suspend`)
  }
}
