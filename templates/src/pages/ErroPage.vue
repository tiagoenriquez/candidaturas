<script setup lang="ts">
import { useRoute } from 'vue-router'

const route = useRoute()
</script>

<template>
  <h1>Erro: {{ route.params.erro }}</h1>
</template>
