<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  modelValue: [String, Number, Boolean],
  label: String,
  options: {
    type: Array,
    required: true
  },
  valueKey: {
    type: String,
    default: 'value'
  },
  labelKey: {
    type: String,
    default: 'label'
  },
  placeholder: String,
  error: String,
  required: Boolean,
  disabled: Boolean
})

const emit = defineEmits(['update:modelValue'])

const selectValue = ref(props.modelValue)

watch(() => props.modelValue, (newVal) => {
  selectValue.value = newVal
})

const handleChange = (event) => {
  selectValue.value = event.target.value
  emit('update:modelValue', event.target.value)
}
</script>

<template>
  <div class="space-y-1">
    <label v-if="label" class="block text-sm font-medium text-neutral-700">
      {{ label }}
      <span v-if="required" class="text-red-500">*</span>
    </label>
    
    <select
      :value="selectValue"
      @change="handleChange"
      :disabled="disabled"
      :required="required"
      class="input-nordic"
      :class="{ 'border-red-500 focus:ring-red-500': error }"
    >
      <option v-if="placeholder" value="">{{ placeholder }}</option>
      <option
        v-for="option in options"
        :key="option[valueKey]"
        :value="option[valueKey]"
      >
        {{ option[labelKey] }}
      </option>
    </select>
    
    <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
  </div>
</template>
