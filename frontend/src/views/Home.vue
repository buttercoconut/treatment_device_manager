<template>
  <div class="home-page">
    <h1>Welcome to the Treatment Device Manager</h1>
    <router-link to="/parameter-set" class="btn btn-primary">Set Parameters</router-link>
    <router-link to="/treatment-progress" class="btn btn-secondary">View Progress</router-link>
  </div>
</template>

<script setup></script>

<style scoped>
.home-page {
  text-align: center;
  margin-top: 2rem;
}
.btn {
  margin: 0 0.5rem;
}
</style>
