import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('@/views/Home.vue'),
    meta: { title: '首頁' }
  },
  {
    path: '/merchants',
    name: 'MerchantList',
    component: () => import('@/views/MerchantList.vue'),
    meta: { title: '商家列表' }
  },
  {
    path: '/merchants/:id',
    name: 'MerchantDetail',
    component: () => import('@/views/MerchantDetail.vue'),
    meta: { title: '商家詳情' }
  },
  // 重定向：單數形式 /merchant/:id -> /merchants/:id
  {
    path: '/merchant/:id',
    redirect: to => {
      return { name: 'MerchantDetail', params: { id: to.params.id } }
    }
  },
  {
    path: '/products/:id',
    name: 'ProductDetail',
    component: () => import('@/views/ProductDetail.vue'),
    meta: { title: '商品詳情' }
  },
  {
    path: '/cart',
    name: 'Cart',
    component: () => import('@/views/Cart.vue'),
    meta: { title: '購物車', requiresAuth: true }
  },
  {
    path: '/checkout',
    name: 'Checkout',
    component: () => import('@/views/Checkout.vue'),
    meta: { title: '結帳', requiresAuth: true }
  },
  {
    path: '/orders',
    name: 'Orders',
    component: () => import('@/views/Orders.vue'),
    meta: { title: '我的訂單', requiresAuth: true }
  },
  {
    path: '/orders/:orderNumber',
    name: 'OrderDetail',
    component: () => import('@/views/OrderDetail.vue'),
    meta: { title: '訂單詳情', requiresAuth: true }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/Profile.vue'),
    meta: { title: '個人資料', requiresAuth: true }
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/auth/Login.vue'),
    meta: { title: '登入', guest: true }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/auth/Register.vue'),
    meta: { title: '註冊', guest: true }
  },
  // 商家後台路由
  {
    path: '/merchant',
    component: () => import('@/views/merchant/MerchantLayout.vue'),
    meta: { requiresAuth: true, role: 'merchant' },
    children: [
      {
        path: 'dashboard',
        name: 'MerchantDashboard',
        component: () => import('@/views/merchant/Dashboard.vue'),
        meta: { title: '商家儀表板' }
      },
      {
        path: 'products',
        name: 'MerchantProducts',
        component: () => import('@/views/merchant/Products.vue'),
        meta: { title: '商品管理' }
      },
      {
        path: 'orders',
        name: 'MerchantOrders',
        component: () => import('@/views/merchant/Orders.vue'),
        meta: { title: '訂單管理' }
      },
      {
        path: 'settings',
        name: 'MerchantSettings',
        component: () => import('@/views/merchant/Settings.vue'),
        meta: { title: '商家設定' }
      }
    ]
  },
  // 管理員後台路由
  {
    path: '/admin',
    component: () => import('@/views/admin/AdminLayout.vue'),
    meta: { requiresAuth: true, role: ['admin', 'super_admin'] },
    children: [
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: () => import('@/views/admin/Dashboard.vue'),
        meta: { title: '管理員儀表板' }
      },
      {
        path: 'merchants',
        name: 'AdminMerchants',
        component: () => import('@/views/admin/Merchants.vue'),
        meta: { title: '商家管理' }
      },
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('@/views/admin/Users.vue'),
        meta: { title: '用戶管理' }
      },
      {
        path: 'admins',
        name: 'AdminManagement',
        component: () => import('@/views/admin/AdminManagement.vue'),
        meta: { title: '管理員管理', role: 'super_admin' }
      },
      {
        path: 'settings',
        name: 'SystemSettings',
        component: () => import('@/views/admin/SystemSettings.vue'),
        meta: { title: '系統設定', role: 'super_admin' }
      }
    ]
  },
  // 整合測試頁面（開發用）
  {
    path: '/integration-test',
    name: 'IntegrationTest',
    component: () => import('@/views/IntegrationTest.vue'),
    meta: { title: '前後端整合測試' }
  },
  // 404 頁面
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/NotFound.vue'),
    meta: { title: '頁面不存在' }
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else {
      return { top: 0 }
    }
  }
})

// 路由守衛
router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore()

  // 設定頁面標題
  document.title = to.meta.title
    ? `${to.meta.title} - ${import.meta.env.VITE_APP_NAME}`
    : import.meta.env.VITE_APP_NAME

  // 檢查是否需要登入
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'Login', query: { redirect: to.fullPath } })
    return
  }

  // 檢查訪客專屬頁面（已登入用戶不能訪問）
  if (to.meta.guest && authStore.isAuthenticated) {
    next({ name: 'Home' })
    return
  }

  // 檢查角色權限
  if (to.meta.role) {
    const requiredRoles = Array.isArray(to.meta.role) ? to.meta.role : [to.meta.role]
    const userRole = authStore.user?.role
    
    // 超級管理員可以訪問所有頁面
    if (userRole === 'super_admin') {
      next()
      return
    }
    
    // 檢查用戶角色是否在允許的角色列表中
    if (!requiredRoles.includes(userRole)) {
      // 根據用戶角色重定向到對應首頁
      if (userRole === 'merchant') {
        next({ name: 'MerchantDashboard' })
      } else if (userRole === 'admin') {
        next({ name: 'AdminDashboard' })
      } else {
        next({ name: 'Home' })
      }
      return
    }
  }

  next()
})

export default router
