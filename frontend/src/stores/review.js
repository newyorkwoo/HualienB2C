import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { reviewService } from '@/services/review.service'

export const useReviewStore = defineStore('review', () => {
  // State
  const reviews = ref([])
  const currentReview = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // Getters
  const averageRating = computed(() => {
    if (reviews.value.length === 0) return 0
    const sum = reviews.value.reduce((acc, r) => acc + r.rating, 0)
    return (sum / reviews.value.length).toFixed(1)
  })

  const ratingDistribution = computed(() => {
    const dist = { 5: 0, 4: 0, 3: 0, 2: 0, 1: 0 }
    reviews.value.forEach(r => {
      dist[r.rating] = (dist[r.rating] || 0) + 1
    })
    return dist
  })

  // Actions
  async function fetchMerchantReviews(merchantId, params = {}) {
    loading.value = true
    error.value = null

    try {
      const response = await reviewService.getMerchantReviews(merchantId, params)
      reviews.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取評價失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchProductReviews(productId, params = {}) {
    loading.value = true
    error.value = null

    try {
      const response = await reviewService.getProductReviews(productId, params)
      reviews.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取評價失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function createReview(data) {
    loading.value = true
    error.value = null

    try {
      const response = await reviewService.createReview(data)
      reviews.value.unshift(response.data)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '創建評價失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function updateReview(reviewId, data) {
    loading.value = true
    error.value = null

    try {
      const response = await reviewService.updateReview(reviewId, data)
      const index = reviews.value.findIndex(r => r.id === reviewId)
      if (index !== -1) {
        reviews.value[index] = response.data
      }
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '更新評價失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function deleteReview(reviewId) {
    loading.value = true
    error.value = null

    try {
      await reviewService.deleteReview(reviewId)
      const index = reviews.value.findIndex(r => r.id === reviewId)
      if (index !== -1) {
        reviews.value.splice(index, 1)
      }
    } catch (err) {
      error.value = err.response?.data?.message || '刪除評價失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function likeReview(reviewId) {
    try {
      const response = await reviewService.likeReview(reviewId)
      const review = reviews.value.find(r => r.id === reviewId)
      if (review) {
        review.likes = response.data.likes
      }
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '點讚失敗'
      throw err
    }
  }

  async function reportReview(reviewId, reason) {
    try {
      await reviewService.reportReview(reviewId, reason)
    } catch (err) {
      error.value = err.response?.data?.message || '舉報失敗'
      throw err
    }
  }

  function clearError() {
    error.value = null
  }

  return {
    // State
    reviews,
    currentReview,
    loading,
    error,
    
    // Getters
    averageRating,
    ratingDistribution,
    
    // Actions
    fetchMerchantReviews,
    fetchProductReviews,
    createReview,
    updateReview,
    deleteReview,
    likeReview,
    reportReview,
    clearError
  }
})
