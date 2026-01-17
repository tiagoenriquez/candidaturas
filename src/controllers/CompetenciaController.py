from http import HTTPStatus
from typing import cast
from flask import request
from werkzeug import Response

from src.config.ResponseConfig import error_response, success_response
from src.models.Competencia import Competencia
from src.schemas.CompetenciaSchema import CompetenciaSchema
from src.services.CompetenciaService import CompetenciaService as service


def atualizar(id: int) -> Response:
    try:
        competencia_json = request.get_json()
        competencia_json["id"] = str(id)
        competencia = cast(Competencia, CompetenciaSchema().load(competencia_json))
        service.atualizar(competencia)
        mensagem = "Competência atualizada com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def excluir(id: int) -> Response:
    try:
        service.excluir(id)
        mensagem = "Competência excluída com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def inserir() -> Response:
    try:
        competencia_json = request.get_json()
        competencia = cast(Competencia, CompetenciaSchema().load(competencia_json))
        service.inserir(competencia)
        mensagem = "Competência cadastrada com sucesso."
        return success_response({"mensagem": mensagem}, HTTPStatus.CREATED)
    except Exception as exception:
        return error_response(exception)


def listar() -> Response:
    try:
        competencias = service.listar()
        schema = CompetenciaSchema(many=True).dump(competencias)
        return success_response({"competencias": schema})
    except Exception as exception:
        return error_response(exception)


def procurar(id: int) -> Response:
    try:
        competencia = service.procurar(id)
        schema = CompetenciaSchema().dump(competencia)
        return success_response({"competencia": schema})
    except Exception as exception:
        return error_response(exception)
