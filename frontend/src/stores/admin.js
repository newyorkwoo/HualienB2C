import { defineStore } from 'pinia'
import adminService from '@/services/admin.service'

export const useAdminStore = defineStore('admin', {
  state: () => ({
    merchants: [],
    users: [],
    platformStats: null,
    loading: false,
    error: null
  }),

  getters: {
    pendingMerchants: (state) => state.merchants.filter(m => m.status === 'pending'),
    activeMerchants: (state) => state.merchants.filter(m => m.status === 'active'),
    suspendedMerchants: (state) => state.merchants.filter(m => m.status === 'suspended'),
    activeUsers: (state) => state.users.filter(u => u.status === 'active'),
    suspendedUsers: (state) => state.users.filter(u => u.status === 'suspended')
  },

  actions: {
    async fetchMerchants(params) {
      this.loading = true
      try {
        const response = await adminService.getAllMerchants(params)
        this.merchants = response.data
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to fetch merchants:', error)
      } finally {
        this.loading = false
      }
    },

    async approveMerchant(merchantId) {
      try {
        await adminService.approveMerchant(merchantId)
        const merchant = this.merchants.find(m => m.id === merchantId)
        if (merchant) {
          merchant.status = 'active'
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to approve merchant:', error)
        throw error
      }
    },

    async rejectMerchant(merchantId, reason) {
      try {
        await adminService.rejectMerchant(merchantId, reason)
        const index = this.merchants.findIndex(m => m.id === merchantId)
        if (index !== -1) {
          this.merchants[index].status = 'rejected'
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to reject merchant:', error)
        throw error
      }
    },

    async suspendMerchant(merchantId, reason) {
      try {
        await adminService.suspendMerchant(merchantId, reason)
        const merchant = this.merchants.find(m => m.id === merchantId)
        if (merchant) {
          merchant.status = 'suspended'
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to suspend merchant:', error)
        throw error
      }
    },

    async activateMerchant(merchantId) {
      try {
        await adminService.activateMerchant(merchantId)
        const merchant = this.merchants.find(m => m.id === merchantId)
        if (merchant) {
          merchant.status = 'active'
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to activate merchant:', error)
        throw error
      }
    },

    async fetchUsers(params) {
      this.loading = true
      try {
        const response = await adminService.getAllUsers(params)
        this.users = response.data
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to fetch users:', error)
      } finally {
        this.loading = false
      }
    },

    async updateUserRole(userId, role) {
      try {
        await adminService.updateUserRole(userId, role)
        const user = this.users.find(u => u.id === userId)
        if (user) {
          user.role = role
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to update user role:', error)
        throw error
      }
    },

    async suspendUser(userId, reason) {
      try {
        await adminService.suspendUser(userId, reason)
        const user = this.users.find(u => u.id === userId)
        if (user) {
          user.status = 'suspended'
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to suspend user:', error)
        throw error
      }
    },

    async activateUser(userId) {
      try {
        await adminService.activateUser(userId)
        const user = this.users.find(u => u.id === userId)
        if (user) {
          user.status = 'active'
        }
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to activate user:', error)
        throw error
      }
    },

    async fetchPlatformStats() {
      this.loading = true
      try {
        const response = await adminService.getPlatformStats()
        this.platformStats = response.data
        this.error = null
      } catch (error) {
        this.error = error.message
        console.error('Failed to fetch platform stats:', error)
      } finally {
        this.loading = false
      }
    }
  }
})
