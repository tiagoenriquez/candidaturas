from src.connections.DatabaseConnection import db
from src.models.LinguagemDeProgramacao import LinguagemDeProgramacao


class LinguagemDeProgramacaoRepository:
    @staticmethod
    def atualizar(
        linguagem_de_programacao: LinguagemDeProgramacao,
    ) -> LinguagemDeProgramacao:
        linguagem_de_programacao = db.session.merge(linguagem_de_programacao)
        db.session.commit()
        return linguagem_de_programacao

    @staticmethod
    def excluir(id: int) -> None:
        db.session.delete(LinguagemDeProgramacaoRepository.procurar(id))
        db.session.commit()

    @staticmethod
    def inserir(
        linguagem_de_programacao: LinguagemDeProgramacao,
    ) -> LinguagemDeProgramacao:
        db.session.add(linguagem_de_programacao)
        db.session.commit()
        return linguagem_de_programacao

    @staticmethod
    def listar() -> list[LinguagemDeProgramacao]:
        return LinguagemDeProgramacao.query.order_by(
            LinguagemDeProgramacao.nome.asc()
        ).all()

    @staticmethod
    def procurar(id: int) -> LinguagemDeProgramacao:
        linguagem_de_programacao = LinguagemDeProgramacao.query.get(id)
        if not linguagem_de_programacao:
            raise Exception("Linguagem de programação não encontrada")
        return linguagem_de_programacao
