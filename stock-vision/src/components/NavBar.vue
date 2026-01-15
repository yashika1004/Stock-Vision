<template>
  <nav class="bg-gray-950 border-b border-gray-800 shadow-lg flex-shrink-0">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-16">
        <div class="flex items-center">
          <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-8 h-8 mr-3 text-indigo-400" aria-hidden="true">
            <path stroke-linecap="round" stroke-linejoin="round" d="M2.25 18 9 11.25l4.306 4.306a11.95 11.95 0 0 1 5.814-5.518l2.74-1.22m0 0-5.94-2.281m5.94 2.28-2.281 5.941" />
          </svg>
          <span class="text-2xl font-bold text-white">Stock Vision</span>
        </div>
        <div class="hidden sm:flex sm:space-x-4">
          <button @click="$emit('navigate', 'home')" :class="navLinkClass('home')">Home</button>
          <button @click="$emit('navigate', 'dashboard')" :class="navLinkClass('dashboard')">Dashboard</button>
          <button @click="$emit('navigate', 'about')" :class="navLinkClass('about')">About</button>
          <button @click="$emit('navigate', 'news')" :class="navLinkClass('news')">News</button>
        </div>
        <div class="sm:hidden flex items-center space-x-2">
          <button @click="$emit('navigate', 'home')" :class="navLinkClass('home')">Home</button>
        </div>
        <button @click="$emit('navigate', 'learn')" :class="navLinkClass('learn')">Learn</button>
      </div>

    </div>
  </nav>
</template>

<script setup>
const props = defineProps(['currentPage']);
const emit = defineEmits(['navigate']);

const navLinkClass = (page) => {
  const base = 'text-base font-medium rounded-md px-3 py-2 transition-colors duration-200';
  return props.currentPage === page
    ? `${base} bg-indigo-600 text-white`
    : `${base} text-gray-300 hover:bg-gray-800 hover:text-white`;
};
</script>