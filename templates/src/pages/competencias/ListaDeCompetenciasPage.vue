<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import apiUrl from '@/connections/ApiConnection'
import type { CompetenciaListada } from '@/models/Competencia'

const competencias = ref<CompetenciaListada[]>([])
const router = useRouter()

async function excluir(id: number) {
  axios
    .delete(`${apiUrl}/competencias/${id}`)
    .then((_) => listar())
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

async function listar() {
  axios
    .get(`${apiUrl}/competencias/`)
    .then((result) => (competencias.value = result.data.competencias))
    .catch((erro) => {
      router.push(`/erro/${erro.response.data.erro}`)
    })
}

function editar(id: number) {
  router.push(`/competencias/edicao/${id}`)
}

listar()
</script>

<template>
  <h1>Lista de Competências</h1>
  <table>
    <thead>
      <tr>
        <th>Nome</th>
        <th>Tipo</th>
        <th>Ocorrências</th>
        <th :colspan="2"></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="competencia in competencias" :key="competencia.id">
        <td>{{ competencia.nome }}</td>
        <td>{{ competencia.tipo_de_competencia.nome }}</td>
        <td>{{ competencia.ocorrencias }}</td>
        <td>
          <button @click="() => editar(competencia.id)">Editar</button>
        </td>
        <td>
          <button @click="() => excluir(competencia.id)">Excluir</button>
        </td>
      </tr>
    </tbody>
  </table>
</template>
