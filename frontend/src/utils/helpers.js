/**
 * 防抖函數 - 延遲執行，只執行最後一次
 * @param {Function} func - 要執行的函數
 * @param {number} wait - 延遲時間（毫秒）
 * @returns {Function} 防抖後的函數
 */
export function debounce(func, wait = 300) {
  let timeout
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout)
      func(...args)
    }
    clearTimeout(timeout)
    timeout = setTimeout(later, wait)
  }
}

/**
 * 節流函數 - 限制執行頻率
 * @param {Function} func - 要執行的函數
 * @param {number} limit - 時間間隔（毫秒）
 * @returns {Function} 節流後的函數
 */
export function throttle(func, limit = 300) {
  let inThrottle
  return function executedFunction(...args) {
    if (!inThrottle) {
      func(...args)
      inThrottle = true
      setTimeout(() => inThrottle = false, limit)
    }
  }
}

/**
 * 深度克隆對象
 * @param {*} obj - 要克隆的對象
 * @returns {*} 克隆後的對象
 */
export function deepClone(obj) {
  if (obj === null || typeof obj !== 'object') return obj
  if (obj instanceof Date) return new Date(obj.getTime())
  if (obj instanceof Array) return obj.map(item => deepClone(item))
  if (obj instanceof Object) {
    const clonedObj = {}
    for (const key in obj) {
      if (obj.hasOwnProperty(key)) {
        clonedObj[key] = deepClone(obj[key])
      }
    }
    return clonedObj
  }
}

/**
 * 格式化價格
 * @param {number} price - 價格
 * @returns {string} 格式化後的價格
 */
export function formatPrice(price) {
  return new Intl.NumberFormat('zh-TW', {
    style: 'currency',
    currency: 'TWD',
    minimumFractionDigits: 0
  }).format(price)
}

/**
 * 格式化日期
 * @param {string|Date} date - 日期
 * @param {string} format - 格式
 * @returns {string} 格式化後的日期
 */
export function formatDate(date, format = 'YYYY-MM-DD') {
  const d = new Date(date)
  const year = d.getFullYear()
  const month = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  const hours = String(d.getHours()).padStart(2, '0')
  const minutes = String(d.getMinutes()).padStart(2, '0')
  const seconds = String(d.getSeconds()).padStart(2, '0')

  return format
    .replace('YYYY', year)
    .replace('MM', month)
    .replace('DD', day)
    .replace('HH', hours)
    .replace('mm', minutes)
    .replace('ss', seconds)
}

/**
 * 解析 JSON 字符串，失敗時返回默認值
 * @param {string} str - JSON 字符串
 * @param {*} defaultValue - 默認值
 * @returns {*} 解析後的對象或默認值
 */
export function safeJsonParse(str, defaultValue = null) {
  try {
    return JSON.parse(str)
  } catch {
    return defaultValue
  }
}

/**
 * 獲取圖片數組
 * @param {string|array} images - 圖片數據
 * @param {string} fallback - 默認圖片
 * @returns {array} 圖片數組
 */
export function getImageArray(images, fallback = 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop') {
  if (!images) return [fallback]
  
  try {
    const imageArray = typeof images === 'string' ? JSON.parse(images) : images
    return Array.isArray(imageArray) && imageArray.length > 0 ? imageArray : [fallback]
  } catch {
    return [fallback]
  }
}
