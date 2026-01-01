<template>
  <div class="lazy-image-wrapper" :class="wrapperClass">
    <img
      v-if="isLoaded"
      :src="actualSrc"
      :alt="alt"
      :class="imageClass"
      @error="handleError"
    />
    <div
      v-else
      class="lazy-image-placeholder"
      :class="imageClass"
      :style="placeholderStyle"
    >
      <div class="lazy-image-spinner">
        <svg class="animate-spin h-8 w-8 text-neutral-400" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'

const props = defineProps({
  src: {
    type: String,
    required: true
  },
  alt: {
    type: String,
    default: ''
  },
  fallback: {
    type: String,
    default: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop'
  },
  imageClass: {
    type: String,
    default: ''
  },
  wrapperClass: {
    type: String,
    default: ''
  }
})

const isLoaded = ref(false)
const actualSrc = ref(props.src)
const observer = ref(null)
const imgRef = ref(null)

const placeholderStyle = {
  backgroundColor: '#f3f4f6',
  display: 'flex',
  alignItems: 'center',
  justifyContent: 'center'
}

const handleError = () => {
  actualSrc.value = props.fallback
}

const loadImage = () => {
  const img = new Image()
  img.src = props.src
  
  img.onload = () => {
    actualSrc.value = props.src
    isLoaded.value = true
  }
  
  img.onerror = () => {
    actualSrc.value = props.fallback
    isLoaded.value = true
  }
}

onMounted(() => {
  // 使用 Intersection Observer 實現懶加載
  if ('IntersectionObserver' in window) {
    observer.value = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          loadImage()
          observer.value.disconnect()
        }
      })
    }, {
      rootMargin: '50px' // 提前 50px 開始加載
    })

    // 觀察容器元素
    const wrapper = document.querySelector('.lazy-image-wrapper')
    if (wrapper) {
      observer.value.observe(wrapper)
    }
  } else {
    // 不支持 Intersection Observer，直接加載
    loadImage()
  }
})

onBeforeUnmount(() => {
  if (observer.value) {
    observer.value.disconnect()
  }
})
</script>

<style scoped>
.lazy-image-wrapper {
  position: relative;
  overflow: hidden;
}

.lazy-image-placeholder {
  width: 100%;
  height: 100%;
  background-color: #f3f4f6;
}

.lazy-image-spinner {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100%;
}
</style>
