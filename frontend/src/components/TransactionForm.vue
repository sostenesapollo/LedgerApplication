<script setup lang="ts">
import { reactive, ref } from 'vue'
import { transactionsApi } from '@/api/transactions'
import { useToastStore } from '@/stores/toast'
import type { AxiosError } from 'axios'

const emit = defineEmits<{ close: []; created: [] }>()

const toastStore = useToastStore()
const loading    = ref(false)
const errors     = reactive<Record<string, string>>({})

const IBAN_RE = /^[A-Z]{2}[0-9]{2}[A-Z0-9]{4,30}$/

const CURRENCIES = ['EUR', 'USD', 'GBP', 'CHF', 'JPY', 'CAD', 'AUD', 'SEK', 'NOK', 'DKK']

const form = reactive({
  amount:           '',
  currency:         'EUR',
  description:      '',
  counterpartyIban: '',
})

function clearErrors() {
  Object.keys(errors).forEach((k) => delete errors[k])
}

function validate(): boolean {
  clearErrors()
  let valid = true

  const amount = parseFloat(form.amount)
  if (!form.amount || isNaN(amount) || amount <= 0) {
    errors.amount = 'Amount must be a positive number'
    valid = false
  }

  const iban = form.counterpartyIban.replace(/\s/g, '').toUpperCase()
  if (!IBAN_RE.test(iban)) {
    errors.counterpartyIban = 'Invalid IBAN format (e.g. GB29NWBK60161331926819)'
    valid = false
  }

  return valid
}

async function submit() {
  if (!validate()) return
  loading.value = true
  try {
    await transactionsApi.create({
      amount:           parseFloat(form.amount),
      currency:         form.currency,
      description:      form.description.trim() || undefined,
      counterpartyIban: form.counterpartyIban.replace(/\s/g, '').toUpperCase(),
    })
    emit('created')
  } catch (err) {
    const e = err as AxiosError<{ detail?: string; errors?: Record<string, string> }>
    if (e.response?.data?.errors) {
      Object.assign(errors, e.response.data.errors)
    } else {
      toastStore.add(e.response?.data?.detail || 'Failed to create transaction', 'error')
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div
    class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50"
    @click.self="emit('close')"
  >
    <div class="bg-white rounded-2xl shadow-2xl w-full max-w-md">
      <!-- Header -->
      <div class="flex items-center justify-between px-6 py-4 border-b border-gray-100">
        <h2 class="text-lg font-semibold text-gray-900">New Transaction</h2>
        <button
          @click="emit('close')"
          class="text-gray-400 hover:text-gray-600 text-2xl leading-none w-8 h-8 flex items-center justify-center rounded-lg hover:bg-gray-100"
        >
          &times;
        </button>
      </div>

      <!-- Form -->
      <form @submit.prevent="submit" class="p-6 space-y-4" novalidate>

        <!-- Amount + Currency -->
        <div class="flex gap-3">
          <div class="flex-1">
            <label class="block text-sm font-medium text-gray-700 mb-1">Amount</label>
            <input
              v-model="form.amount"
              type="number"
              min="0.01"
              step="0.01"
              placeholder="100.00"
              :class="[
                'w-full px-3 py-2.5 border rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 transition',
                errors.amount ? 'border-red-400 bg-red-50' : 'border-gray-300',
              ]"
            />
            <p v-if="errors.amount" class="text-red-500 text-xs mt-1">{{ errors.amount }}</p>
          </div>
          <div class="w-28">
            <label class="block text-sm font-medium text-gray-700 mb-1">Currency</label>
            <select
              v-model="form.currency"
              class="w-full px-3 py-2.5 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
            >
              <option v-for="c in CURRENCIES" :key="c" :value="c">{{ c }}</option>
            </select>
          </div>
        </div>

        <!-- IBAN -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Counterparty IBAN</label>
          <input
            v-model="form.counterpartyIban"
            type="text"
            placeholder="GB29NWBK60161331926819"
            maxlength="34"
            :class="[
              'w-full px-3 py-2.5 border rounded-lg text-sm font-mono focus:outline-none focus:ring-2 focus:ring-blue-500 transition',
              errors.counterpartyIban ? 'border-red-400 bg-red-50' : 'border-gray-300',
            ]"
          />
          <p v-if="errors.counterpartyIban" class="text-red-500 text-xs mt-1">{{ errors.counterpartyIban }}</p>
        </div>

        <!-- Description -->
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">
            Description <span class="text-gray-400 font-normal">(optional)</span>
          </label>
          <input
            v-model="form.description"
            type="text"
            maxlength="500"
            placeholder="Payment for invoice #1234"
            class="w-full px-3 py-2.5 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <!-- Actions -->
        <div class="flex gap-3 pt-2">
          <button
            type="button"
            @click="emit('close')"
            class="flex-1 px-4 py-2.5 border border-gray-300 text-gray-700 rounded-lg text-sm font-medium hover:bg-gray-50 transition-colors"
          >
            Cancel
          </button>
          <button
            type="submit"
            :disabled="loading"
            class="flex-1 bg-blue-600 text-white px-4 py-2.5 rounded-lg text-sm font-medium hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            {{ loading ? 'Creating…' : 'Create Transaction' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>
