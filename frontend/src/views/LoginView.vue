<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { useToastStore } from '@/stores/toast'
import type { AxiosError } from 'axios'

type Mode = 'login' | 'register'

const router     = useRouter()
const authStore  = useAuthStore()
const toastStore = useToastStore()

const mode    = ref<Mode>('login')
const loading = ref(false)
const errors  = reactive<Record<string, string>>({})

const form = reactive({ username: '', email: '', password: '' })

function setMode(m: Mode) {
  mode.value = m
  clearErrors()
}

function clearErrors() {
  Object.keys(errors).forEach((k) => delete errors[k])
}

function validate(): boolean {
  clearErrors()
  let valid = true
  if (!form.username.trim()) {
    errors.username = 'Username is required'
    valid = false
  }
  if (mode.value === 'register') {
    if (!form.email || !/\S+@\S+\.\S+/.test(form.email)) {
      errors.email = 'A valid email address is required'
      valid = false
    }
    if (form.password.length < 8) {
      errors.password = 'Password must be at least 8 characters'
      valid = false
    }
  } else if (!form.password) {
    errors.password = 'Password is required'
    valid = false
  }
  return valid
}

async function submit() {
  if (!validate()) return
  loading.value = true
  try {
    if (mode.value === 'login') {
      await authStore.login({ username: form.username, password: form.password })
    } else {
      await authStore.register({ username: form.username, email: form.email, password: form.password })
    }
    router.push('/dashboard')
  } catch (err) {
    const e = err as AxiosError<{ detail?: string; errors?: Record<string, string> }>
    if (e.response?.data?.errors) {
      Object.assign(errors, e.response.data.errors)
    } else {
      toastStore.add(e.response?.data?.detail || 'Authentication failed. Please try again.', 'error')
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl shadow-xl w-full max-w-md p-8">

      <div class="text-center mb-8">
        <div class="text-3xl font-bold text-blue-700 tracking-tight">RS2 Ledger</div>
        <p class="text-gray-500 text-sm mt-1">Secure Transaction Management</p>
      </div>

      <!-- Mode Tabs -->
      <div class="flex rounded-xl bg-gray-100 p-1 mb-6 gap-1">
        <button
          v-for="m in (['login', 'register'] as Mode[])"
          :key="m"
          @click="setMode(m)"
          :class="[
            'flex-1 py-2 rounded-lg text-sm font-medium transition-all',
            mode === m ? 'bg-white shadow text-blue-700' : 'text-gray-500 hover:text-gray-700',
          ]"
        >
          {{ m === 'login' ? 'Sign In' : 'Create Account' }}
        </button>
      </div>

      <form @submit.prevent="submit" class="space-y-4" novalidate>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Username</label>
          <input
            v-model="form.username"
            type="text"
            autocomplete="username"
            placeholder="your_username"
            :class="[
              'w-full px-3 py-2.5 border rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 transition',
              errors.username ? 'border-red-400 bg-red-50' : 'border-gray-300',
            ]"
          />
          <p v-if="errors.username" class="text-red-500 text-xs mt-1">{{ errors.username }}</p>
        </div>

        <Transition name="fade">
          <div v-if="mode === 'register'">
            <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
            <input
              v-model="form.email"
              type="email"
              autocomplete="email"
              placeholder="you@example.com"
              :class="[
                'w-full px-3 py-2.5 border rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 transition',
                errors.email ? 'border-red-400 bg-red-50' : 'border-gray-300',
              ]"
            />
            <p v-if="errors.email" class="text-red-500 text-xs mt-1">{{ errors.email }}</p>
          </div>
        </Transition>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Password</label>
          <input
            v-model="form.password"
            type="password"
            autocomplete="current-password"
            placeholder="••••••••"
            :class="[
              'w-full px-3 py-2.5 border rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 transition',
              errors.password ? 'border-red-400 bg-red-50' : 'border-gray-300',
            ]"
          />
          <p v-if="errors.password" class="text-red-500 text-xs mt-1">{{ errors.password }}</p>
        </div>

        <button
          type="submit"
          :disabled="loading"
          class="w-full bg-blue-600 text-white py-2.5 rounded-lg font-medium hover:bg-blue-700 active:scale-[0.98] disabled:opacity-50 disabled:cursor-not-allowed transition-all"
        >
          <span v-if="loading" class="flex items-center justify-center gap-2">
            <svg class="animate-spin h-4 w-4" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" />
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
            </svg>
            Please wait…
          </span>
          <span v-else>{{ mode === 'login' ? 'Sign In' : 'Create Account' }}</span>
        </button>
      </form>
    </div>
  </div>
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active { transition: opacity 0.2s, transform 0.2s; }
.fade-enter-from,
.fade-leave-to    { opacity: 0; transform: translateY(-4px); }
</style>
