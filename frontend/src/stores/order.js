import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { orderService } from '@/services/order.service'

export const useOrderStore = defineStore('order', () => {
  // State
  const orders = ref([])
  const currentOrder = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // Getters
  const pendingOrders = computed(() => 
    orders.value.filter(order => order.status === 'pending')
  )

  const processingOrders = computed(() => 
    orders.value.filter(order => order.status === 'processing')
  )

  const shippingOrders = computed(() => 
    orders.value.filter(order => order.status === 'shipping')
  )

  const completedOrders = computed(() => 
    orders.value.filter(order => order.status === 'completed')
  )

  const cancelledOrders = computed(() => 
    orders.value.filter(order => order.status === 'cancelled')
  )

  // Actions
  async function createOrder(orderData) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.createOrder(orderData)
      currentOrder.value = response.data
      
      // 添加到訂單列表
      orders.value.unshift(response.data)
      
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '創建訂單失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchOrders(params = {}) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.getOrders(params)
      orders.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取訂單列表失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function fetchOrder(orderId) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.getOrder(orderId)
      currentOrder.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '獲取訂單詳情失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function cancelOrder(orderId) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.cancelOrder(orderId)
      
      // 更新訂單狀態
      const order = orders.value.find(o => o.id === orderId)
      if (order) {
        order.status = 'cancelled'
      }
      
      if (currentOrder.value?.id === orderId) {
        currentOrder.value.status = 'cancelled'
      }
      
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '取消訂單失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function confirmReceipt(orderId) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.confirmReceipt(orderId)
      
      // 更新訂單狀態
      const order = orders.value.find(o => o.id === orderId)
      if (order) {
        order.status = 'completed'
      }
      
      if (currentOrder.value?.id === orderId) {
        currentOrder.value.status = 'completed'
      }
      
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '確認收貨失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function requestRefund(orderId, reason) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.requestRefund(orderId, reason)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '申請退款失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  async function trackShipping(orderId) {
    loading.value = true
    error.value = null

    try {
      const response = await orderService.trackShipping(orderId)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || '追蹤物流失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  function clearError() {
    error.value = null
  }

  function setCurrentOrder(order) {
    currentOrder.value = order
  }

  return {
    // State
    orders,
    currentOrder,
    loading,
    error,
    
    // Getters
    pendingOrders,
    processingOrders,
    shippingOrders,
    completedOrders,
    cancelledOrders,
    
    // Actions
    createOrder,
    fetchOrders,
    fetchOrder,
    cancelOrder,
    confirmReceipt,
    requestRefund,
    trackShipping,
    clearError,
    setCurrentOrder
  }
})
