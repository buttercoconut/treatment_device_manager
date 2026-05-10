<template>
  <div class="treatment-progress">
    <h2>Treatment Progress</h2>
    <div class="progress-bar">
      <div class="progress" :style="{ width: progress + '%' }"></div>
    </div>
    <p>{{ progress }}% completed</p>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useTreatmentStore } from '../store'

const store = useTreatmentStore()
const progress = ref(store.progress)
let interval

onMounted(() => {
  interval = setInterval(() => {
    store.updateProgress(store.sessionId)
    progress.value = store.progress
  }, 2000)
})

onUnmounted(() => clearInterval(interval))
</script>

<style scoped>
.treatment-progress {
  max-width: 600px;
  margin: 0 auto;
}
.progress-bar {
  width: 100%;
  height: 20px;
  background: #e0e0e0;
  border-radius: 10px;
  overflow: hidden;
  margin-bottom: 1rem;
}
.progress {
  height: 100%;
  background: #42b983;
  transition: width 0.5s ease;
}
</style>
