from http import HTTPStatus
from src.exceptions.MyException import MyException


class CandidaturaInexistenteException(MyException):
    def __init__(self) -> None:
        mensagem = "A candidatura não foi encontrada."
        status = HTTPStatus.NOT_FOUND
        super().__init__(mensagem, status)


class NomeGrandeDeEmpresaException(MyException):
    def __init__(self) -> None:
        mensagem = "O nome da empresa é maior que o suportado."
        status = HTTPStatus.BAD_REQUEST
        super().__init__(mensagem, status)


class NomeGrandeException(MyException):
    def __init__(self) -> None:
        mensagem = "O nome da candidatura é maior que o suportado."
        status = HTTPStatus.BAD_REQUEST
        super().__init__(mensagem, status)
