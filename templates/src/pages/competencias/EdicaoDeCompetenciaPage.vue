<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import apiUrl from '@/connections/ApiConnection'
import type { CompetenciaSalva } from '@/models/Competencia'
import type { TipoDeCompetenciaListado } from '@/models/TipoDeCompetencia'

let id: number | null = null
const competencia = ref<CompetenciaSalva>({ nome: '', tipo_de_competencia_id: 0 })
const tipoDeCompetencia = ref<TipoDeCompetenciaListado | null>(null)
const tiposDeCompetencia = ref<TipoDeCompetenciaListado[]>([])
const route = useRoute()
const router = useRouter()

async function listarTiposDeCompetencia() {
  axios
    .get(`${apiUrl}/tipos-de-competencia/`)
    .then((result) => (tiposDeCompetencia.value = result.data.tipos_de_competencia))
    .catch((erro) => {
      router.push(`/erro/${erro.response.data.erro}`)
    })
}

async function procurar() {
  if (route.params.id) {
    id = Number(route.params.id)
    axios
      .get(`${apiUrl}/competencias/${route.params.id}`)
      .then((result) => {
        competencia.value = {
          nome: result.data.competencia.nome,
          tipo_de_competencia_id: result.data.competencia.tipo_de_competencia_id,
        }
        tipoDeCompetencia.value = result.data.tipo_de_competencia
      })
      .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
  }
}

async function salvar() {
  const [method, url] = id
    ? ['put', `${apiUrl}/competencias/${id}`]
    : ['post', `${apiUrl}/competencias/`]
  axios({ method, url, data: competencia.value })
    .then((_) => router.push('/competencias/lista'))
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

listarTiposDeCompetencia()
procurar()
</script>

<template>
  <h1>Edição de Tipo de Competência</h1>
  <div class="row">
    <label for="nome">Nome</label>
    <input id="nome" v-model="competencia.nome" :autofocus="true" />
  </div>
  <div class="row">
    <label for="tipo">Tipo</label>
    <select id="tipo" v-model="competencia.tipo_de_competencia_id">
      <option v-if="tipoDeCompetencia" :value="competencia.tipo_de_competencia_id">
        {{ tipoDeCompetencia.nome }}
      </option>
      <option
        v-for="tipoDeCompetencia in tiposDeCompetencia"
        :key="tipoDeCompetencia.id"
        :value="tipoDeCompetencia.id"
      >
        {{ tipoDeCompetencia.nome }}
      </option>
    </select>
  </div>
  <button @click="salvar">Salvar</button>
</template>
