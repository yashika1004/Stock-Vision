<!-- <template>
  <div class="flex flex-col md:flex-row h-full">
    <Sidebar 
      :all-stocks="allStocks" 
      v-model:selected="selectedStocks" 
      v-model:investment="investmentAmount"
      :is-loading="isLoading"
      @run-analysis="runAnalysis"
    />

    <main class="flex-1 overflow-y-auto p-6 md:p-8">
      <div v-if="!isLoading && Object.keys(analysisResults).length === 0" class="flex h-full items-center justify-center">
        <div class="text-center text-gray-500">
          <h2 class="text-xl font-semibold">Ready to Analyze</h2>
          <p class="mt-1">Select stocks and an investment amount to begin.</p>
        </div>
      </div>

      <div v-if="isLoading && Object.keys(analysisResults).length === 0" class="flex h-full items-center justify-center">
        <div class="text-center text-gray-400">
          <h2 class="text-xl font-semibold">Fetching Data...</h2>
          <p class="mt-1">Please wait while we gather the latest stock information.</p>
        </div>
      </div>

      <div class="space-y-12">
        <StockCard 
          v-for="(result, symbol) in analysisResults" 
          :key="symbol" 
          :symbol="symbol" 
          :result="result"
          :investment-amount="investmentAmount"
        />
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import Sidebar from '../components/dashboard/Sidebar.vue';
import StockCard from '../components/dashboard/StockCard.vue';

// Configuration
const API_BASE_URL = (window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://your-production-api.com";



const allStocks = ref([
  'AAPL','GOOGL','MSFT','COIN','AMZN','MRNA','NVAX','INO','ARM','BNTX','VXRT','NCLH',
  'AZN','TCS','LBPH','AMD','HIMS','FIZZ','CRSP','LPL','PRTA','USCA','USAC','YY','LYFT',
  'LI','NIO','JOBY','SQ'
]);

const selectedStocks = ref([]);
const investmentAmount = ref(1000.0);
const isLoading = ref(false);
const analysisResults = reactive({});

// Utility
const formatRow = (d) => {
  const formatted = {};
  for (const [key, value] of Object.entries(d)) {
    if (value == null) formatted[key] = '—';
    else if (typeof value === 'number') {
      formatted[key] = Number.isInteger(value) && value > 10000
        ? value.toLocaleString('en-US')
        : value.toFixed(2);
    } else formatted[key] = value;
  }
  return formatted;
};

const runAnalysis = async () => {
  isLoading.value = true;

  // Clear unselected
  for (const key of Object.keys(analysisResults)) {
    if (!selectedStocks.value.includes(key)) delete analysisResults[key];
  }

  const fetchPromises = selectedStocks.value.map(symbol => {
      const apiUrl = `${API_BASE_URL}/api/stockdata?ticker=${symbol}&investment=${investmentAmount.value}`;

    return fetch(apiUrl);
  });

  const results = await Promise.allSettled(fetchPromises);

  for (const result of results) {
    if (result.status === "rejected") {
      console.error("Fetch failed", result.reason);
      continue;
    }
    const data = await result.value.json();
    const symbol = data.symbol;

    if (!symbol) continue;

    if (data.error) {
      analysisResults[symbol] = { error: data.error };
      continue;
    }

    const processedAllData = (data.allData || []).map((d) => ({
      Date: d.Date,
      Open: Number(d.Open),
      High: Number(d.High),
      Low: Number(d.Low),
      Close: Number(d.Close),
      "Daily Change": Number(d["Daily Change"] ?? 0),
      Volume: Number(d.Volume ?? 0)
    }));

    const latestData = (data.latestData || []).map(formatRow);

    analysisResults[symbol] = {
      allData: processedAllData,
      latestData,
      simulation: data.simulation,
      volumeAnalysis: data.volumeAnalysis,
      optionsAnalysis: data.optionsAnalysis,
      forecast: data.forecast,
      error: null
    };
  }
  isLoading.value = false;
};
</script> -->

<template>
  <div class="flex flex-col md:flex-row h-full">
    <Sidebar 
      :all-stocks="allStocks" 
      v-model:selected="selectedStocks" 
      v-model:investment="investmentAmount"
      :is-loading="isLoading"
      @run-analysis="runAnalysis"
    />

    <main class="flex-1 overflow-y-auto p-6 md:p-8">
      <div v-if="!isLoading && Object.keys(analysisResults).length === 0" class="flex h-full items-center justify-center">
        <div class="text-center text-gray-500">
          <h2 class="text-xl font-semibold">Ready to Analyze</h2>
          <p class="mt-1">Select stocks and an investment amount to begin.</p>
        </div>
      </div>

      <div v-if="isLoading && Object.keys(analysisResults).length === 0" class="flex h-full items-center justify-center">
        <div class="text-center text-gray-400">
          <h2 class="text-xl font-semibold">Fetching Data...</h2>
          <p class="mt-1">Please wait while we gather the latest stock information.</p>
        </div>
      </div>

      <div class="space-y-12">
        <StockCard 
          v-for="(result, symbol) in analysisResults" 
          :key="symbol" 
          :symbol="symbol" 
          :result="result"
          :investment-amount="investmentAmount"
        />
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import Sidebar from '../components/dashboard/Sidebar.vue';
import StockCard from '../components/dashboard/StockCard.vue';

// Configuration
const API_BASE_URL = (window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://your-production-api.com";

const allStocks = ref([
  'AAPL','GOOGL','MSFT','COIN','AMZN','MRNA','NVAX','INO','ARM','BNTX','VXRT','NCLH',
  'AZN','TCS','LBPH','AMD','HIMS','FIZZ','CRSP','LPL','PRTA','USCA','USAC','YY','LYFT',
  'LI','NIO','JOBY','SQ'
]);

const selectedStocks = ref([]);
const investmentAmount = ref(1000.0);
const isLoading = ref(false);
const analysisResults = reactive({});

// Utility
const formatRow = (d) => {
  const formatted = {};
  for (const [key, value] of Object.entries(d)) {
    if (value == null) formatted[key] = '—';
    else if (typeof value === 'number') {
      formatted[key] = Number.isInteger(value) && value > 10000
        ? value.toLocaleString('en-US')
        : value.toFixed(2);
    } else formatted[key] = value;
  }
  return formatted;
};

const runAnalysis = async () => {
  isLoading.value = true;

  // Clear unselected
  for (const key of Object.keys(analysisResults)) {
    if (!selectedStocks.value.includes(key)) delete analysisResults[key];
  }

  const fetchPromises = selectedStocks.value.map(symbol => {
    // --- FIX: Changed endpoint to /api/analyze ---
    const apiUrl = `${API_BASE_URL}/api/analyze?ticker=${symbol}&investment=${investmentAmount.value}`;
    return fetch(apiUrl);
  });

  const results = await Promise.allSettled(fetchPromises);

  for (const result of results) {
    if (result.status === "rejected") {
      console.error("Fetch failed", result.reason);
      continue;
    }
    const data = await result.value.json();
    const symbol = data.symbol;

    if (!symbol) continue;

    if (data.error) {
      analysisResults[symbol] = { error: data.error };
      continue;
    }

    const processedAllData = (data.allData || []).map((d) => ({
      Date: d.Date,
      Open: Number(d.Open),
      High: Number(d.High),
      Low: Number(d.Low),
      Close: Number(d.Close),
      "Daily Change": Number(d["Daily Change"] ?? 0),
      Volume: Number(d.Volume ?? 0)
    }));

    const latestData = (data.latestData || []).map(formatRow);

    analysisResults[symbol] = {
      allData: processedAllData,
      latestData,
      simulation: data.simulation,
      volumeAnalysis: data.volumeAnalysis,
      optionsAnalysis: data.optionsAnalysis,
      forecast: data.forecast,
      error: null
    };
  }
  isLoading.value = false;
};
</script>