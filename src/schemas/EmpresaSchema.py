from marshmallow import Schema, fields, post_load

from src.models.Empresa import Empresa


class EmpresaSchema(Schema):
    id = fields.Int()
    nome = fields.Str()

    @post_load
    def make_empresa(self, data, **kwargs) -> "Empresa":
        return Empresa(**data)
