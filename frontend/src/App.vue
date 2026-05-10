<template>
  <div id="app">
    <router-view />
  </div>
</template>

<script setup>
import { createApp } from 'vue'
import App from './App.vue'
import router from './router/index'
import { createPinia } from 'pinia'

const app = createApp(App)
app.use(createPinia())
app.use(router)
app.mount('#app')
</script>
