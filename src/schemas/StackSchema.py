from marshmallow import Schema, fields, post_load

from src.models.Stack import Stack
from src.schemas.LinguagemDeProgramacaoSchema import LinguagemDeProgramacaoSchema


class StackSchema(Schema):
    id = fields.Int()
    framework = fields.Str()
    linguagem_de_programacao_id = fields.Int()
    linguagem_de_programacao = fields.Nested(LinguagemDeProgramacaoSchema)

    @post_load
    def make_stack(self, data, **kwargs) -> Stack:
        return Stack(**data)
