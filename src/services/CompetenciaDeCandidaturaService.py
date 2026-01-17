from src.exceptions.CompetenciaDeCandidaturaException import (
    CompetenciaDeCandidaturaInexistenteException,
)
from src.models.CompetenciaDeCandidatura import CompetenciaDeCandidatura
from src.repositories.CompetenciaDeCandidaturaRepository import (
    CompetenciaDeCandidaturaRepository as repository,
)


class CompetenciaDeCandidaturaService:
    @staticmethod
    def excluir(id: int) -> None:
        competencia_de_candidatura = repository.procurar(id)
        if not competencia_de_candidatura:
            raise CompetenciaDeCandidaturaInexistenteException()
        repository.excluir(competencia_de_candidatura)

    @staticmethod
    def inserir(competencia_de_candidatura: CompetenciaDeCandidatura) -> None:
        return repository.inserir(competencia_de_candidatura)

    @staticmethod
    def listar(candidatura_id: int) -> list[CompetenciaDeCandidatura]:
        return repository.listar(candidatura_id)
