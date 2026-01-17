import { createRouter, createWebHistory } from 'vue-router'
import EdicaoDeCandidaturaPage from '@/pages/candidaturas/EdicaoDeCandidaturaPage.vue'
import EdicaoDeCompetenciaPage from '@/pages/competencias/EdicaoDeCompetenciaPage.vue'
import EdicaoDeTipoDeCompetencia from '@/pages/tipos_de_competencia/EdicaoDeTipoDeCompetencia.vue'
import ErroPage from '@/pages/ErroPage.vue'
import ListaDeCandidaturasPage from '@/pages/candidaturas/ListaDeCandidaturasPage.vue'
import ListaDeCompetenciasPage from '@/pages/competencias/ListaDeCompetenciasPage.vue'
import ListaDeTiposDeCompetencia from '@/pages/tipos_de_competencia/ListaDeTiposDeCompetencia.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      redirect: '/candidaturas/lista',
    },
    {
      path: '/candidaturas',
      children: [
        {
          path: 'cadastro',
          name: 'cadastro-de-candidatura',
          component: EdicaoDeCandidaturaPage,
        },
        {
          path: 'edicao/:id',
          name: 'edicao-de-candidatura',
          component: EdicaoDeCandidaturaPage,
        },
        {
          path: 'lista',
          name: 'lista-de-candidaturas',
          component: ListaDeCandidaturasPage,
        },
      ],
    },
    {
      path: '/competencias',
      children: [
        {
          path: 'cadastro',
          name: 'cadastro-de-competencia',
          component: EdicaoDeCompetenciaPage,
        },
        {
          path: 'edicao/:id',
          name: 'edicao-de-competencia',
          component: EdicaoDeCompetenciaPage,
        },
        {
          path: 'lista',
          name: 'lista-de-competencias',
          component: ListaDeCompetenciasPage,
        },
      ],
    },
    {
      path: '/erro/:erro',
      name: 'erro',
      component: ErroPage,
    },
    {
      path: '/tipos-de-competencia',
      children: [
        {
          path: 'cadastro',
          name: 'cadastro-de-tipo-de-competencia',
          component: EdicaoDeTipoDeCompetencia,
        },
        {
          path: 'edicao/:id',
          name: 'edicao-de-tipo-de-competencia',
          component: EdicaoDeTipoDeCompetencia,
        },
        {
          path: 'lista',
          name: 'lista-de-tipos-de-competencia',
          component: ListaDeTiposDeCompetencia,
        },
      ],
    },
  ],
})

export default router
