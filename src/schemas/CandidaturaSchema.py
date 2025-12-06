from marshmallow import Schema, fields, post_load

from src.models.Candidatura import Candidatura
from src.schemas.EmpresaSchema import EmpresaSchema
from src.schemas.StackSchema import StackSchema


class CandidaturaSchema(Schema):
    id = fields.Int()
    empresa_id = fields.Int()
    stack_id = fields.Int()
    data = fields.Date()
    data_br = fields.Method("format_data", dump_only=True)
    empresa = fields.Nested(EmpresaSchema)
    stack = fields.Nested(StackSchema)

    def format_data(self, obj: Candidatura) -> str:
        return obj.data.strftime("%d/%m/%Y")

    @post_load
    def make_candidatura(self, data, **kwargs) -> "Candidatura":
        return Candidatura(**data)
