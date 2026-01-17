<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import apiUrl from '@/connections/ApiConnection'
import type { TipoDeCompetenciaListado } from '@/models/TipoDeCompetencia'

const tiposDeCompetencia = ref<TipoDeCompetenciaListado[]>([])
const router = useRouter()

async function excluir(id: number) {
  axios
    .delete(`${apiUrl}/tipos-de-competencia/${id}`)
    .then((_) => listar())
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

async function listar() {
  axios
    .get(`${apiUrl}/tipos-de-competencia/`)
    .then((result) => (tiposDeCompetencia.value = result.data.tipos_de_competencia))
    .catch((erro) => {
      router.push(`/erro/${erro.response.data.erro}`)
    })
}

function editar(id: number) {
  router.push(`/tipos-de-competencia/edicao/${id}`)
}

listar()
</script>

<template>
  <h1>Lista de Tipos de Competência</h1>
  <table>
    <thead>
      <tr>
        <th>Nome</th>
        <th :colspan="2"></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="tipoDeCompetencia in tiposDeCompetencia" :key="tipoDeCompetencia.id">
        <td>{{ tipoDeCompetencia.nome }}</td>
        <td>
          <button @click="() => editar(tipoDeCompetencia.id)">Editar</button>
        </td>
        <td>
          <button @click="() => excluir(tipoDeCompetencia.id)">Excluir</button>
        </td>
      </tr>
    </tbody>
  </table>
</template>
