<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useToastStore } from '@/stores/toast'
import { transactionsApi } from '@/api/transactions'
import TransactionTable from '@/components/TransactionTable.vue'
import TransactionForm from '@/components/TransactionForm.vue'
import DateRangeFilter from '@/components/DateRangeFilter.vue'
import Pagination from '@/components/Pagination.vue'
import type { PageResponse, Transaction } from '@/types'

const router     = useRouter()
const authStore  = useAuthStore()
const toastStore = useToastStore()

const pageData = ref<PageResponse<Transaction> | null>(null)
const loading  = ref(false)
const showForm = ref(false)

const filters = reactive({
  page:      0,
  size:      10,
  sortBy:    'createdAt',
  sortDir:   'desc' as 'asc' | 'desc',
  startDate: undefined as string | undefined,
  endDate:   undefined as string | undefined,
})

async function fetchTransactions() {
  loading.value = true
  try {
    const params: Record<string, unknown> = {
      page:    filters.page,
      size:    filters.size,
      sortBy:  filters.sortBy,
      sortDir: filters.sortDir,
    }
    if (filters.startDate) {
      params.startDate = new Date(filters.startDate).toISOString()
    }
    if (filters.endDate) {
      const end = new Date(filters.endDate)
      end.setHours(23, 59, 59, 999)
      params.endDate = end.toISOString()
    }
    const { data } = await transactionsApi.getAll(params as never)
    pageData.value = data
  } catch {
    toastStore.add('Failed to load transactions', 'error')
  } finally {
    loading.value = false
  }
}

function onSort(field: string) {
  if (filters.sortBy === field) {
    filters.sortDir = filters.sortDir === 'asc' ? 'desc' : 'asc'
  } else {
    filters.sortBy  = field
    filters.sortDir = 'desc'
  }
  filters.page = 0
  fetchTransactions()
}

function onPage(page: number) {
  filters.page = page
  fetchTransactions()
}

function onDateFilter(start: string, end: string) {
  filters.startDate = start || undefined
  filters.endDate   = end   || undefined
  filters.page      = 0
  fetchTransactions()
}

function onTransactionCreated() {
  showForm.value = false
  toastStore.add('Transaction recorded successfully', 'success')
  filters.page = 0
  fetchTransactions()
}

function logout() {
  authStore.logout()
  router.push('/login')
}

onMounted(fetchTransactions)
</script>

<template>
  <div class="min-h-screen bg-gray-50">

    <!-- Header -->
    <header class="bg-white border-b border-gray-200 sticky top-0 z-10">
      <div class="max-w-7xl mx-auto px-4 md:px-6 py-4 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <span class="text-xl font-bold text-blue-700">RS2 Ledger</span>
          <span class="hidden sm:block text-sm text-gray-400">|</span>
          <span class="hidden sm:block text-sm text-gray-500">{{ authStore.username }}</span>
        </div>
        <div class="flex items-center gap-2">
          <button
            @click="showForm = true"
            class="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-blue-700 transition-colors"
          >
            + New Transaction
          </button>
          <button
            @click="logout"
            class="text-gray-500 hover:text-gray-700 px-3 py-2 text-sm rounded-lg hover:bg-gray-100 transition-colors"
          >
            Sign Out
          </button>
        </div>
      </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 md:px-6 py-6 space-y-4">

      <!-- Stats Bar -->
      <div class="grid grid-cols-2 sm:grid-cols-3 gap-4">
        <div class="bg-white rounded-xl border border-gray-200 p-4">
          <p class="text-xs font-medium text-gray-500 uppercase tracking-wide">Total Transactions</p>
          <p class="text-2xl font-bold text-gray-900 mt-1">{{ pageData?.totalElements ?? '—' }}</p>
        </div>
        <div class="bg-white rounded-xl border border-gray-200 p-4">
          <p class="text-xs font-medium text-gray-500 uppercase tracking-wide">Page</p>
          <p class="text-2xl font-bold text-gray-900 mt-1">
            {{ pageData ? pageData.page + 1 : '—' }} / {{ pageData?.totalPages ?? '—' }}
          </p>
        </div>
        <div class="bg-white rounded-xl border border-gray-200 p-4 hidden sm:block">
          <p class="text-xs font-medium text-gray-500 uppercase tracking-wide">Account</p>
          <p class="text-sm font-semibold text-gray-900 mt-1 truncate">{{ authStore.email }}</p>
        </div>
      </div>

      <!-- Date Filter -->
      <DateRangeFilter @filter="onDateFilter" />

      <!-- Transactions Table -->
      <div class="bg-white rounded-xl border border-gray-200 overflow-hidden">
        <div class="px-4 md:px-6 py-4 border-b border-gray-100 flex items-center justify-between">
          <h2 class="font-semibold text-gray-900">Transaction History</h2>
          <div v-if="loading" class="flex items-center gap-2 text-sm text-gray-400">
            <svg class="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" />
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
            </svg>
            Loading…
          </div>
        </div>

        <TransactionTable
          :transactions="pageData?.content ?? []"
          :sort-by="filters.sortBy"
          :sort-dir="filters.sortDir"
          @sort="onSort"
        />

        <div
          v-if="pageData && pageData.totalPages > 1"
          class="px-4 md:px-6 py-4 border-t border-gray-100"
        >
          <Pagination
            :current-page="filters.page"
            :total-pages="pageData.totalPages"
            @page="onPage"
          />
        </div>
      </div>
    </main>

    <!-- New Transaction Modal -->
    <TransactionForm
      v-if="showForm"
      @close="showForm = false"
      @created="onTransactionCreated"
    />
  </div>
</template>
