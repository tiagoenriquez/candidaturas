from http import HTTPStatus

from src.exceptions.MyException import MyException


class TipoDeCompetenciaGrandeException(MyException):
    def __init__(self) -> None:
        mensagem = "O tipo de competência tem nome maior que o suportado."
        status = HTTPStatus.BAD_REQUEST
        super().__init__(mensagem, status)


class TipoDeCompetenciaRepetidoException(MyException):
    def __init__(self) -> None:
        mensagem = "O tipo de competência já foi cadastrado."
        status = HTTPStatus.CONFLICT
        super().__init__(mensagem, status)


class TipoDeCompetenciaInexistenteException(MyException):
    def __init__(self) -> None:
        mensagem = "O tipo de competência não foi cadastrado."
        status = HTTPStatus.NOT_FOUND
        super().__init__(mensagem, status)


class TipoDeCompetenciaUtilizadaException(MyException):
    def __init__(self) -> None:
        mensagem = "Existe competência do tipo que você está tentando excluir."
        status = HTTPStatus.CONFLICT
        super().__init__(mensagem, status)
