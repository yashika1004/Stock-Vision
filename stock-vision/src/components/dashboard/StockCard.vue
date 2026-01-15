<!-- <template>
  <section class="bg-gray-950 rounded-xl shadow-lg p-6 border border-gray-800">
    <h2 class="text-3xl font-bold text-white mb-6 flex items-center">
      <span class="w-10 h-10 bg-indigo-600 rounded-full flex items-center justify-center text-lg font-bold mr-3">{{ symbol[0] }}</span>
      {{ symbol }} Stock Summary
    </h2>

    <div v-if="result.error" class="bg-red-900 border border-red-700 text-red-100 p-4 rounded-lg">
      <p class="font-bold">Error loading data for {{ symbol }}:</p>
      <p>{{ result.error }}</p>
    </div>

    <div v-else>
      <div class="mb-8">
        <h3 class="text-xl font-semibold text-white mb-4">Investment Simulation (1 Year)</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div class="bg-gray-800 p-4 rounded-lg">
            <div class="text-sm font-medium text-gray-400">Initial Investment</div>
            <div class="text-2xl font-semibold text-white">${{ investmentAmount.toLocaleString('en-US', { minimumFractionDigits: 2 }) }}</div>
          </div>
          <div class="bg-gray-800 p-4 rounded-lg">
            <div class="text-sm font-medium text-gray-400">Final Value</div>
            <div class="text-2xl font-semibold text-white">${{ formatMoney(result.simulation.finalValue) }}</div>
          </div>
          <div :class="[result.simulation.isProfit ? 'bg-green-800' : 'bg-red-800', 'p-4 rounded-lg']">
            <div class="text-sm font-medium text-gray-200">Result</div>
            <div class="text-2xl font-semibold text-white">{{ result.simulation.message }}</div>
          </div>
        </div>
      </div>

      <div class="mb-8" v-if="result.volumeAnalysis">
        <h3 class="text-xl font-semibold text-white mb-4">Volume Trend Analysis</h3>
        <div class="bg-gray-800 p-4 rounded-lg">
          <div class="text-sm font-medium text-gray-400 mb-1">{{ result.volumeAnalysis.trend }}</div>
          <div class="text-lg font-semibold" :class="[result.volumeAnalysis.trend === 'High Interest' ? 'text-green-400' : (result.volumeAnalysis.trend === 'Low Interest' ? 'text-red-400' : 'text-gray-200')]">
            {{ result.volumeAnalysis.message }}
          </div>
        </div>
      </div>

      <div class="mb-8" v-if="result.optionsAnalysis">
        <h3 class="text-xl font-semibold text-white mb-4">Options Sentiment <span v-if="result.optionsAnalysis.expirationDate" class="text-sm text-gray-400">(Nearest Expiry: {{ result.optionsAnalysis.expirationDate }})</span></h3>
        <div v-if="result.optionsAnalysis.error" class="bg-yellow-800 border border-yellow-600 text-yellow-100 p-4 rounded-lg">
          <p class="font-bold">No Options Data:</p>
          <p>{{ result.optionsAnalysis.error }}</p>
        </div>
        <div v-else class="bg-gray-800 p-4 rounded-lg">
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
            <div class="bg-gray-900 p-3 rounded-lg text-center">
              <div class="text-sm font-medium text-gray-400">Total Call OI</div>
              <div class="text-2xl font-semibold text-green-400">{{ numberWithCommas(result.optionsAnalysis.totalCallOI) }}</div>
            </div>
            <div class="bg-gray-900 p-3 rounded-lg text-center">
              <div class="text-sm font-medium text-gray-400">Total Put OI</div>
              <div class="text-2xl font-semibold text-red-400">{{ numberWithCommas(result.optionsAnalysis.totalPutOI) }}</div>
            </div>
            <div class="bg-gray-900 p-3 rounded-lg text-center">
              <div class="text-sm font-medium text-gray-400">OI Put/Call Ratio</div>
              <div class="text-2xl font-semibold text-white">{{ result.optionsAnalysis.putCallRatio }}</div>
            </div>
          </div>
          <div class="text-lg font-semibold" :class="[result.optionsAnalysis.sentiment === 'Bullish Sentiment' ? 'text-green-400' : (result.optionsAnalysis.sentiment === 'Bearish Sentiment' ? 'text-red-400' : 'text-gray-200')]">
            {{ result.optionsAnalysis.sentiment }}
          </div>
          <p class="text-gray-300 mt-1">{{ result.optionsAnalysis.message }}</p>
        </div>
      </div>

      <div>
        <h3 class="text-xl font-semibold text-white mb-4">Actual vs 7-Day Forecast</h3>
        <div ref="combinedChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 my-8">
        <div>
          <h3 class="text-xl font-semibold text-white mb-4">Candlestick Chart</h3>
          <div ref="candlestickChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
        </div>
        <div>
          <h3 class="text-xl font-semibold text-white mb-4">Daily Profit/Loss (%)</h3>
          <div ref="profitLossChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
        </div>
        <div class="lg:col-span-2">
          <h3 class="text-xl font-semibold text-white mb-4">Trading Volume</h3>
          <div class="flex items-center mb-2 text-gray-400 text-sm">
            <div class="w-3 h-3 bg-green-500 rounded-sm mr-2"></div><span class="mr-4">Above Avg Volume</span>
            <div class="w-3 h-3 bg-red-500 rounded-sm mr-2"></div><span>Below Avg Volume</span>
          </div>
          <div ref="volumeChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
        </div>
      </div>

      <div v-if="result.latestData && result.latestData.length > 0">
        <h3 class="text-xl font-semibold text-white mb-4">Latest Stock Data (Last 5 Days)</h3>
        <div class="overflow-x-auto rounded-lg border border-gray-700">
          <table class="min-w-full divide-y divide-gray-700">
            <thead class="bg-gray-800">
              <tr>
                <th v-for="header in tableHeaders" :key="header" class="py-3.5 px-3 text-left text-sm font-semibold text-gray-200">{{ header }}</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-gray-800 bg-gray-900">
              <tr v-for="(row, index) in result.latestData" :key="index">
                <td v-for="(value, colIndex) in Object.values(row)" :key="colIndex" class="whitespace-nowrap px-3 py-4 text-sm text-gray-300">
                  {{ value }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue';
// Assuming Plotly is loaded globally via CDN index.html, otherwise import Plotly from 'plotly.js-dist-min'

const props = defineProps(['symbol', 'result', 'investmentAmount']);

// Refs for DOM elements
const combinedChart = ref(null);
const candlestickChart = ref(null);
const profitLossChart = ref(null);
const volumeChart = ref(null);

const tableHeaders = computed(() => {
  return props.result.latestData && props.result.latestData.length > 0 
    ? Object.keys(props.result.latestData[0]) 
    : [];
});

// Formatters
const numberWithCommas = (n) => (n == null || isNaN(n)) ? '—' : n.toLocaleString('en-US');
const formatMoney = (n) => (n == null || isNaN(n)) ? '—' : Number(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });

// Plotly Config
const plotlyConfig = { responsive: true, displayModeBar: false };
const plotlyLayout = (title) => ({
  title: { text: title, font: { color: "#e5e7eb" } },
  paper_bgcolor: "rgba(0,0,0,0)",
  plot_bgcolor: "#1f2937",
  xaxis: { title: "Date", gridcolor: "#374151", color: "#9ca3af" },
  yaxis: { title: "", gridcolor: "#374151", color: "#9ca3af" },
  legend: { font: { color: "#e5e7eb" } }
});

const plotCharts = () => {
  if (!props.result || props.result.error) return;
  const data = props.result.allData;
  
  // Combined
  if (combinedChart.value) {
    const actualDates = data.map(d => d.Date);
    const actualPrices = data.map(d => d.Close);
    const forecast = props.result.forecast;
    const lastDate = new Date(actualDates[actualDates.length - 1]);
    const forecastDateObj = new Date(lastDate);
    forecastDateObj.setDate(forecastDateObj.getDate() + forecast.days);
    
    const actualTrace = { x: actualDates, y: actualPrices, mode: "lines", name: "Actual Price", line: { width: 2, color: '#4f46e5' } };
    const forecastTrace = {
      x: [forecastDateObj.toISOString().slice(0, 10)],
      y: [forecast.predictedPrice],
      mode: "markers",
      name: `7-Day Forecast (${forecast.predictedPrice.toFixed(2)})`,
      marker: { color: '#facc15', size: 12, symbol: 'star', line: { color: '#000', width: 1 } }
    };
    Plotly.newPlot(combinedChart.value, [actualTrace, forecastTrace], { ...plotlyLayout(`Actual vs Forecast - ${props.symbol}`), yaxis: { ...plotlyLayout().yaxis, title: "Price" } }, plotlyConfig);
  }

  // Candlestick
  if (candlestickChart.value) {
    Plotly.newPlot(candlestickChart.value, [{
      x: data.map(d => d.Date),
      open: data.map(d => d.Open),
      high: data.map(d => d.High),
      low: data.map(d => d.Low),
      close: data.map(d => d.Close),
      type: "candlestick"
    }], { ...plotlyLayout(`Candlestick - ${props.symbol}`), yaxis: { ...plotlyLayout().yaxis, title: "Price" } }, plotlyConfig);
  }

  // Profit/Loss
  if (profitLossChart.value) {
    Plotly.newPlot(profitLossChart.value, [{
      x: data.map(d => d.Date),
      y: data.map(d => d["Daily Change"]),
      mode: "lines",
      type: "scatter"
    }], { ...plotlyLayout(`Daily Profit/Loss - ${props.symbol}`), yaxis: { ...plotlyLayout().yaxis, title: "% Change" } }, plotlyConfig);
  }

  // Volume
  if (volumeChart.value) {
    const volumes = data.map(d => d.Volume);
    const avg = volumes.reduce((a, b) => a + b, 0) / volumes.length;
    Plotly.newPlot(volumeChart.value, [{
      x: data.map(d => d.Date),
      y: volumes,
      type: "bar",
      marker: { color: volumes.map(v => (v > avg ? "#10b981" : "#f87171")) }
    }], { ...plotlyLayout(`Volume - ${props.symbol}`), yaxis: { ...plotlyLayout().yaxis, title: "Shares Traded" } }, plotlyConfig);
  }
};

onMounted(plotCharts);
watch(() => props.result, plotCharts, { deep: true });
</script> -->
<template>
  <section class="bg-gray-950 rounded-xl shadow-lg p-6 border border-gray-800">
    <h2 class="text-3xl font-bold text-white mb-6 flex items-center">
      <span class="w-10 h-10 bg-indigo-600 rounded-full flex items-center justify-center text-lg font-bold mr-3">{{ symbol[0] }}</span>
      {{ symbol }} Stock Summary
    </h2>

    <div v-if="result.error" class="bg-red-900 border border-red-700 text-red-100 p-4 rounded-lg">
      <p class="font-bold">Error loading data for {{ symbol }}:</p>
      <p>{{ result.error }}</p>
    </div>

    <div v-else>

      <div class="mb-8">
        <h3 class="text-xl font-semibold text-white mb-4">Investment Simulation (1 Year)</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div class="bg-gray-800 p-4 rounded-lg">
            <div class="text-sm font-medium text-gray-400">Initial Investment</div>
            <div class="text-2xl font-semibold text-white">${{ investmentAmount.toLocaleString('en-US', { minimumFractionDigits: 2 }) }}</div>
          </div>

          <div class="bg-gray-800 p-4 rounded-lg">
            <div class="text-sm font-medium text-gray-400">Final Value</div>
            <div class="text-2xl font-semibold text-white">${{ formatMoney(result.simulation.finalValue) }}</div>
          </div>

          <div :class="[result.simulation.isProfit ? 'bg-green-800' : 'bg-red-800', 'p-4 rounded-lg']">
            <div class="text-sm font-medium text-gray-200">Result</div>
            <div class="text-2xl font-semibold text-white">{{ result.simulation.message }}</div>
          </div>
        </div>
      </div>

      <div class="mb-8" v-if="result.volumeAnalysis">
        <h3 class="text-xl font-semibold text-white mb-4">Volume Trend Analysis</h3>
        <div class="bg-gray-800 p-4 rounded-lg">
          <div class="text-sm font-medium text-gray-400 mb-1">{{ result.volumeAnalysis.trend }}</div>

          <div
            class="text-lg font-semibold"
            :class="{
              'text-green-400': result.volumeAnalysis.trend === 'High Interest',
              'text-red-400': result.volumeAnalysis.trend === 'Low Interest',
              'text-gray-200': true
            }"
          >
            {{ result.volumeAnalysis.message }}
          </div>
        </div>
      </div>

      <div class="mb-8" v-if="result.optionsAnalysis">
        <h3 class="text-xl font-semibold text-white mb-4">
          Options Sentiment
          <span v-if="result.optionsAnalysis.expirationDate" class="text-sm text-gray-400">
            (Nearest Expiry: {{ result.optionsAnalysis.expirationDate }})
          </span>
        </h3>

        <div v-if="result.optionsAnalysis.error" class="bg-yellow-800 border border-yellow-600 text-yellow-100 p-4 rounded-lg">
          <p class="font-bold">No Options Data:</p>
          <p>{{ result.optionsAnalysis.error }}</p>
        </div>

        <div v-else class="bg-gray-800 p-4 rounded-lg">
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
            <div class="bg-gray-900 p-3 rounded-lg text-center">
              <div class="text-sm font-medium text-gray-400">Total Call OI</div>
              <div class="text-2xl font-semibold text-green-400">{{ numberWithCommas(result.optionsAnalysis.totalCallOI) }}</div>
            </div>

            <div class="bg-gray-900 p-3 rounded-lg text-center">
              <div class="text-sm font-medium text-gray-400">Total Put OI</div>
              <div class="text-2xl font-semibold text-red-400">{{ numberWithCommas(result.optionsAnalysis.totalPutOI) }}</div>
            </div>

            <div class="bg-gray-900 p-3 rounded-lg text-center">
              <div class="text-sm font-medium text-gray-400">Put/Call Ratio</div>
              <div class="text-2xl font-semibold text-white">{{ result.optionsAnalysis.putCallRatio }}</div>
            </div>
          </div>

          <div
            class="text-lg font-semibold"
            :class="{
              'text-green-400': result.optionsAnalysis.sentiment === 'Bullish Sentiment',
              'text-red-400': result.optionsAnalysis.sentiment === 'Bearish Sentiment',
              'text-gray-200': true
            }"
          >
            {{ result.optionsAnalysis.sentiment }}
          </div>

          <p class="text-gray-300 mt-1">{{ result.optionsAnalysis.message }}</p>
        </div>
      </div>

      <div>
        <h3 class="text-xl font-semibold text-white mb-4">Actual vs 7-Day Forecast</h3>
        <div ref="combinedChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 my-8">
        <div>
          <h3 class="text-xl font-semibold text-white mb-4">Candlestick Chart</h3>
          <div ref="candlestickChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
        </div>

        <div>
          <h3 class="text-xl font-semibold text-white mb-4">Daily Profit/Loss (%)</h3>
          <div ref="profitLossChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
        </div>

        <div class="lg:col-span-2">
          <h3 class="text-xl font-semibold text-white mb-4">Trading Volume</h3>
          <div class="flex items-center mb-2 text-gray-400 text-sm">
            <div class="w-3 h-3 bg-green-500 rounded-sm mr-2"></div><span class="mr-4">Above Avg Volume</span>
            <div class="w-3 h-3 bg-red-500 rounded-sm mr-2"></div><span>Below Avg Volume</span>
          </div>
          <div ref="volumeChart" class="w-full h-96 bg-gray-900 rounded-lg p-2"></div>
        </div>
      </div>

      <div v-if="result.latestData && result.latestData.length > 0">
        <h3 class="text-xl font-semibold text-white mb-4">Latest Stock Data (Last 5 Days)</h3>

        <div class="overflow-x-auto rounded-lg border border-gray-700">
          <table class="min-w-full divide-y divide-gray-700">
            <thead class="bg-gray-800">
              <tr>
                <th
                  v-for="header in tableHeaders"
                  :key="header"
                  class="py-3.5 px-3 text-left text-sm font-semibold text-gray-200"
                >
                  {{ header }}
                </th>
              </tr>
            </thead>

            <tbody class="divide-y divide-gray-800 bg-gray-900">
              <tr v-for="(row, index) in result.latestData" :key="index">
                <td
                  v-for="(value, colIndex) in Object.values(row)"
                  :key="colIndex"
                  class="whitespace-nowrap px-3 py-4 text-sm text-gray-300"
                >
                  {{ value }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

    </div>
  </section>
</template>

<script setup>
import { ref, watch, onMounted, computed } from "vue";

// Props
const props = defineProps(["symbol", "result", "investmentAmount"]);

// DOM Refs
const combinedChart = ref(null);
const candlestickChart = ref(null);
const profitLossChart = ref(null);
const volumeChart = ref(null);

// Formatting utils
const numberWithCommas = (n) =>
  n == null || isNaN(n) ? "—" : n.toLocaleString("en-US");

const formatMoney = (n) =>
  n == null || isNaN(n)
    ? "—"
    : Number(n).toLocaleString("en-US", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
      });

// Table Headers
const tableHeaders = computed(() => {
  return props.result.latestData?.length > 0
    ? Object.keys(props.result.latestData[0])
    : [];
});

// Plotly base config
const plotlyConfig = { responsive: true, displayModeBar: false };

const baseLayout = (title) => ({
  title: { text: title, font: { color: "#e5e7eb" } },
  paper_bgcolor: "rgba(0,0,0,0)",
  plot_bgcolor: "#1f2937",
  xaxis: { color: "#9ca3af", gridcolor: "#374151" },
  yaxis: { color: "#9ca3af", gridcolor: "#374151" },
  legend: { font: { color: "#e5e7eb" } },
});

// 📊 Build Actual + Forecast chart
const plotActualForecast = () => {
  if (!combinedChart.value) return;

  const actualData = props.result.allData;
  const forecast = props.result.forecast;

  if (!actualData || !forecast) return;

  const actualDates = actualData.map((d) => d.Date);
  const actualClose = actualData.map((d) => d.Close);

  // Build forecast dates (7 days ahead)
  const forecastDates = [];
  const start = new Date(actualDates[actualDates.length - 1]);

  for (let i = 1; i <= forecast.days; i++) {
    const d = new Date(start);
    d.setDate(d.getDate() + i);
    forecastDates.push(d.toISOString().slice(0, 10));
  }

  // Actual Line
  const actualTrace = {
    x: actualDates,
    y: actualClose,
    mode: "lines",
    name: "Actual Price",
    line: { width: 2, color: "#6366f1" }, // indigo
  };

  // Forecast Line
  // --- FIX: Using forecast.plotPoints from new API ---
  const forecastTrace = {
    x: forecastDates,
    y: forecast.plotPoints, 
    mode: "lines+markers",
    name: "Forecast",
    line: { width: 2, dash: "dash", color: "#facc15" }, // yellow
    marker: { size: 6 },
  };

  Plotly.newPlot(
    combinedChart.value,
    [actualTrace, forecastTrace],
    {
      ...baseLayout(`Actual vs 7-Day Forecast - ${props.symbol}`),
      yaxis: { title: "Price" },
    },
    plotlyConfig
  );
};

// 📊 Candlestick Chart
const plotCandlestick = () => {
  if (!candlestickChart.value) return;

  const d = props.result.allData;

  Plotly.newPlot(
    candlestickChart.value,
    [
      {
        type: "candlestick",
        x: d.map((v) => v.Date),
        open: d.map((v) => v.Open),
        high: d.map((v) => v.High),
        low: d.map((v) => v.Low),
        close: d.map((v) => v.Close),
      },
    ],
    { ...baseLayout(`Candlestick - ${props.symbol}`), yaxis: { title: "Price" } },
    plotlyConfig
  );
};

// 📊 Daily Profit/Loss
const plotProfitLoss = () => {
  if (!profitLossChart.value) return;

  const d = props.result.allData;

  Plotly.newPlot(
    profitLossChart.value,
    [
      {
        x: d.map((v) => v.Date),
        y: d.map((v) => v["Daily Change"]),
        type: "scatter",
        mode: "lines",
      },
    ],
    { ...baseLayout(`Daily Profit/Loss - ${props.symbol}`), yaxis: { title: "% Change" } },
    plotlyConfig
  );
};

// 📊 Volume Bar Chart
const plotVolume = () => {
  if (!volumeChart.value) return;

  const d = props.result.allData;
  const volumes = d.map((v) => v.Volume);
  const avg = volumes.reduce((a, b) => a + b) / volumes.length;

  Plotly.newPlot(
    volumeChart.value,
    [
      {
        x: d.map((v) => v.Date),
        y: volumes,
        type: "bar",
        marker: {
          color: volumes.map((v) => (v > avg ? "#10b981" : "#f87171")),
        },
      },
    ],
    { ...baseLayout(`Volume - ${props.symbol}`), yaxis: { title: "Shares" } },
    plotlyConfig
  );
};

// 🔁 Master Plot Renderer
const plotAll = () => {
  if (!props.result || props.result.error) return;

  plotActualForecast();
  plotCandlestick();
  plotProfitLoss();
  plotVolume();
};

onMounted(plotAll);
watch(() => props.result, plotAll, { deep: true });
</script>