<template>
  <div class="control-panel">
    <h2>Control Panel</h2>
    <div class="setting">
      <label for="mode">Inverter Mode</label>
      <select id="mode" v-model="inverterMode" @change="updateMode">
        <option value="auto">Auto</option>
        <option value="manual">Manual</option>
      </option>
    </select>
    </div>
    <div class="setting">
      <label for="maxPower">Max Power (kW)</label>
      <input type="number" id="maxPower" v-model.number="maxPower" @change="updateMaxPower" min="0" />
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useStore } from 'vuex'

const store = useStore()
const inverterMode = ref(store.getters.controlSettings.inverterMode)
const maxPower = ref(store.getters.controlSettings.maxPower)

const updateMode = () => {
  store.dispatch('updateControlSettings', { inverterMode: inverterMode.value })
}

const updateMaxPower = () => {
  store.dispatch('updateControlSettings', { maxPower: maxPower.value })
}

// Optional: send changes to backend
const sendSettings = async () => {
  try {
    await fetch('http://localhost:5000/api/control_settings', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ inverterMode: inverterMode.value, maxPower: maxPower.value })
    })
  } catch (err) {
    console.error('Error sending settings:', err)
  }
}

watch(inverterMode, sendSettings)
watch(maxPower, sendSettings)

</script>

<style scoped>
.control-panel {
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
.setting {
  margin-bottom: 15px;
}
label {
  display: block;
  font-weight: bold;
  margin-bottom: 5px;
}
input, select {
  width: 100%;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
}
</style>
