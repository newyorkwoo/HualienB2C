import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { fileURLToPath, URL } from 'node:url'

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    vue({
      template: {
        compilerOptions: {
          // 跳過非 Vue 組件的自定義元素
          isCustomElement: (tag) => tag.startsWith('ion-')
        }
      }
    })
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  },
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      }
    }
  },
  build: {
    // 代碼分割優化
    rollupOptions: {
      output: {
        manualChunks: {
          // 將 Vue 核心庫分離
          'vue-vendor': ['vue', 'vue-router', 'pinia'],
          // 將 UI 組件分離（如果有大型 UI 庫）
          // 'ui-vendor': ['element-plus'],
        }
      }
    },
    // 啟用 gzip 壓縮
    minify: 'terser',
    terserOptions: {
      compress: {
        drop_console: true, // 生產環境移除 console
        drop_debugger: true
      }
    },
    // 提高 chunk 大小警告閾值
    chunkSizeWarningLimit: 1000,
    // CSS 代碼分割
    cssCodeSplit: true
  },
  // 優化依賴預構建
  optimizeDeps: {
    include: ['vue', 'vue-router', 'pinia']
  }
})
