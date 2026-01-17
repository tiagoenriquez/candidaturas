from marshmallow import Schema, fields, post_load

from src.models.Competencia import Competencia
from src.schemas.TipoDeCompetenciaSchema import TipoDeCompetenciaSchema


class CompetenciaSchema(Schema):
    id = fields.Int()
    nome = fields.Str()
    tipo_de_competencia_id = fields.Int()

    tipo_de_competencia = fields.Nested(TipoDeCompetenciaSchema)
    ocorrencias = fields.Method("get_ocorrencias")

    @post_load
    def make_tipo_de_competencia(self, data, **kwargs) -> Competencia:
        return Competencia(**data)

    def get_ocorrencias(self, competencia: Competencia) -> int:
        return competencia.ocorrencias
