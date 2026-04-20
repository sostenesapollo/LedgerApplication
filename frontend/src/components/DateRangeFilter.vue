<script setup lang="ts">
import { ref } from 'vue'

const emit = defineEmits<{ filter: [startDate: string, endDate: string] }>()

const startDate = ref('')
const endDate   = ref('')

function apply() {
  emit('filter', startDate.value, endDate.value)
}

function clear() {
  startDate.value = ''
  endDate.value   = ''
  emit('filter', '', '')
}
</script>

<template>
  <div class="bg-white rounded-xl border border-gray-200 px-4 md:px-6 py-4">
    <div class="flex flex-wrap items-end gap-3">
      <div>
        <label class="block text-xs font-medium text-gray-500 mb-1.5 uppercase tracking-wide">From</label>
        <input
          v-model="startDate"
          type="date"
          :max="endDate || undefined"
          class="px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>
      <div>
        <label class="block text-xs font-medium text-gray-500 mb-1.5 uppercase tracking-wide">To</label>
        <input
          v-model="endDate"
          type="date"
          :min="startDate || undefined"
          class="px-3 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>
      <button
        @click="apply"
        class="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-blue-700 transition-colors"
      >
        Apply Filter
      </button>
      <button
        v-if="startDate || endDate"
        @click="clear"
        class="text-gray-500 hover:text-gray-700 px-3 py-2 text-sm rounded-lg hover:bg-gray-100 transition-colors"
      >
        Clear
      </button>
    </div>
  </div>
</template>
