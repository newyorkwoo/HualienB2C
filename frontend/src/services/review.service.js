import api from './api'

export const reviewService = {
  // 創建評價
  async createReview(reviewData) {
    return api.post('/reviews', reviewData)
  },

  // 獲取評價列表
  async getReviews(params = {}) {
    return api.get('/reviews', { params })
  },

  // 更新評價
  async updateReview(reviewId, reviewData) {
    return api.put(`/reviews/${reviewId}`, reviewData)
  },

  // 刪除評價
  async deleteReview(reviewId) {
    return api.delete(`/reviews/${reviewId}`)
  },

  // 商家回覆評價
  async replyReview(reviewId, reply) {
    return api.post(`/reviews/${reviewId}/reply`, { reply })
  },

  // 獲取評價統計
  async getReviewStats(params = {}) {
    return api.get('/reviews/stats/summary', { params })
  },

  // 標記評價有幫助（待實現）
  async markHelpful(reviewId) {
    return api.post(`/reviews/${reviewId}/helpful`)
  }
}
