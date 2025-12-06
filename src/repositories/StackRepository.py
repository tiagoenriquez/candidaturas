from src.connections.DatabaseConnection import db
from src.models.Stack import Stack


class StackRepository:
    @staticmethod
    def atualizar(stack: Stack) -> Stack:
        stack = db.session.merge(stack)
        db.session.commit()
        return stack

    @staticmethod
    def excluir(id: int) -> None:
        db.session.delete(StackRepository.procurar(id))
        db.session.commit()

    @staticmethod
    def inserir(stack: Stack) -> Stack:
        db.session.add(stack)
        db.session.commit()
        return stack

    @staticmethod
    def listar() -> list[Stack]:
        return Stack.query.order_by(Stack.framework.asc()).all()

    @staticmethod
    def procurar(id: int) -> Stack:
        stack = Stack.query.get(id)
        if not stack:
            raise Exception("Stack não encontrada")
        return stack
