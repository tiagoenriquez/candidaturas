from http import HTTPStatus
from typing import cast
from flask import request
from werkzeug import Response

from src.config.ResponseConfig import error_response, success_response
from src.models.TipoDeCompetencia import TipoDeCompetencia
from src.schemas.TipoDeCompetenciaSchema import TipoDeCompetenciaSchema
from src.services.TipoDeCompetenciaService import TipoDeCompetenciaService as service


def atualizar(id: int) -> Response:
    try:
        tipo_json = request.get_json()
        tipo_json["id"] = str(id)
        tipo = cast(TipoDeCompetencia, TipoDeCompetenciaSchema().load(tipo_json))
        service.atualizar(tipo)
        mensagem = "Tipo de competência atualizado com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def excluir(id: int) -> Response:
    try:
        service.excluir(id)
        mensagem = "Tipo de competência excluído com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def inserir() -> Response:
    try:
        tipo_json = request.get_json()
        tipo = cast(TipoDeCompetencia, TipoDeCompetenciaSchema().load(tipo_json))
        service.inserir(tipo)
        mensagem = "Tipo de competência cadastrado com sucesso."
        return success_response({"mensagem": mensagem}, HTTPStatus.CREATED)
    except Exception as exception:
        return error_response(exception)


def listar() -> Response:
    try:
        tipos = service.listar()
        schema = TipoDeCompetenciaSchema(many=True).dump(tipos)
        return success_response({"tipos_de_competencia": schema})
    except Exception as exception:
        return error_response(exception)


def procurar(id: int) -> Response:
    try:
        tipo = service.procurar(id)
        schema = TipoDeCompetenciaSchema().dump(tipo)
        return success_response({"tipo_de_competencia": schema})
    except Exception as exception:
        return error_response(exception)
