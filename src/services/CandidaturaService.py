from src.exceptions.CandidaturaException import (
    CandidaturaInexistenteException,
    NomeGrandeDeEmpresaException,
    NomeGrandeException,
)
from src.models.Candidatura import Candidatura
from src.repositories.CandidaturaRepository import CandidaturaRepository as repository


class CandidaturaService:
    @staticmethod
    def atualizar(candidatura: Candidatura) -> None:
        if len(candidatura.empresa) > 127:
            raise NomeGrandeDeEmpresaException()
        if len(candidatura.nome) > 127:
            raise NomeGrandeException()
        repository.atualizar(candidatura)

    @staticmethod
    def excluir(id: int) -> None:
        candidatura = repository.procurar(id)
        if not candidatura:
            raise CandidaturaInexistenteException
        repository.excluir(candidatura)

    @staticmethod
    def inserir(candidatura: Candidatura) -> int:
        if len(candidatura.empresa) > 127:
            raise NomeGrandeDeEmpresaException()
        if len(candidatura.nome) > 127:
            raise NomeGrandeException()
        return repository.inserir(candidatura)

    @staticmethod
    def procurar(id: int) -> Candidatura:
        candidatura = repository.procurar(id)
        if not candidatura:
            raise CandidaturaInexistenteException()
        return candidatura

    @staticmethod
    def listar() -> list[Candidatura]:
        return repository.listar()
