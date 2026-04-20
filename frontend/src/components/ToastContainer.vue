<script setup lang="ts">
import { useToastStore } from '@/stores/toast'

const store = useToastStore()

const colorMap: Record<string, string> = {
  success: 'bg-green-500',
  error:   'bg-red-500',
  info:    'bg-blue-500',
}
</script>

<template>
  <Teleport to="body">
    <div class="fixed bottom-4 right-4 z-[100] flex flex-col gap-2 pointer-events-none">
      <TransitionGroup
        tag="div"
        class="flex flex-col gap-2"
        enter-active-class="transition-all duration-300 ease-out"
        enter-from-class="translate-x-full opacity-0"
        enter-to-class="translate-x-0 opacity-100"
        leave-active-class="transition-all duration-200 ease-in"
        leave-from-class="translate-x-0 opacity-100"
        leave-to-class="translate-x-full opacity-0"
      >
        <div
          v-for="toast in store.toasts"
          :key="toast.id"
          :class="[
            'flex items-center gap-3 px-4 py-3 rounded-xl text-white text-sm shadow-lg min-w-72 max-w-sm pointer-events-auto',
            colorMap[toast.type],
          ]"
        >
          <span class="flex-1">{{ toast.message }}</span>
          <button
            @click="store.remove(toast.id)"
            class="text-white/70 hover:text-white text-lg leading-none flex-shrink-0"
          >
            &times;
          </button>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>
