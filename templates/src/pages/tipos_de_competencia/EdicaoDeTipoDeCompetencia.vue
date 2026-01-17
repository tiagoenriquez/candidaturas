<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import apiUrl from '@/connections/ApiConnection'
import type { TipoDeCompetenciaSalvo } from '@/models/TipoDeCompetencia'

let id: number | null = null
const tipoDeCompetencia = ref<TipoDeCompetenciaSalvo>({ nome: '' })
const route = useRoute()
const router = useRouter()

async function procurar() {
  if (route.params.id) {
    id = Number(route.params.id)
    axios
      .get(`${apiUrl}/tipos-de-competencia/${route.params.id}`)
      .then((result) => (tipoDeCompetencia.value = result.data.tipo_de_competencia))
      .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
  }
}

async function salvar() {
  const [method, url] = id
    ? ['put', `${apiUrl}/tipos-de-competencia/${id}`]
    : ['post', `${apiUrl}/tipos-de-competencia/`]
  axios({ method, url, data: tipoDeCompetencia.value })
    .then((_) => router.push('/tipos-de-competencia/lista'))
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

procurar()
</script>

<template>
  <h1>Edição de Tipo de Competência</h1>
  <div class="row">
    <label for="nome">Nome</label>
    <input id="nome" v-model="tipoDeCompetencia.nome" :autofocus="true" />
  </div>
  <button @click="salvar">Salvar</button>
</template>
