from src.exceptions.CompetenciaException import (
    CompetenciaGrandeException,
    CompetenciaInexistenciaException,
    CompetenciaRepetidaException,
    CompetenciaUtilizadaException,
)
from src.models.Competencia import Competencia
from src.repositories.CandidaturaRepository import CandidaturaRepository
from src.repositories.CompetenciaRepository import CompetenciaRepository as repository


class CompetenciaService:
    @staticmethod
    def atualizar(competencia: Competencia) -> None:
        if len(competencia.nome) > 127:
            raise CompetenciaGrandeException()
        outro = repository.procurar_por_nome(competencia.nome)
        if outro and outro.id != competencia.id:
            raise CompetenciaRepetidaException()
        repository.atualizar(competencia)

    @staticmethod
    def excluir(id: int) -> None:
        competencia = repository.procurar(id)
        if not competencia:
            raise CompetenciaInexistenciaException
        candidatura = CandidaturaRepository.procurar_por_competencia(id)
        if candidatura:
            raise CompetenciaUtilizadaException()
        repository.excluir(competencia)

    @staticmethod
    def inserir(competencia: Competencia) -> None:
        if len(competencia.nome) > 127:
            raise CompetenciaGrandeException()
        existente = repository.procurar_por_nome(competencia.nome)
        if existente:
            raise CompetenciaRepetidaException()
        repository.inserir(competencia)

    @staticmethod
    def procurar(id: int) -> Competencia:
        competencia = repository.procurar(id)
        if not competencia:
            raise CompetenciaInexistenciaException()
        return competencia

    @staticmethod
    def listar() -> list[Competencia]:
        return repository.listar_por_ocorrencias()
