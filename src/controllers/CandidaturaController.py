from http import HTTPStatus
from typing import cast
from flask import request
from werkzeug import Response

from src.config.ResponseConfig import error_response, success_response
from src.models.Candidatura import Candidatura
from src.schemas.CandidaturaSchema import CandidaturaSchema
from src.services.CandidaturaService import CandidaturaService as service


def atualizar(id: int) -> Response:
    try:
        candidatura_json = request.get_json()
        candidatura_json["id"] = str(id)
        candidatura = cast(Candidatura, CandidaturaSchema().load(candidatura_json))
        service.atualizar(candidatura)
        mensagem = "Candidatura atualizada com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def excluir(id: int) -> Response:
    try:
        service.excluir(id)
        mensagem = "Candidatura excluída com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def inserir() -> Response:
    try:
        candidatura_json = request.get_json()
        candidatura = cast(Candidatura, CandidaturaSchema().load(candidatura_json))
        id = service.inserir(candidatura)
        pass
        mensagem = "Candidatura cadastrada com sucesso."
        return success_response({"mensagem": mensagem}, HTTPStatus.CREATED)
    except Exception as exception:
        return error_response(exception)


def listar() -> Response:
    try:
        candidaturas = service.listar()
        schema = CandidaturaSchema(many=True).dump(candidaturas)
        return success_response({"candidaturas": schema})
    except Exception as exception:
        return error_response(exception)


def procurar(id: int) -> Response:
    try:
        candidatura = service.procurar(id)
        schema = CandidaturaSchema().dump(candidatura)
        return success_response({"candidatura": schema})
    except Exception as exception:
        return error_response(exception)
