from flask import Blueprint

from src.controllers.CandidaturaController import (
    atualizar,
    cadastrar,
    editar,
    excluir,
    inserir,
    listar,
)


candidatura_blueprint = Blueprint("candidatura", __name__, url_prefix="/candidaturas")

candidatura_blueprint.add_url_rule("/cadastro", view_func=cadastrar, methods=["GET"])
candidatura_blueprint.add_url_rule("/lista", view_func=listar, methods=["GET"])
candidatura_blueprint.add_url_rule("/insercao", view_func=inserir, methods=["POST"])
candidatura_blueprint.add_url_rule(
    "/edicao/<int:id>", view_func=editar, methods=["GET"]
)
candidatura_blueprint.add_url_rule(
    "/atualizacao/<int:id>", view_func=atualizar, methods=["POST"]
)
candidatura_blueprint.add_url_rule(
    "/exclusao/<int:id>", view_func=excluir, methods=["GET"]
)
