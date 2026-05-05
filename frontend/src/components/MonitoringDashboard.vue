<template>
  <div class="dashboard">
    <h2>Solar Power Monitoring Dashboard</h2>
    <div class="metrics">
      <div class="metric">
        <label>Power Output (kW)</label>
        <span>{{ powerOutput }} kW</span>
      </div>
      <div class="metric">
        <label>Temperature (°C)</label>
        <span>{{ temperature }} °C</span>
      </div>
      <div class="metric">
        <label>Voltage (V)</label>
        <span>{{ voltage }} V</span>
      </div>
    </div>
    <canvas id="chart" width="400" height="200"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useStore } from 'vuex'
import Chart from 'chart.js/auto'

const store = useStore()
const powerOutput = ref(0)
const temperature = ref(0)
const voltage = ref(0)
const chartInstance = ref(null)

const fetchData = async () => {
  try {
    const response = await fetch('http://localhost:5000/api/system_status')
    const data = await response.json()
    store.dispatch('updateSystemStatus', data)
  } catch (err) {
    console.error('Error fetching system status:', err)
  }
}

watch(
  () => store.getters.systemStatus,
  (newVal) => {
    powerOutput.value = newVal.powerOutput
    temperature.value = newVal.temperature
    voltage.value = newVal.voltage
    updateChart()
  },
  { deep: true }
)

const updateChart = () => {
  if (!chartInstance.value) return
  chartInstance.value.data.datasets[0].data.push(powerOutput.value)
  if (chartInstance.value.data.datasets[0].data.length > 20) {
    chartInstance.value.data.datasets[0].data.shift()
  }
  chartInstance.value.update()
}

onMounted(() => {
  fetchData()
  setInterval(fetchData, 5000)
  const ctx = document.getElementById('chart').getContext('2d')
  chartInstance.value = new Chart(ctx, {
    type: 'line',
    data: {
      labels: [],
      datasets: [
        {
          label: 'Power Output (kW)',
          data: [],
          borderColor: 'rgb(75, 192, 192)',
          tension: 0.1
        }
      ]
    },
    options: {
      responsive: true,
      scales: {
        y: {
          beginAtZero: true
        }
      }
    }
  })
})

</script>

<style scoped>
.dashboard {
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
.metrics {
  display: flex;
  justify-content: space-around;
  margin-bottom: 20px;
}
.metric {
  text-align: center;
}
label {
  display: block;
  font-weight: bold;
}
</style>
