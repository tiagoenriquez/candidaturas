from sqlalchemy import func
from src.config.DatabaseConfig import db
from src.models.Candidatura import Candidatura
from src.models.Competencia import Competencia


class CandidaturaRepository:
    @staticmethod
    def atualizar(candidatura: Candidatura) -> None:
        candidatura = db.session.merge(candidatura)
        db.session.commit()

    @staticmethod
    def excluir(candidatura: Candidatura) -> None:
        db.session.delete(candidatura)
        db.session.commit()

    @staticmethod
    def inserir(candidatura: Candidatura) -> int:
        db.session.add(candidatura)
        db.session.commit()
        return candidatura.id

    @staticmethod
    def listar() -> list[Candidatura]:
        return Candidatura.query.order_by(Candidatura.data.desc()).all()

    @staticmethod
    def procurar(id: int) -> Candidatura | None:
        return Candidatura.query.get(id)

    @staticmethod
    def procurar_por_competencia(competencia_id: int) -> Candidatura | None:
        return Candidatura.query.filter(
            Candidatura.competencias.any(Competencia.id == competencia_id)
        ).first()
