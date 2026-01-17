from http import HTTPStatus
from src.exceptions.MyException import MyException


class CompetenciaDeCandidaturaInexistenteException(MyException):
    def __init__(self) -> None:
        mensagem = "A competência de candidatura não foi encontrada."
        status = HTTPStatus.NOT_FOUND
        super().__init__(mensagem, status)
