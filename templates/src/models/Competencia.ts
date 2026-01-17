import type { TipoDeCompetenciaListado } from './TipoDeCompetencia'

export interface CompetenciaListada extends CompetenciaSalva {
  id: number
  tipo_de_competencia: TipoDeCompetenciaListado
  ocorrencias: number
}

export interface CompetenciaSalva {
  nome: string
  tipo_de_competencia_id: number
}
