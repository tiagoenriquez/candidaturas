<script setup lang="ts">
import axios from 'axios'
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import DataAdapter from '@/adapters/DataAdapter'
import apiUrl from '@/connections/ApiConnection'
import type { CandidaturaSalva } from '@/models/Candidatura'
import type { CompetenciaListada } from '@/models/Competencia'
import type { CompetenciaDeCandidaturaListada } from '@/models/CompetenciaDeCandidatura'

let id: number | null = null
const candidatura = ref<CandidaturaSalva>({
  data: DataAdapter.hojeParaString(),
  empresa: '',
  nome: '',
})
const competencias = ref<CompetenciaListada[]>([])
const competenciasDeCandidatura = ref<CompetenciaDeCandidaturaListada[]>([])
const route = useRoute()
const router = useRouter()

async function excluirCompetenciasDeCandidatura(id: number) {
  axios
    .delete(`${apiUrl}/competencias-de-candidaturas/${id}`)
    .then((_) => listarCompetenciasDaCandidatura())
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

async function inserirCompetenciaDeCandidatura(competencia_id: number) {
  if (route.params.id) {
    const competenciaDeCandidatura = { candidatura_id: route.params.id, competencia_id }
    axios
      .post(`${apiUrl}/competencias-de-candidaturas/`, competenciaDeCandidatura)
      .then((_) => listarCompetenciasDaCandidatura())
      .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
  }
}

async function listarCompetencias() {
  if (route.params.id) {
    axios
      .get(`${apiUrl}/competencias/`)
      .then((result) => (competencias.value = result.data.competencias))
      .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
  }
}

async function listarCompetenciasDaCandidatura() {
  if (route.params.id) {
    axios
      .get(`${apiUrl}/competencias-de-candidaturas/${route.params.id}`)
      .then((result) => (competenciasDeCandidatura.value = result.data.competencias_de_candidatura))
      .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
  }
}

async function procurar() {
  if (route.params.id) {
    id = Number(route.params.id)
    axios
      .get(`${apiUrl}/candidaturas/${route.params.id}`)
      .then(
        (result) =>
          (candidatura.value = {
            data: result.data.candidatura.data,
            empresa: result.data.candidatura.empresa,
            nome: result.data.candidatura.nome,
          }),
      )
      .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
  }
}

async function salvar() {
  const [method, url] = id
    ? ['put', `${apiUrl}/candidaturas/${id}`]
    : ['post', `${apiUrl}/candidaturas/`]
  axios({ method, url, data: candidatura.value })
    .then((_) => router.push('/candidaturas/lista'))
    .catch((erro) => router.push(`/erro/${erro.response.data.erro}`))
}

listarCompetencias()
listarCompetenciasDaCandidatura()
procurar()
</script>

<template>
  <h1>Edição de Candidatura</h1>
  <div class="row">
    <label for="empresa">Empresa</label>
    <input id="empresa" v-model="candidatura.empresa" :autofocus="true" />
  </div>
  <div class="row">
    <label for="nome">Nome</label>
    <input id="nome" v-model="candidatura.nome" />
  </div>
  <div class="row">
    <label for="date">Date</label>
    <input type="date" id="data" v-model="candidatura.data" />
  </div>
  <div v-if="route.params.id" class="row">
    <label for="competencia">Adicione uma competência</label>
    <select id="competencia">
      <option
        v-for="competencia in competencias"
        :key="competencia.id"
        :value="competencia.id"
        @click="() => inserirCompetenciaDeCandidatura(competencia.id)"
      >
        {{ competencia.nome }}
      </option>
    </select>
  </div>
  <table v-if="competenciasDeCandidatura.length">
    <thead>
      <tr>
        <th>Competências</th>
        <th></th>
      </tr>
    </thead>
    <tbody>
      <tr
        v-for="competenciaDeCandidatura in competenciasDeCandidatura"
        :key="competenciaDeCandidatura.id"
      >
        <td>{{ competenciaDeCandidatura.competencia.nome }}</td>
        <td>
          <button @click="() => excluirCompetenciasDeCandidatura(competenciaDeCandidatura.id)">
            Excluir
          </button>
        </td>
      </tr>
    </tbody>
  </table>
  <button @click="salvar">Salvar</button>
</template>
