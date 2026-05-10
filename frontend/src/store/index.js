import { defineStore } from 'pinia'
import api from '../services/api'

export const useTreatmentStore = defineStore('treatment', {
  state: () => ({
    parameterSet: null,
    progress: 0,
    sessionId: null,
  }),
  actions: {
    async fetchParameterSet(id) {
      const res = await api.get(`/parameter-sets/${id}`)
      this.parameterSet = res.data
    },
    async startTreatment(params) {
      const res = await api.post('/treatments', params)
      this.parameterSet = res.data
    },
    async updateProgress(sessionId) {
      const res = await api.get(`/treatments/${sessionId}/progress`)
      this.progress = res.data.progress
    },
  }),
})
