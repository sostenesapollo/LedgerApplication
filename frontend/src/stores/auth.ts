import { defineStore } from 'pinia'
import { computed, ref } from 'vue'
import { authApi } from '@/api/auth'
import type { LoginRequest, RegisterRequest } from '@/types'

export const useAuthStore = defineStore('auth', () => {
  const token    = ref<string | null>(sessionStorage.getItem('token'))
  const username = ref<string | null>(sessionStorage.getItem('username'))
  const email    = ref<string | null>(sessionStorage.getItem('email'))

  const isAuthenticated = computed(() => !!token.value)

  async function login(credentials: LoginRequest) {
    const { data } = await authApi.login(credentials)
    persist(data.token, data.username, data.email)
  }

  async function register(request: RegisterRequest) {
    const { data } = await authApi.register(request)
    persist(data.token, data.username, data.email)
  }

  function persist(t: string, u: string, e: string) {
    token.value    = t
    username.value = u
    email.value    = e
    sessionStorage.setItem('token',    t)
    sessionStorage.setItem('username', u)
    sessionStorage.setItem('email',    e)
  }

  function logout() {
    token.value = username.value = email.value = null
    sessionStorage.clear()
  }

  return { token, username, email, isAuthenticated, login, register, logout }
})
