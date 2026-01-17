from src.config.DatabaseConfig import db
from src.models.CompetenciaDeCandidatura import CompetenciaDeCandidatura


class CompetenciaDeCandidaturaRepository:
    @staticmethod
    def excluir(competencia_de_candidatura: CompetenciaDeCandidatura) -> None:
        db.session.delete(competencia_de_candidatura)
        db.session.commit()

    @staticmethod
    def inserir(competencia_de_candidatura: CompetenciaDeCandidatura) -> None:
        db.session.add(competencia_de_candidatura)
        db.session.commit()

    @staticmethod
    def listar(candidatura_id: int) -> list[CompetenciaDeCandidatura]:
        return CompetenciaDeCandidatura.query.filter_by(
            candidatura_id=candidatura_id
        ).all()

    @staticmethod
    def procurar(id: int) -> CompetenciaDeCandidatura | None:
        return CompetenciaDeCandidatura.query.get(id)
