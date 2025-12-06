from marshmallow import Schema, fields, post_load

from src.models.LinguagemDeProgramacao import LinguagemDeProgramacao


class LinguagemDeProgramacaoSchema(Schema):
    id = fields.Int()
    nome = fields.Str()

    @post_load
    def make_linguagem_de_programacao(self, data, **kwargs) -> "LinguagemDeProgramacao":
        return LinguagemDeProgramacao(**data)
