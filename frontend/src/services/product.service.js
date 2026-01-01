import api from './api'

export default {
  // 獲取商品列表
  getProducts(params = {}) {
    return api.get('/products', { params })
  },

  // 獲取單一商品
  getProduct(productId) {
    return api.get(`/products/${productId}`)
  },

  // 創建商品
  createProduct(productData) {
    return api.post('/products', productData)
  },

  // 更新商品
  updateProduct(productId, productData) {
    return api.put(`/products/${productId}`, productData)
  },

  // 刪除商品
  deleteProduct(productId) {
    return api.delete(`/products/${productId}`)
  },

  // 切換商品上下架狀態
  toggleProductStatus(productId) {
    return api.post(`/products/${productId}/toggle-status`)
  },

  // 獲取商品統計
  getProductStats(productId) {
    return api.get(`/products/${productId}/stats`)
  },

  // 獲取訂單列表
  getOrders(params = {}) {
    return api.get('/orders', { params })
  },

  // 更新訂單狀態
  updateOrderStatus(orderNumber, data) {
    return api.patch(`/orders/${orderNumber}`, data)
  },

  // 獲取商家統計數據
  getStats(merchantId) {
    return api.get(`/merchants/${merchantId}/stats`)
  },

  // 上傳商品圖片（待實現）
  uploadProductImage(file) {
    const formData = new FormData()
    formData.append('file', file)
    return api.post('/upload/product', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  }
}
