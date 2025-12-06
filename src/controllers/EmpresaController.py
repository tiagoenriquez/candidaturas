from typing import cast
from flask import render_template, request

from src.controllers.ErroController import mostrar_erro
from src.models.Empresa import Empresa
from src.repositories.EmpresaRepository import EmpresaRepository as repository
from src.schemas.EmpresaSchema import EmpresaSchema


template_path = "empresas/"


def atualizar(id: int) -> str:
    try:
        dict = request.form.to_dict()
        dict["id"] = str(id)
        empresa = cast(Empresa, EmpresaSchema().load(dict))
        repository.atualizar(empresa)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def cadastrar() -> str:
    return render_template(f"{template_path}cadastro.html")


def editar(id: int) -> str:
    try:
        empresa = repository.procurar(id)
        schema = EmpresaSchema().dump(empresa)
        return render_template(f"{template_path}edicao.html", empresa=schema)
    except Exception as e:
        return mostrar_erro(e)


def excluir(id: int) -> str:
    try:
        repository.excluir(id)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def inserir() -> str:
    try:
        empresa = cast(Empresa, EmpresaSchema().load(request.form))
        repository.inserir(empresa)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def listar() -> str:
    try:
        empresas = repository.listar()
        schema = EmpresaSchema(many=True).dump(empresas)
        return render_template(f"{template_path}lista.html", empresas=schema)
    except Exception as e:
        return mostrar_erro(e)
