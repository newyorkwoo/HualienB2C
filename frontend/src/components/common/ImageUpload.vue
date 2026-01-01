<script setup>
import { ref } from 'vue'

const props = defineProps({
  modelValue: [String, Array],
  accept: {
    type: String,
    default: 'image/*'
  },
  multiple: {
    type: Boolean,
    default: false
  },
  maxSize: {
    type: Number,
    default: 5 * 1024 * 1024 // 5MB
  }
})

const emit = defineEmits(['update:modelValue', 'upload'])

const isDragging = ref(false)
const fileInput = ref(null)
const previewUrls = ref([])

const handleFileSelect = (event) => {
  const files = Array.from(event.target.files)
  processFiles(files)
}

const handleDrop = (event) => {
  isDragging.value = false
  const files = Array.from(event.dataTransfer.files)
  processFiles(files)
}

const processFiles = (files) => {
  const validFiles = files.filter(file => {
    if (file.size > props.maxSize) {
      alert(`檔案 ${file.name} 超過大小限制 (${props.maxSize / 1024 / 1024}MB)`)
      return false
    }
    return true
  })
  
  if (validFiles.length > 0) {
    // 創建預覽
    validFiles.forEach(file => {
      const reader = new FileReader()
      reader.onload = (e) => {
        if (props.multiple) {
          previewUrls.value.push(e.target.result)
        } else {
          previewUrls.value = [e.target.result]
        }
      }
      reader.readAsDataURL(file)
    })
    
    emit('upload', validFiles)
  }
}

const removeImage = (index) => {
  previewUrls.value.splice(index, 1)
}

const triggerFileInput = () => {
  fileInput.value.click()
}
</script>

<template>
  <div>
    <div
      @click="triggerFileInput"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="handleDrop"
      :class="[
        'border-2 border-dashed rounded-nordic p-6 text-center cursor-pointer transition-colors',
        isDragging ? 'border-primary-500 bg-primary-50' : 'border-neutral-300 hover:border-primary-400 hover:bg-neutral-50'
      ]"
    >
      <svg class="mx-auto h-12 w-12 text-neutral-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
      </svg>
      <p class="mt-2 text-sm text-neutral-600">
        點擊上傳或拖曳檔案至此
      </p>
      <p class="mt-1 text-xs text-neutral-500">
        最大 {{ maxSize / 1024 / 1024 }}MB
      </p>
      
      <input
        ref="fileInput"
        type="file"
        :accept="accept"
        :multiple="multiple"
        @change="handleFileSelect"
        class="hidden"
      />
    </div>
    
    <!-- 預覽 -->
    <div v-if="previewUrls.length > 0" class="mt-4 grid grid-cols-2 md:grid-cols-4 gap-4">
      <div
        v-for="(url, index) in previewUrls"
        :key="index"
        class="relative group"
      >
        <img :src="url" class="w-full h-32 object-cover rounded-nordic" />
        <button
          @click.stop="removeImage(index)"
          class="absolute top-2 right-2 bg-red-600 text-white rounded-full p-1 opacity-0 group-hover:opacity-100 transition-opacity"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>
