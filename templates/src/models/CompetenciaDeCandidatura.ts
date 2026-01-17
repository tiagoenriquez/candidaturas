import type { CompetenciaListada } from './Competencia'

export interface CompetenciaDeCandidaturaSalva {
  candidatura_id: number
  competencia_id: number
}

export interface CompetenciaDeCandidaturaListada extends CompetenciaDeCandidaturaSalva {
  id: number
  competencia: CompetenciaListada
}
