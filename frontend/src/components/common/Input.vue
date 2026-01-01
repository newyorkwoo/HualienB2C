<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  modelValue: [String, Number],
  label: String,
  type: {
    type: String,
    default: 'text'
  },
  placeholder: String,
  error: String,
  required: Boolean,
  disabled: Boolean,
  rows: {
    type: Number,
    default: 3
  }
})

const emit = defineEmits(['update:modelValue'])

const inputValue = ref(props.modelValue)

watch(() => props.modelValue, (newVal) => {
  inputValue.value = newVal
})

const handleInput = (event) => {
  inputValue.value = event.target.value
  emit('update:modelValue', event.target.value)
}
</script>

<template>
  <div class="space-y-1">
    <label v-if="label" class="block text-sm font-medium text-neutral-700">
      {{ label }}
      <span v-if="required" class="text-red-500">*</span>
    </label>
    
    <textarea
      v-if="type === 'textarea'"
      :value="inputValue"
      @input="handleInput"
      :placeholder="placeholder"
      :disabled="disabled"
      :required="required"
      :rows="rows"
      class="input-nordic"
      :class="{ 'border-red-500 focus:ring-red-500': error }"
    />
    
    <input
      v-else
      :type="type"
      :value="inputValue"
      @input="handleInput"
      :placeholder="placeholder"
      :disabled="disabled"
      :required="required"
      class="input-nordic"
      :class="{ 'border-red-500 focus:ring-red-500': error }"
    />
    
    <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
  </div>
</template>
