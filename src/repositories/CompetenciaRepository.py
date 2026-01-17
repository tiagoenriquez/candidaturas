from sqlalchemy import func
from src.config.DatabaseConfig import db
from src.models.Competencia import Competencia


class CompetenciaRepository:
    @staticmethod
    def atualizar(competencia: Competencia) -> None:
        competencia = db.session.merge(competencia)
        db.session.commit()

    @staticmethod
    def excluir(competencia: Competencia) -> None:
        db.session.delete(competencia)
        db.session.commit()

    @staticmethod
    def inserir(competencia: Competencia) -> None:
        db.session.add(competencia)
        db.session.commit()

    @staticmethod
    def listar() -> list[Competencia]:
        return Competencia.query.order_by(Competencia.nome.asc()).all()

    @staticmethod
    def listar_por_ocorrencias() -> list[Competencia]:
        competencias = Competencia.query.order_by(Competencia.nome.asc()).all()
        return sorted(competencias, key=lambda c: c.ocorrencias, reverse=True)

    @staticmethod
    def procurar(id: int) -> Competencia | None:
        return Competencia.query.get(id)

    @staticmethod
    def procurar_por_nome(nome: str) -> Competencia | None:
        return Competencia.query.filter_by(nome=nome).first()

    @staticmethod
    def procurar_por_tipo_de_competencia(
        tipo_de_competencia_id: int,
    ) -> Competencia | None:
        return Competencia.query.filter_by(
            tipo_de_competencia_id=tipo_de_competencia_id
        ).first()
