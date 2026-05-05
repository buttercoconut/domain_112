<template>
  <div class="home">
    <h1>Welcome to Solar Power Monitoring</h1>
    <p>Use the navigation to view real‑time data or adjust settings.</p>
    <router-link to="/monitor">Go to Monitoring Dashboard</router-link>
    <br/>
    <router-link to="/control">Go to Control Panel</router-link>
  </div>
</template>

<script setup>
// Home view can be expanded later
</script>

<style scoped>
.home {
  padding: 20px;
  text-align: center;
}
router-link {
  margin: 10px;
  color: #42b983;
}
</style>
