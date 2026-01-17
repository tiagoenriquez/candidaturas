from marshmallow import Schema, fields, post_load
from src.schemas.CompetenciaSchema import CompetenciaSchema
from src.models.CompetenciaDeCandidatura import CompetenciaDeCandidatura


class CompetenciaDeCandidaturaSchema(Schema):
    id = fields.Int()
    candidatura_id = fields.Int()
    competencia_id = fields.Int()

    competencia = fields.Nested(CompetenciaSchema)

    @post_load
    def make_candidatura(self, data, **kwargs) -> CompetenciaDeCandidatura:
        return CompetenciaDeCandidatura(**data)
