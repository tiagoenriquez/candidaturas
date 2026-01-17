from src.config.DatabaseConfig import db
from src.models.TipoDeCompetencia import TipoDeCompetencia


class TipoDeCompetenciaRepository:
    @staticmethod
    def atualizar(tipo_de_competencia: TipoDeCompetencia) -> None:
        tipo_de_competencia = db.session.merge(tipo_de_competencia)
        db.session.commit()

    @staticmethod
    def excluir(tipo_de_competencia: TipoDeCompetencia) -> None:
        db.session.delete(tipo_de_competencia)
        db.session.commit()

    @staticmethod
    def inserir(tipo_de_competencia: TipoDeCompetencia) -> None:
        db.session.add(tipo_de_competencia)
        db.session.commit()

    @staticmethod
    def listar() -> list[TipoDeCompetencia]:
        return TipoDeCompetencia.query.order_by(TipoDeCompetencia.nome.asc()).all()

    @staticmethod
    def procurar(id: int) -> TipoDeCompetencia | None:
        return TipoDeCompetencia.query.get(id)

    @staticmethod
    def procurar_por_nome(nome: str) -> TipoDeCompetencia | None:
        return TipoDeCompetencia.query.filter_by(nome=nome).first()
