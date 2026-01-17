from http import HTTPStatus
from typing import cast
from flask import request
from werkzeug import Response

from src.config.ResponseConfig import error_response, success_response
from src.models.CompetenciaDeCandidatura import CompetenciaDeCandidatura
from src.schemas.CompetenciaDeCandidaturaSchema import CompetenciaDeCandidaturaSchema
from src.services.CompetenciaDeCandidaturaService import (
    CompetenciaDeCandidaturaService as service,
)


def excluir(id: int) -> Response:
    try:
        service.excluir(id)
        mensagem = "Competência de candidatura excluída com sucesso."
        return success_response({"mensagem": mensagem})
    except Exception as exception:
        return error_response(exception)


def inserir() -> Response:
    try:
        competencia_de_candidatura_json = request.get_json()
        competencia_de_candidatura = cast(
            CompetenciaDeCandidatura,
            CompetenciaDeCandidaturaSchema().load(competencia_de_candidatura_json),
        )
        service.inserir(competencia_de_candidatura)
        mensagem = "Competência de candidatura cadastrada com sucesso."
        return success_response({"mensagem": mensagem}, HTTPStatus.CREATED)
    except Exception as exception:
        return error_response(exception)


def listar(candidatura_id: int) -> Response:
    try:
        competencias_de_candidatura = service.listar(candidatura_id)
        schema = CompetenciaDeCandidaturaSchema(many=True).dump(
            competencias_de_candidatura
        )
        return success_response({"competencias_de_candidatura": schema})
    except Exception as exception:
        return error_response(exception)
