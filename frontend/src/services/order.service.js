import api from './api'

export const orderService = {
  // 創建訂單
  async createOrder(orderData) {
    return api.post('/orders', orderData)
  },

  // 獲取用戶訂單列表
  async getOrders(params = {}) {
    return api.get('/orders', { params })
  },

  // 獲取單一訂單詳情（使用訂單號）
  async getOrder(orderNumber) {
    return api.get(`/orders/${orderNumber}`)
  },

  // 更新訂單狀態（商家）
  async updateOrder(orderNumber, data) {
    return api.patch(`/orders/${orderNumber}`, data)
  },

  // 取消訂單
  async cancelOrder(orderNumber, cancelReason = null) {
    const data = cancelReason ? { cancel_reason: cancelReason } : {}
    return api.post(`/orders/${orderNumber}/cancel`, data)
  },

  // 獲取訂單統計（商家）
  async getOrderStats() {
    return api.get('/orders/stats/summary')
  }
}
