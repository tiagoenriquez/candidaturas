from flask import Blueprint

from src.controllers.CompetenciaDeCandidaturaController import (
    excluir,
    inserir,
    listar,
)


competencia_de_candidatura_blueprint = Blueprint(
    "competencias_de_candidaturas", __name__, url_prefix="/competencias-de-candidaturas"
)


competencia_de_candidatura_blueprint.add_url_rule(
    "/<int:candidatura_id>", view_func=listar, methods=["GET"]
)
competencia_de_candidatura_blueprint.add_url_rule(
    "/", view_func=inserir, methods=["POST"]
)
competencia_de_candidatura_blueprint.add_url_rule(
    "/<int:id>", view_func=excluir, methods=["DELETE"]
)
