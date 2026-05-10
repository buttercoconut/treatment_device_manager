<template>
  <div class="parameter-set-form">
    <h2>Parameter Set</h2>
    <form @submit.prevent="submitForm">
      <div v-for="(value, key) in form" :key="key" class="form-group">
        <label :for="key">{{ key }}</label>
        <input :id="key" v-model="form[key]" type="text" class="form-control" />
      </div>
      <button type="submit" class="btn btn-primary">Save</button>
    </form>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useTreatmentStore } from '../store'

const store = useTreatmentStore()
const form = reactive({
  frequency: store.parameterSet?.frequency || '',
  intensity: store.parameterSet?.intensity || '',
  duration: store.parameterSet?.duration || '',
})

function submitForm() {
  store.startTreatment({ ...form })
}
</script>

<style scoped>
.parameter-set-form {
  max-width: 600px;
  margin: 0 auto;
}
.form-group {
  margin-bottom: 1rem;
}
</style>
