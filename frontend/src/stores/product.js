import { defineStore } from 'pinia'
import productService from '@/services/product.service'

export const useProductStore = defineStore('product', {
  state: () => ({
    products: [],
    currentProduct: null,
    loading: false,
    error: null
  }),

  getters: {
    activeProducts: (state) => state.products.filter(p => p.status === '上架中'),
    inactiveProducts: (state) => state.products.filter(p => p.status === '已下架'),
    lowStockProducts: (state) => state.products.filter(p => p.stock < 10)
  },

  actions: {
    async fetchProducts() {
      this.loading = true
      try {
        const response = await productService.getProducts()
        this.products = response.data
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to fetch products:', error)
      } finally {
        this.loading = false
      }
    },

    async createProduct(productData) {
      this.loading = true
      try {
        const response = await productService.createProduct(productData)
        this.products.push(response.data)
        this.error = null
        return response.data
      } catch (error) {
        this.error = error.message
        console.error('Failed to create product:', error)
        throw error
      } finally {
        this.loading = false
      }
    },

    async updateProduct(productId, productData) {
      this.loading = true
      try {
        const response = await productService.updateProduct(productId, productData)
        const index = this.products.findIndex(p => p.id === productId)
        if (index !== -1) {
          this.products[index] = response.data
        }
        this.error = null
        return response.data
      } catch (error) {
        this.error = error.message
        console.error('Failed to update product:', error)
        throw error
      } finally {
        this.loading = false
      }
    },

    async deleteProduct(productId) {
      this.loading = true
      try {
        await productService.deleteProduct(productId)
        const index = this.products.findIndex(p => p.id === productId)
        if (index !== -1) {
          this.products.splice(index, 1)
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to delete product:', error)
        throw error
      } finally {
        this.loading = false
      }
    },

    async toggleProductStatus(productId, status) {
      try {
        const response = await productService.toggleProductStatus(productId, status)
        const index = this.products.findIndex(p => p.id === productId)
        if (index !== -1) {
          this.products[index].status = status
        }
        return response.data
      } catch (error) {
        console.error('Failed to toggle product status:', error)
        throw error
      }
    }
  }
})
