import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import MonitoringDashboard from '../components/MonitoringDashboard.vue'
import ControlPanel from '../components/ControlPanel.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/monitor', name: 'Monitoring', component: MonitoringDashboard },
  { path: '/control', name: 'Control', component: ControlPanel }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
