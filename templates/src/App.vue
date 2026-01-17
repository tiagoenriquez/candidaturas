<script setup lang="ts">
import { RouterView } from 'vue-router'
import Menu from './components/Menu.vue'
</script>

<template>
  <Menu />
  <main>
    <RouterView />
  </main>
</template>
