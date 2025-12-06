from flask import Blueprint

from src.controllers.LinguagemDeProgramacaoController import (
    atualizar,
    cadastrar,
    editar,
    excluir,
    inserir,
    listar,
)


linguagem_de_programacao_blueprint = Blueprint(
    "linguagem_de_programacao", __name__, url_prefix="/linguagens-de-programacao"
)

linguagem_de_programacao_blueprint.add_url_rule(
    "/cadastro", view_func=cadastrar, methods=["GET"]
)
linguagem_de_programacao_blueprint.add_url_rule(
    "/lista", view_func=listar, methods=["GET"]
)
linguagem_de_programacao_blueprint.add_url_rule(
    "/insercao", view_func=inserir, methods=["POST"]
)
linguagem_de_programacao_blueprint.add_url_rule(
    "/edicao/<int:id>", view_func=editar, methods=["GET"]
)
linguagem_de_programacao_blueprint.add_url_rule(
    "/atualizacao/<int:id>", view_func=atualizar, methods=["POST"]
)
linguagem_de_programacao_blueprint.add_url_rule(
    "/exclusao/<int:id>", view_func=excluir, methods=["GET"]
)
