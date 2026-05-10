import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import ParameterSet from '../views/ParameterSet.vue'
import TreatmentProgress from '../views/TreatmentProgress.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/parameter-set', name: 'ParameterSet', component: ParameterSet },
  { path: '/treatment-progress', name: 'TreatmentProgress', component: TreatmentProgress },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
