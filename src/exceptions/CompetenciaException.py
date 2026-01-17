from http import HTTPStatus

from src.exceptions.MyException import MyException


class CompetenciaGrandeException(MyException):
    def __init__(self) -> None:
        mensagem = "O nome da competência é maior que o suportado."
        status = HTTPStatus.BAD_REQUEST
        super().__init__(mensagem, status)


class CompetenciaRepetidaException(MyException):
    def __init__(self) -> None:
        mensagem = "A competência já foi cadastrada."
        status = HTTPStatus.CONFLICT
        super().__init__(mensagem, status)


class CompetenciaInexistenciaException(MyException):
    def __init__(self) -> None:
        mensagem = "A competência não foi cadastrada."
        status = HTTPStatus.NOT_FOUND
        super().__init__(mensagem, status)


class CompetenciaUtilizadaException(MyException):
    def __init__(self) -> None:
        mensagem = (
            "Existe candidatura com a competência que você está tentando excluir."
        )
        status = HTTPStatus.CONFLICT
        super().__init__(mensagem, status)
