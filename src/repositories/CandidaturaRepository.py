from src.connections.DatabaseConnection import db
from src.models.Candidatura import Candidatura


class CandidaturaRepository:
    @staticmethod
    def atualizar(candidatura: Candidatura) -> Candidatura:
        candidatura = db.session.merge(candidatura)
        db.session.commit()
        return candidatura

    @staticmethod
    def excluir(id: int) -> None:
        db.session.delete(CandidaturaRepository.procurar(id))
        db.session.commit()

    @staticmethod
    def inserir(candidatura: Candidatura) -> Candidatura:
        db.session.add(candidatura)
        db.session.commit()
        return candidatura

    @staticmethod
    def listar() -> list[Candidatura]:
        return Candidatura.query.order_by(Candidatura.data.desc()).all()

    @staticmethod
    def procurar(id: int) -> Candidatura:
        candidatura = Candidatura.query.get(id)
        if not candidatura:
            raise Exception("Candidatura não encontrada")
        return candidatura
