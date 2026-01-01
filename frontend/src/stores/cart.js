import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCartStore = defineStore('cart', () => {
  // State
  const items = ref([])

  // Getters
  const itemCount = computed(() => {
    return items.value.reduce((total, item) => total + item.quantity, 0)
  })

  const totalAmount = computed(() => {
    return items.value.reduce((total, item) => {
      return total + (item.price * item.quantity)
    }, 0)
  })

  const isEmpty = computed(() => items.value.length === 0)

  // Actions
  function addItem(product, quantity = 1, specifications = null) {
    const existingItem = items.value.find(item => 
      item.productId === product.id && 
      JSON.stringify(item.specifications) === JSON.stringify(specifications)
    )

    if (existingItem) {
      existingItem.quantity += quantity
    } else {
      items.value.push({
        productId: product.id,
        merchantId: product.merchant_id,
        name: product.name,
        price: product.price,
        image: product.images?.[0] || null,
        quantity,
        specifications,
        maxStock: product.stock_quantity
      })
    }

    saveToLocalStorage()
  }

  function removeItem(productId, specifications = null) {
    const index = items.value.findIndex(item => 
      item.productId === productId && 
      JSON.stringify(item.specifications) === JSON.stringify(specifications)
    )

    if (index !== -1) {
      items.value.splice(index, 1)
      saveToLocalStorage()
    }
  }

  function updateQuantity(productId, quantity, specifications = null) {
    const item = items.value.find(item => 
      item.productId === productId && 
      JSON.stringify(item.specifications) === JSON.stringify(specifications)
    )

    if (item) {
      if (quantity <= 0) {
        removeItem(productId, specifications)
      } else {
        item.quantity = Math.min(quantity, item.maxStock)
        saveToLocalStorage()
      }
    }
  }

  function clearCart() {
    items.value = []
    saveToLocalStorage()
  }

  function clearMerchantCart(merchantId) {
    items.value = items.value.filter(item => item.merchantId !== merchantId)
    saveToLocalStorage()
  }

  function saveToLocalStorage() {
    localStorage.setItem('cart', JSON.stringify(items.value))
  }

  function loadFromLocalStorage() {
    const savedCart = localStorage.getItem('cart')
    if (savedCart) {
      try {
        items.value = JSON.parse(savedCart)
      } catch (error) {
        console.error('載入購物車失敗:', error)
        items.value = []
      }
    }
  }

  // 初始化時載入
  loadFromLocalStorage()

  return {
    // State
    items,
    // Getters
    itemCount,
    totalAmount,
    isEmpty,
    // Actions
    addItem,
    removeItem,
    updateQuantity,
    clearCart,
    clearMerchantCart
  }
})
