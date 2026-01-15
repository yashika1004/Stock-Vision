<template>
  <section class="py-24 sm:py-32">
    <div class="mx-auto max-w-7xl px-6 lg:px-8">
      <div class="mx-auto max-w-3xl text-center mb-16">
        <h2 class="text-base font-semibold leading-7 text-indigo-400 uppercase tracking-wide">About Stock Vision</h2>
        <p class="mt-2 text-4xl font-bold tracking-tight text-white sm:text-5xl">AI-Driven Market Insights for Modern Investors</p>
        <p class="mt-6 text-lg leading-8 text-gray-300">
          Stock Vision combines real-time data, volume analytics, options sentiment, 
          and machine learning forecasts to help investors make smarter, faster, and 
          more informed trading decisions — all inside a beautifully engineered dashboard.
        </p>
      </div>

      <div class="grid gap-10 sm:grid-cols-2 lg:grid-cols-3">
        <div v-for="(item, i) in aboutItems" :key="i" class="bg-gray-900 border border-gray-800 rounded-2xl p-8 shadow-lg hover:shadow-2xl hover:border-indigo-500 transition">
          <div class="flex items-center justify-center h-12 w-12 rounded-xl bg-indigo-600 text-white mb-4">
            <svg class="h-6 w-6" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" d="M13.5 10.5H21A7.5 7.5 0 0013.5 3v7.5z" />
              <path stroke-linecap="round" stroke-linejoin="round" d="M3.75 3v11.25A2.25 2.25 0 006 16.5h12a2.25 2.25 0 002.25-2.25V3" />
            </svg>
          </div>
          <h3 class="text-xl font-semibold text-white mb-2">{{ item.title }}</h3>
          <p class="text-gray-300 text-sm">{{ item.desc }}</p>
        </div>
      </div>Predict
    </div>
  </section>
</template>

<script setup>
const aboutItems = [
  { 
    title: "Investment Simulation", 
    desc: "Instantly see how a past investment would have performed based on real historical price data and automated profit-loss calculations." 
  },
  { 
    title: "Volume Trend Analysis", 
    desc: "Track market participation with automatic comparison between current volume and 50-day averages to spot early momentum shifts." 
  },
  { 
    title: "Options Sentiment (OI PCR)", 
    desc: "Evaluate market expectations with Open Interest–based Put/Call ratios, revealing bullish or bearish sentiment among options traders." 
  },
  { 
    title: "AI Forecasting (LSTM)", 
    desc: " price trends using advanced LSTM (Long Short-Term Memory) neural networks capable of learning complex sequential patterns from historical data." 
  },
  { 
    title: "Actual vs Forecast Chart", 
    desc: "Instantly compare real closing prices with machine-generated predictions using a combined overlay chart powered by Plotly." 
  },
  { 
    title: "Multi-Stock Dashboard", 
    desc: "Analyze multiple stocks at once with dynamic charts, tables, sentiment data, and performance analysis — all in one place." 
  },
];
</script>