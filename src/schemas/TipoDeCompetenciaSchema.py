from marshmallow import Schema, fields, post_load
from src.models.TipoDeCompetencia import TipoDeCompetencia


class TipoDeCompetenciaSchema(Schema):
    id = fields.Int()
    nome = fields.Str()

    @post_load
    def make_tipo_de_competencia(self, data, **kwargs) -> TipoDeCompetencia:
        return TipoDeCompetencia(**data)
