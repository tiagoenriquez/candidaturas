from flask import Blueprint

from src.controllers.EmpresaController import (
    atualizar,
    cadastrar,
    editar,
    excluir,
    inserir,
    listar,
)


empresa_blueprint = Blueprint("empresa", __name__, url_prefix="/empresas")

empresa_blueprint.add_url_rule("/cadastro", view_func=cadastrar, methods=["GET"])
empresa_blueprint.add_url_rule("/lista", view_func=listar, methods=["GET"])
empresa_blueprint.add_url_rule("/insercao", view_func=inserir, methods=["POST"])
empresa_blueprint.add_url_rule("/edicao/<int:id>", view_func=editar, methods=["GET"])
empresa_blueprint.add_url_rule(
    "/atualizacao/<int:id>", view_func=atualizar, methods=["POST"]
)
empresa_blueprint.add_url_rule("/exclusao/<int:id>", view_func=excluir, methods=["GET"])
