from http import HTTPStatus


class MyException(Exception):
    def __init__(self, mensagem: str, status=HTTPStatus.INTERNAL_SERVER_ERROR) -> None:
        self.mensagem = mensagem
        self.status = status
        super().__init__(mensagem)
