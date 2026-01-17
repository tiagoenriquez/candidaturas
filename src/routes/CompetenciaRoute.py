from flask import Blueprint

from src.controllers.CompetenciaController import (
    atualizar,
    excluir,
    inserir,
    listar,
    procurar,
)


competencia_blueprint = Blueprint("competencias", __name__, url_prefix="/competencias")


competencia_blueprint.add_url_rule("/", view_func=listar, methods=["GET"])
competencia_blueprint.add_url_rule("/<int:id>", view_func=procurar, methods=["GET"])
competencia_blueprint.add_url_rule("/", view_func=inserir, methods=["POST"])
competencia_blueprint.add_url_rule("/<int:id>", view_func=atualizar, methods=["PUT"])
competencia_blueprint.add_url_rule("/<int:id>", view_func=excluir, methods=["DELETE"])
