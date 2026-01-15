<!-- <template>
  <section class="py-12 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto h-full overflow-y-auto">
    <div class="mb-10 text-center">
      <h2 class="text-3xl font-bold text-white">Market Pulse & News</h2>
      <p class="text-gray-400 mt-2">Real-time updates with AI-powered sentiment analysis.</p>
    </div>

    <div v-if="loading" class="flex justify-center py-20">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-500"></div>
    </div>

    <div v-else-if="error" class="text-center text-red-400 py-10 bg-gray-900 rounded-xl border border-red-900">
      {{ error }}
    </div>

    <div v-else class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
      <article 
        v-for="news in newsList" 
        :key="news.uuid" 
        class="bg-gray-900 border border-gray-800 rounded-xl overflow-hidden hover:border-indigo-500 transition flex flex-col"
      >
        <div v-if="news.thumbnail" class="h-48 w-full overflow-hidden bg-gray-800">
          <img :src="news.thumbnail" alt="News" class="w-full h-full object-cover opacity-80 hover:opacity-100 transition" />
        </div>
        <div v-else class="h-48 w-full bg-gray-800 flex items-center justify-center text-gray-600">
          <svg class="w-12 h-12" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 20H5a2 2 0 01-2-2V6a2 2 0 012-2h10a2 2 0 012 2v1m2 13a2 2 0 01-2-2V7m2 13a2 2 0 002-2V9a2 2 0 00-2-2h-2m-4-3H9M7 16h6M7 8h6v4H7V8z"></path></svg>
        </div>

        <div class="p-6 flex-1 flex flex-col">
          <div class="flex justify-between items-start mb-3">
            <span class="text-xs font-medium text-indigo-400 uppercase tracking-wider">{{ news.publisher }}</span>
            
            <span 
              class="px-2 py-1 rounded text-xs font-bold"
              :class="{
                'bg-green-900 text-green-300': news.sentiment === 'Positive',
                'bg-red-900 text-red-300': news.sentiment === 'Negative',
                'bg-gray-700 text-gray-300': news.sentiment === 'Neutral'
              }"
            >
              {{ news.sentiment }}
            </span>
          </div>

          <h3 class="text-lg font-semibold text-white mb-3 leading-snug">{{ news.title }}</h3>
          
          <div class="mt-auto pt-4 flex justify-between items-center border-t border-gray-800">
             <span class="text-xs text-gray-500">AI Score: {{ news.score }}</span>
             <a :href="news.link" target="_blank" class="text-sm font-medium text-indigo-400 hover:text-indigo-300">Read More →</a>
          </div>
        </div>
      </article>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue';

// Use environment variable if set, otherwise default to localhost
const API_BASE_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:5000";

const newsList = ref([]);
const loading = ref(true);
const error = ref(null);

const fetchNews = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/news`);
    if (!response.ok) throw new Error("Failed to load news");
    const data = await response.json();
    newsList.value = data;
  } catch (err) {
    error.value = "Could not fetch market updates. Is the backend running?";
    console.error(err);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchNews();
});
</script> -->


<template>
  <div class="w-full h-full overflow-y-auto custom-scrollbar bg-gray-900">
    
    <section class="py-12 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
      
      <div class="mb-10 text-center">
        <h2 class="text-3xl font-bold text-white">Market Pulse & News</h2>
        <p class="text-gray-400 mt-2">Real-time updates with AI-powered sentiment analysis.</p>
      </div>

      <div v-if="loading" class="flex justify-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-500"></div>
      </div>

      <div v-else-if="error" class="text-center text-red-400 py-10 bg-gray-900 rounded-xl border border-red-900">
        {{ error }}
      </div>

      <div v-else class="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        <article 
          v-for="news in newsList" 
          :key="news.uuid" 
          class="bg-gray-950 border border-gray-800 rounded-xl overflow-hidden hover:border-indigo-500 transition flex flex-col shadow-lg"
        >
          <div v-if="news.image" class="h-48 w-full overflow-hidden bg-gray-800 relative group">
            <img 
              :src="news.image" 
              alt="News" 
              class="w-full h-full object-cover opacity-90 group-hover:opacity-100 group-hover:scale-105 transition duration-500" 
              @error="$event.target.style.display='none'"
            />
          </div>
          <div v-else class="h-48 w-full bg-gray-800 flex items-center justify-center text-gray-600">
            <svg class="w-12 h-12" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 20H5a2 2 0 01-2-2V6a2 2 0 012-2h10a2 2 0 012 2v1m2 13a2 2 0 01-2-2V7m2 13a2 2 0 002-2V9a2 2 0 00-2-2h-2m-4-3H9M7 16h6M7 8h6v4H7V8z"></path></svg>
          </div>

          <div class="p-6 flex-1 flex flex-col">
            <div class="flex justify-between items-start mb-3">
              <span class="text-xs font-medium text-indigo-400 uppercase tracking-wider">{{ news.publisher }}</span>
              
              <span 
                class="px-2 py-1 rounded text-xs font-bold"
                :class="{
                  'bg-green-900 text-green-300': news.sentiment === 'Positive',
                  'bg-red-900 text-red-300': news.sentiment === 'Negative',
                  'bg-gray-800 text-gray-400': news.sentiment === 'Neutral'
                }"
              >
                {{ news.sentiment }}
              </span>
            </div>

            <h3 class="text-lg font-semibold text-white mb-3 leading-snug hover:text-indigo-400 transition">
              <a :href="news.link" target="_blank">{{ news.title }}</a>
            </h3>
            
            <div class="mt-auto pt-4 flex justify-between items-center border-t border-gray-800">
               <span class="text-xs text-gray-500">AI Score: {{ news.score?.toFixed(2) || 0 }}</span>
               <a :href="news.link" target="_blank" class="text-sm font-medium text-indigo-400 hover:text-indigo-300 flex items-center">
                 Read More 
                 <svg class="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3"></path></svg>
               </a>
            </div>
          </div>
        </article>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';

// Use environment variable if set, otherwise default to localhost
const API_BASE_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:5000";

const newsList = ref([]);
const loading = ref(true);
const error = ref(null);

const fetchNews = async () => {
  try {
    // Add timestamp to prevent caching
    const response = await fetch(`${API_BASE_URL}/api/news?t=${new Date().getTime()}`);
    if (!response.ok) throw new Error("Failed to load news");
    const data = await response.json();
    newsList.value = data;
  } catch (err) {
    error.value = "Could not fetch market updates. Is the backend running?";
    console.error(err);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchNews();
});
</script>

<style scoped>
/* Custom Scrollbar for Dark Mode */
.custom-scrollbar::-webkit-scrollbar {
  width: 8px;
}

.custom-scrollbar::-webkit-scrollbar-track {
  background: #111827; /* gray-900 */
}

.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: #374151; /* gray-700 */
  border-radius: 4px;
  border: 2px solid #111827;
}

.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background-color: #4f46e5; /* indigo-600 */
}
</style>