import apiClient from './client'
import type { PageResponse, Transaction, TransactionRequest } from '@/types'

export interface GetTransactionsParams {
  page?: number
  size?: number
  sortBy?: string
  sortDir?: string
  startDate?: string
  endDate?: string
}

export const transactionsApi = {
  getAll: (params: GetTransactionsParams) =>
    apiClient.get<PageResponse<Transaction>>('/api/transactions', { params }),

  create: (data: TransactionRequest) =>
    apiClient.post<Transaction>('/api/transactions', data),
}
