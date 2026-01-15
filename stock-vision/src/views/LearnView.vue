<template>
  <section class="py-24 sm:py-32 relative overflow-hidden">
    <div class="absolute top-0 left-0 w-96 h-96 bg-indigo-700 opacity-20 rounded-full filter blur-3xl animate-pulse"></div>
    <div class="absolute bottom-0 right-0 w-96 h-96 bg-purple-700 opacity-20 rounded-full filter blur-3xl animate-pulse delay-1500"></div>

    <div class="relative mx-auto max-w-6xl px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-20 opacity-0 animate-fadeIn">
        <p class="mt-2 text-4xl font-bold tracking-tight text-white sm:text-5xl">
          Understand Stock Vision — In Simple Terms
        </p>
        <p class="mt-6 text-lg leading-8 text-gray-300">
          Instead of overwhelming you with technical jargon, Stock Vision breaks down the
          entire stock analysis process into clear, visual explanations.
        </p>
      </div>

      <div class="relative border-l border-gray-700 ml-6 space-y-16">
        <div v-for="(step, idx) in steps" :key="idx" class="relative flex items-start opacity-0 animate-slideUp" :class="`delay-${idx * 200}`">
          <div class="absolute -left-3 mt-1 w-6 h-6 rounded-full bg-indigo-500 shadow-lg"></div>
          <div class="ml-10">
            <h3 class="text-2xl font-semibold text-white">{{ step.title }}</h3>
            <p class="text-gray-400 mt-2 max-w-xl">{{ step.desc }}</p>
          </div>
        </div>
      </div>

      <div class="mt-32 opacity-0 animate-fadeInSlow text-center">
        <h3 class="text-4xl font-bold text-white mb-8">Why You Can Trust Stock Vision</h3>
        <div class="max-w-3xl mx-auto space-y-6 text-gray-300 text-lg">
          <p v-for="trust in trustPoints" :key="trust" class="flex items-center justify-center gap-3">
            <svg class="h-6 w-6 text-green-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M5 13l4 4L19 7" stroke-linecap="round" stroke-linejoin="round"/></svg>
            {{ trust }}
          </p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
const steps = [
  { title: "1. We Collect Real Market Data", desc: "Stock Vision pulls live stock charts, volume data, and options data directly from Yahoo Finance — ensuring accuracy and transparency." },
  { title: "2. Data is Cleaned & Simplified", desc: "We transform complex financial numbers into meaningful visuals — candlestick charts, volume trends, and daily performance insights." },
  { title: "3. Our AI Model Predicts Future Movement", desc: "Using LSTM (Long Short-Term Memory), an advanced neural network, we analyze sequential patterns in price history to forecast trends." },
  { title: "4. You Get Actionable Insights", desc: "Whether the volume is unusually high or options are bearish, the system highlights what matters — instantly." },
  { title: "5. Everything Is Explained in Plain English", desc: "No financial background required. Our explanations are written simply, so anyone can understand the market signals." },
];

const trustPoints = [
  "Data comes directly from reliable market sources — not user guesses.",
  "No ads, no tracking, no selling of your information.",
  "Transparent forecasting — you see how AI makes predictions.",
  "Built for beginners and professionals — no bias, no agenda."
];
</script>

<style scoped>
.animate-fadeIn { animation: fadeIn 1s ease-out forwards; }
.animate-fadeInSlow { animation: fadeIn 2s ease-out forwards; }
.animate-slideUp { animation: slideUp 1s ease-out forwards; }

/* Helper classes for delays handled dynamically or via specific classes */
.delay-0 { animation-delay: 0ms; }
.delay-200 { animation-delay: 200ms; }
.delay-400 { animation-delay: 400ms; }
.delay-600 { animation-delay: 600ms; }
.delay-800 { animation-delay: 800ms; }

@keyframes fadeIn {
  0% { opacity: 0; transform: translateY(20px); }
  100% { opacity: 1; transform: translateY(0); }
}
@keyframes slideUp {
  0% { opacity: 0; transform: translateY(40px); }
  100% { opacity: 1; transform: translateY(0); }
}
</style>