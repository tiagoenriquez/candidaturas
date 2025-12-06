from flask import Blueprint

from src.controllers.StackController import (
    atualizar,
    cadastrar,
    editar,
    excluir,
    inserir,
    listar,
)


stack_blueprint = Blueprint("stack", __name__, url_prefix="/stacks")

stack_blueprint.add_url_rule("/cadastro", view_func=cadastrar, methods=["GET"])
stack_blueprint.add_url_rule("/lista", view_func=listar, methods=["GET"])
stack_blueprint.add_url_rule("/insercao", view_func=inserir, methods=["POST"])
stack_blueprint.add_url_rule("/edicao/<int:id>", view_func=editar, methods=["GET"])
stack_blueprint.add_url_rule(
    "/atualizacao/<int:id>", view_func=atualizar, methods=["POST"]
)
stack_blueprint.add_url_rule("/exclusao/<int:id>", view_func=excluir, methods=["GET"])
