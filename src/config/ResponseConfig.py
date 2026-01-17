from http import HTTPStatus
from typing import Any

from flask import jsonify, make_response
from werkzeug import Response

from src.exceptions.MyException import MyException


def error_response(exception: Exception) -> Response:
    if not isinstance(exception, MyException):
        exception = MyException(str(exception))
    return make_response(jsonify({"erro": exception.mensagem}), exception.status)


def success_response(data: dict[str, Any], status=HTTPStatus.OK) -> Response:
    return make_response(jsonify(data), status)
