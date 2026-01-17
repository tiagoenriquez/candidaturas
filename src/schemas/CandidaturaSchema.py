from marshmallow import Schema, fields, post_load
from src.models.Candidatura import Candidatura


class CandidaturaSchema(Schema):
    id = fields.Int()
    empresa = fields.Str()
    nome = fields.Str()
    data = fields.Date()

    @post_load
    def make_candidatura(self, data, **kwargs) -> Candidatura:
        return Candidatura(**data)
