export interface CandidaturaListada extends CandidaturaSalva {
  id: number
}

export interface CandidaturaSalva {
  empresa: string
  nome: string
  data: string
}
