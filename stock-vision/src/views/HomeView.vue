<template>
  <section class="relative overflow-hidden py-24 sm:py-32">
    <div class="mx-auto max-w-7xl px-6 lg:px-8">
      <div class="mx-auto max-w-3xl text-center">
        <h1 class="text-5xl sm:text-6xl font-extrabold tracking-tight text-white drop-shadow-lg">
          Smarter Stock Insights with AI Forecasting
        </h1>
        <p class="mt-6 text-lg leading-8 text-gray-300">
          Stock Vision empowers investors with real-time analytics, options sentiment,
          volume trends, investment simulation, and deep-learning forecasts using 
          <strong>LSTM Neural Networks</strong>. Gain the edge with a clean, modern dashboard built for clarity and performance.
        </p>
        <div class="mt-10 flex items-center justify-center gap-x-6">
          <button @click="$emit('navigate', 'dashboard')" class="rounded-md bg-indigo-600 px-6 py-3 text-base font-semibold text-white shadow-sm hover:bg-indigo-500">
            Launch Dashboard
          </button>
          <button @click="$emit('navigate', 'about')" class="text-base font-semibold text-white hover:underline">
            Learn More →
          </button>
        </div>
      </div>

      <div class="mt-20 grid gap-10 sm:grid-cols-2 lg:grid-cols-4 max-w-5xl mx-auto">
        <div v-for="(feature, idx) in features" :key="idx" class="bg-gray-900 border border-gray-800 rounded-xl p-6 text-center hover:border-indigo-500 transition">
          <div class="mx-auto flex h-14 w-14 items-center justify-center rounded-xl bg-indigo-600 text-white mb-4">
             <component :is="feature.icon" class="h-6 w-6" />
          </div>
          <h3 class="text-lg font-semibold text-white">{{ feature.title }}</h3>
          <p class="text-sm text-gray-400 mt-1">{{ feature.desc }}</p>
        </div>
      </div>

      <div class="mt-24">
        <h2 class="text-3xl font-bold text-white text-center mb-10">Created By</h2>
        
        <div class="grid sm:grid-cols-2 lg:grid-cols-5 gap-8 max-w-6xl mx-auto">
           <div v-for="(member, index) in teamMembers" :key="index" class="bg-gray-900 border border-gray-800 rounded-2xl p-6 text-center hover:shadow-xl hover:border-indigo-500 transition">
            <div class="w-32 h-32 mx-auto rounded-full bg-gray-700 mb-4 overflow-hidden border-2 border-gray-600">
               <img :src="member.image" :alt="member.name" class="w-full h-full object-cover" />
            </div>
            <h3 class="text-white font-semibold">{{ member.name }}</h3>
            <p class="text-gray-400 text-sm">{{ member.role }}</p>
          </div>
        </div>
        
         <div class="text-center mt-16">
          <a href="https://github.com/shriyanshi-gaur" class="inline-flex items-center gap-x-3 bg-gray-900 border border-gray-800 px-6 py-3 rounded-xl text-white font-medium hover:border-indigo-500 hover:shadow-xl transition">
             <span>View Project on GitHub</span>
          </a>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { h } from 'vue';

// 1. Import images from assets
import img1 from '../assets/team/member1.jpeg';
import img2 from '../assets/team/member2.jpeg';
import img3 from '../assets/team/member3.jpeg';
import img4 from '../assets/team/member4.jpeg';
import img5 from '../assets/team/member5.jpeg';

// Simple icons for feature cards
const IconAI = () => h('svg', { class: "h-6 w-6", fill: "none", stroke: "currentColor", viewBox: "0 0 24 24" }, [h('circle', { cx:12, cy:12, r:9 }), h('path', { d: "M9 12l2 2 4-4" })]); 

const features = [
  { title: "AI Forecasting", desc: "Predict prices with LSTM Neural Networks.", icon: IconAI },
  { title: "Volume Trends", desc: "Detect high/low interest activity.", icon: IconAI },
  { title: "Options Sentiment", desc: "Open interest-based Put/Call ratio.", icon: IconAI },
  { title: "Combined Forecast Chart", desc: "Overlay predicted vs actual trends.", icon: IconAI },
];

// 2. Create data array for the team
const teamMembers = [
  { name: "Sagar Gupta", role: "Team Leader", image: img1 },
  { name: "Shriyanshi Gaur", role: "Frontend Lead", image: img2 },
  { name: "Riddhi Mishra", role: "AI Engineer", image: img3 },
  { name: "Yashika Srivastava", role: "Data Analyst", image: img4 },
  { name: "Sanchita Saini", role: "UI/UX Designer", image: img5 },
];
</script>