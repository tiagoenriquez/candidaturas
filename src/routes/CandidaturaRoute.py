from flask import Blueprint

from src.controllers.CandidaturaController import (
    atualizar,
    excluir,
    inserir,
    listar,
    procurar,
)


candidatura_blueprint = Blueprint("candidaturas", __name__, url_prefix="/candidaturas")


candidatura_blueprint.add_url_rule("/", view_func=listar, methods=["GET"])
candidatura_blueprint.add_url_rule("/<int:id>", view_func=procurar, methods=["GET"])
candidatura_blueprint.add_url_rule("/", view_func=inserir, methods=["POST"])
candidatura_blueprint.add_url_rule("/<int:id>", view_func=atualizar, methods=["PUT"])
candidatura_blueprint.add_url_rule("/<int:id>", view_func=excluir, methods=["DELETE"])
