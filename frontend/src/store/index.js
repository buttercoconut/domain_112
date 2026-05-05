import { createStore } from 'vuex'

export default createStore({
  state: {
    systemStatus: {
      powerOutput: 0,
      temperature: 0,
      voltage: 0
    },
    controlSettings: {
      inverterMode: 'auto',
      maxPower: 5000
    }
  },
  mutations: {
    setSystemStatus(state, payload) {
      state.systemStatus = { ...state.systemStatus, ...payload }
    },
    setControlSettings(state, payload) {
      state.controlSettings = { ...state.controlSettings, ...payload }
    }
  },
  actions: {
    updateSystemStatus({ commit }, payload) {
      commit('setSystemStatus', payload)
    },
    updateControlSettings({ commit }, payload) {
      commit('setControlSettings', payload)
    }
  },
  getters: {
    systemStatus: state => state.systemStatus,
    controlSettings: state => state.controlSettings
  }
})
