from src.connections.DatabaseConnection import db
from src.models.Empresa import Empresa


class EmpresaRepository:
    @staticmethod
    def atualizar(empresa: Empresa) -> Empresa:
        empresa = db.session.merge(empresa)
        db.session.commit()
        return empresa

    @staticmethod
    def excluir(id: int) -> None:
        db.session.delete(EmpresaRepository.procurar(id))
        db.session.commit()

    @staticmethod
    def inserir(empresa: Empresa) -> Empresa:
        db.session.add(empresa)
        db.session.commit()
        return empresa

    @staticmethod
    def listar() -> list[Empresa]:
        return Empresa.query.order_by(Empresa.nome.asc()).all()

    @staticmethod
    def procurar(id: int) -> Empresa:
        empresa = Empresa.query.get(id)
        if not empresa:
            raise Exception("Empresa não encontrada")
        return empresa
