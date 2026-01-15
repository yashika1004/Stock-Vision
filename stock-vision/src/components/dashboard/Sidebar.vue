<template>
  <aside class="w-full md:w-80 lg:w-96 bg-gray-950 p-6 shadow-xl flex-shrink-0 overflow-y-auto">
    <header class="mb-8">
      <h1 class="text-3xl font-bold text-white">💹 Dashboard</h1>
      <p class="text-gray-400 text-sm mt-1">Select stocks to analyze</p>
    </header>

    <div class="mb-6">
      <label class="block text-sm font-medium text-gray-300 mb-2">Select Stocks:</label>
      <div class="max-h-64 overflow-y-auto rounded-lg border border-gray-700 bg-gray-900 p-3 space-y-2">
        <div v-for="stock in allStocks" :key="stock" class="flex items-center">
          <input 
            type="checkbox" 
            :id="stock" 
            :value="stock" 
            :checked="selected.includes(stock)"
            @change="updateSelection(stock, $event.target.checked)"
            class="h-4 w-4 rounded border-gray-600 bg-gray-800 text-indigo-500" 
          />
          <label :for="stock" class="ml-3 text-sm text-gray-200">{{ stock }}</label>
        </div>
      </div>
    </div>

    <div class="mb-6">
      <label for="investment" class="block text-sm font-medium text-gray-300 mb-2">Investment Amount ($):</label>
      <input 
        type="number" 
        id="investment" 
        :value="investment"
        @input="$emit('update:investment', parseFloat($event.target.value))"
        min="0.01" step="0.01" 
        class="w-full rounded-md border-gray-700 bg-gray-800 text-white shadow-sm focus:border-indigo-500 focus:ring-indigo-500" 
        placeholder="e.g., 1000" 
      />
    </div>

    <button 
      @click="$emit('run-analysis')" 
      :disabled="isLoading || selected.length === 0" 
      class="w-full flex items-center justify-center rounded-md bg-indigo-600 px-4 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-indigo-500 disabled:opacity-50">
      <svg v-if="isLoading" class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
      </svg>
      {{ isLoading ? 'Analyzing...' : 'Run Analysis' }}
    </button>
  </aside>
</template>

<script setup>
const props = defineProps(['allStocks', 'selected', 'investment', 'isLoading']);
const emit = defineEmits(['update:selected', 'update:investment', 'run-analysis']);

const updateSelection = (stock, isChecked) => {
  const newSelection = [...props.selected];
  if (isChecked) {
    newSelection.push(stock);
  } else {
    const index = newSelection.indexOf(stock);
    if (index > -1) newSelection.splice(index, 1);
  }
  emit('update:selected', newSelection);
};
</script>