export interface AuthResponse {
  token: string
  username: string
  email: string
}

export interface LoginRequest {
  username: string
  password: string
}

export interface RegisterRequest {
  username: string
  email: string
  password: string
}

export interface Transaction {
  id: number
  amount: number
  currency: string
  description: string | null
  counterpartyIban: string
  createdAt: string
}

export interface TransactionRequest {
  amount: number
  currency: string
  description?: string
  counterpartyIban: string
}

export interface PageResponse<T> {
  content: T[]
  page: number
  size: number
  totalElements: number
  totalPages: number
  last: boolean
}

export interface TransactionFilters {
  page: number
  size: number
  sortBy: string
  sortDir: 'asc' | 'desc'
  startDate?: string
  endDate?: string
}
