<script setup lang="ts">
import type { Transaction } from '@/types'

const props = defineProps<{
  transactions: Transaction[]
  sortBy: string
  sortDir: 'asc' | 'desc'
}>()

const emit = defineEmits<{ sort: [field: string] }>()

function formatDate(iso: string) {
  return new Date(iso).toLocaleString('en-GB', {
    day: '2-digit', month: 'short', year: 'numeric',
    hour: '2-digit', minute: '2-digit',
  })
}

function formatAmount(amount: number, currency: string) {
  try {
    return new Intl.NumberFormat('en-US', { style: 'currency', currency }).format(amount)
  } catch {
    return `${amount} ${currency}`
  }
}

function sortIcon(field: string) {
  if (props.sortBy !== field) return '↕'
  return props.sortDir === 'asc' ? '↑' : '↓'
}
</script>

<template>
  <div class="overflow-x-auto">
    <table class="w-full text-sm">
      <thead>
        <tr class="bg-gray-50 text-left">
          <th
            class="px-4 md:px-6 py-3 font-medium text-gray-500 cursor-pointer hover:text-gray-800 select-none whitespace-nowrap"
            @click="emit('sort', 'createdAt')"
          >
            Date {{ sortIcon('createdAt') }}
          </th>
          <th
            class="px-4 md:px-6 py-3 font-medium text-gray-500 cursor-pointer hover:text-gray-800 select-none text-right whitespace-nowrap"
            @click="emit('sort', 'amount')"
          >
            Amount {{ sortIcon('amount') }}
          </th>
          <th class="px-4 md:px-6 py-3 font-medium text-gray-500 whitespace-nowrap">
            Currency
          </th>
          <th class="px-4 md:px-6 py-3 font-medium text-gray-500 hidden md:table-cell">
            Description
          </th>
          <th class="px-4 md:px-6 py-3 font-medium text-gray-500 hidden lg:table-cell whitespace-nowrap">
            Counterparty IBAN
          </th>
        </tr>
      </thead>
      <tbody class="divide-y divide-gray-100">
        <tr v-if="transactions.length === 0">
          <td colspan="5" class="px-6 py-16 text-center text-gray-400">
            <div class="flex flex-col items-center gap-2">
              <svg class="w-10 h-10 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"
                  d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
              <span>No transactions found</span>
            </div>
          </td>
        </tr>
        <tr
          v-for="tx in transactions"
          :key="tx.id"
          class="hover:bg-gray-50 transition-colors"
        >
          <td class="px-4 md:px-6 py-3 text-gray-600 whitespace-nowrap text-xs">
            {{ formatDate(tx.createdAt) }}
          </td>
          <td class="px-4 md:px-6 py-3 text-right font-semibold text-gray-900 whitespace-nowrap">
            {{ formatAmount(tx.amount, tx.currency) }}
          </td>
          <td class="px-4 md:px-6 py-3">
            <span class="inline-flex items-center bg-blue-50 text-blue-700 px-2 py-0.5 rounded text-xs font-medium">
              {{ tx.currency }}
            </span>
          </td>
          <td class="px-4 md:px-6 py-3 text-gray-600 hidden md:table-cell max-w-xs truncate">
            {{ tx.description || '—' }}
          </td>
          <td class="px-4 md:px-6 py-3 font-mono text-xs text-gray-500 hidden lg:table-cell whitespace-nowrap">
            {{ tx.counterpartyIban }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
