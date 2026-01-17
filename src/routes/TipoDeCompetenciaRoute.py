from flask import Blueprint

from src.controllers.TipoDeCompetenciaController import (
    atualizar,
    excluir,
    inserir,
    listar,
    procurar,
)


tipos_de_competencia_blueprint = Blueprint(
    "tipos_de_competencia", __name__, url_prefix="/tipos-de-competencia"
)


tipos_de_competencia_blueprint.add_url_rule("/", view_func=listar, methods=["GET"])
tipos_de_competencia_blueprint.add_url_rule(
    "/<int:id>", view_func=procurar, methods=["GET"]
)
tipos_de_competencia_blueprint.add_url_rule("/", view_func=inserir, methods=["POST"])
tipos_de_competencia_blueprint.add_url_rule(
    "/<int:id>", view_func=atualizar, methods=["PUT"]
)
tipos_de_competencia_blueprint.add_url_rule(
    "/<int:id>", view_func=excluir, methods=["DELETE"]
)
