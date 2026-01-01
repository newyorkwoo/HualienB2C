import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { merchantService } from '@/services/merchant.service'

export const useMerchantStore = defineStore('merchant', () => {
  // State
  const merchants = ref([])
  const currentMerchant = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // Getters
  const activeMerchants = computed(() => 
    merchants.value.filter(m => m.status === 'active')
  )

  const nearbyMerchants = computed(() => 
    merchants.value.slice(0, 10) // 實際應用時根據距離排序
  )

  // Actions
  async function fetchMerchants(params = {}) {
    loading.value = true
    error.value = null

    try {
      const response = await merchantService.getMerchants(params)
      merchants.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取商家列表失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchMerchant(merchantId) {
    loading.value = true
    error.value = null

    try {
      const response = await merchantService.getMerchant(merchantId)
      currentMerchant.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取商家詳情失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchNearbyMerchants(lat, lng, radius = 5000) {
    loading.value = true
    error.value = null

    try {
      const response = await merchantService.getNearbyMerchants(lat, lng, radius)
      merchants.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取附近商家失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchMerchantReviews(merchantId, params = {}) {
    loading.value = true
    error.value = null

    try {
      const response = await merchantService.getMerchantReviews(merchantId, params)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取商家評價失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  function clearError() {
    error.value = null
  }

  function setCurrentMerchant(merchant) {
    currentMerchant.value = merchant
  }

  return {
    // State
    merchants,
    currentMerchant,
    loading,
    error,
    
    // Getters
    activeMerchants,
    nearbyMerchants,
    
    // Actions
    fetchMerchants,
    fetchMerchant,
    fetchNearbyMerchants,
    fetchMerchantReviews,
    clearError,
    setCurrentMerchant
  }
})
