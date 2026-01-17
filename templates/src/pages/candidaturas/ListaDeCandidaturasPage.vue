<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import DataAdapter from '@/adapters/DataAdapter'
import apiUrl from '@/connections/ApiConnection'
import type { CandidaturaListada } from '@/models/Candidatura'

const candidaturas = ref<CandidaturaListada[]>([])
const router = useRouter()

async function excluir(id: number) {
  axios
    .delete(`${apiUrl}/candidaturas/${id}`)
    .then((_) => listar())
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

async function listar() {
  axios
    .get(`${apiUrl}/candidaturas/`)
    .then((result) => (candidaturas.value = result.data.candidaturas))
    .catch((erro) => {
      router.push(`/erro/${erro.response.data.erro}`)
    })
}

function editar(id: number) {
  router.push(`/candidaturas/edicao/${id}`)
}

listar()
</script>

<template>
  <h1>Lista de Candidaturas</h1>
  <table>
    <thead>
      <tr>
        <th>Empresa</th>
        <th>Nome</th>
        <th>Data</th>
        <th :colspan="2"></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="candidatura in candidaturas" :key="candidatura.id">
        <td>{{ candidatura.empresa }}</td>
        <td>{{ candidatura.nome }}</td>
        <td>{{ DataAdapter.emFormatoBrasileiro(candidatura.data) }}</td>
        <td>
          <button @click="() => editar(candidatura.id)">Editar</button>
        </td>
        <td>
          <button @click="() => excluir(candidatura.id)">Excluir</button>
        </td>
      </tr>
    </tbody>
  </table>
</template>
