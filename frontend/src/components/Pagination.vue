<script setup lang="ts">
const props = defineProps<{
  currentPage: number
  totalPages:  number
}>()

const emit = defineEmits<{ page: [page: number] }>()

function visiblePages(): (number | '...')[] {
  const total   = props.totalPages
  const current = props.currentPage

  if (total <= 7) return Array.from({ length: total }, (_, i) => i)

  const pages: (number | '...')[] = [0]

  if (current > 2)       pages.push('...')
  for (let i = Math.max(1, current - 1); i <= Math.min(total - 2, current + 1); i++) {
    pages.push(i)
  }
  if (current < total - 3) pages.push('...')
  pages.push(total - 1)

  return pages
}
</script>

<template>
  <div class="flex items-center justify-end gap-1 flex-wrap">
    <button
      :disabled="currentPage === 0"
      @click="emit('page', currentPage - 1)"
      class="px-3 py-1.5 text-sm border border-gray-300 rounded-lg disabled:opacity-40 hover:bg-gray-50 transition-colors"
    >
      ← Prev
    </button>

    <template v-for="(p, i) in visiblePages()" :key="i">
      <span v-if="p === '...'" class="px-2 text-gray-400 select-none">…</span>
      <button
        v-else
        @click="emit('page', p as number)"
        :class="[
          'px-3 py-1.5 text-sm border rounded-lg transition-colors min-w-[36px]',
          p === currentPage
            ? 'bg-blue-600 text-white border-blue-600'
            : 'border-gray-300 hover:bg-gray-50',
        ]"
      >
        {{ (p as number) + 1 }}
      </button>
    </template>

    <button
      :disabled="currentPage >= totalPages - 1"
      @click="emit('page', currentPage + 1)"
      class="px-3 py-1.5 text-sm border border-gray-300 rounded-lg disabled:opacity-40 hover:bg-gray-50 transition-colors"
    >
      Next →
    </button>
  </div>
</template>
