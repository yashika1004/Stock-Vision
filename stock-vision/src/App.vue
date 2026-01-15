<template>
  <div class="h-full flex flex-col bg-gray-900 text-gray-200 font-sans antialiased">
    <NavBar :current-page="currentPage" @navigate="navigateTo" />

    <div class="flex-1 overflow-y-auto">
      <HomeView v-if="currentPage === 'home'" @navigate="navigateTo" />
      <AboutView v-if="currentPage === 'about'" />
      <LearnView v-if="currentPage === 'learn'" />
      <NewsView v-if="currentPage === 'news'" />
      <DashboardView v-if="currentPage === 'dashboard'" />
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import NavBar from './components/NavBar.vue';
import HomeView from './views/HomeView.vue';
import AboutView from './views/AboutView.vue';
import LearnView from './views/LearnView.vue';
import DashboardView from './views/DashboardView.vue';
import NewsView from './views/NewsView.vue';

const currentPage = ref('home');

const navigateTo = (page) => {
  currentPage.value = page;
};
</script>

<style>
/* Global Scrollbar Styles */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #2d3748; }
::-webkit-scrollbar-thumb { background: #4a5568; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #718096; }
html, body, #app { height: 100%; margin: 0; }
</style>