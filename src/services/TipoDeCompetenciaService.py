from src.exceptions.TipoDeCompetenciaException import (
    TipoDeCompetenciaGrandeException,
    TipoDeCompetenciaInexistenteException,
    TipoDeCompetenciaRepetidoException,
    TipoDeCompetenciaUtilizadaException,
)
from src.models.TipoDeCompetencia import TipoDeCompetencia
from src.repositories.CompetenciaRepository import CompetenciaRepository
from src.repositories.TipoDeCompetenciaRepository import (
    TipoDeCompetenciaRepository as repository,
)


class TipoDeCompetenciaService:
    @staticmethod
    def atualizar(tipo_de_competencia: TipoDeCompetencia) -> None:
        if len(tipo_de_competencia.nome) > 127:
            raise TipoDeCompetenciaGrandeException()
        outro = repository.procurar_por_nome(tipo_de_competencia.nome)
        if outro and outro.id != tipo_de_competencia.id:
            raise TipoDeCompetenciaRepetidoException()
        repository.atualizar(tipo_de_competencia)

    @staticmethod
    def excluir(id: int) -> None:
        tipo_de_competencia = repository.procurar(id)
        if not tipo_de_competencia:
            raise TipoDeCompetenciaInexistenteException
        competencia = CompetenciaRepository.procurar_por_tipo_de_competencia(id)
        if competencia:
            raise TipoDeCompetenciaUtilizadaException()
        repository.excluir(tipo_de_competencia)

    @staticmethod
    def inserir(tipo_de_competencia: TipoDeCompetencia) -> None:
        if len(tipo_de_competencia.nome) > 127:
            raise TipoDeCompetenciaGrandeException()
        existente = repository.procurar_por_nome(tipo_de_competencia.nome)
        if existente:
            raise TipoDeCompetenciaRepetidoException()
        repository.inserir(tipo_de_competencia)

    @staticmethod
    def procurar(id: int) -> TipoDeCompetencia:
        tipo_de_competencia = repository.procurar(id)
        if not tipo_de_competencia:
            raise TipoDeCompetenciaInexistenteException()
        return tipo_de_competencia

    @staticmethod
    def listar() -> list[TipoDeCompetencia]:
        return repository.listar()
