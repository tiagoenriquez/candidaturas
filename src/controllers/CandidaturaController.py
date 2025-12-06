from typing import cast
from flask import render_template, request

from src.controllers.ErroController import mostrar_erro
from src.models.Candidatura import Candidatura
from src.repositories.CandidaturaRepository import CandidaturaRepository as repository
from src.repositories.EmpresaRepository import EmpresaRepository
from src.repositories.StackRepository import StackRepository
from src.schemas.CandidaturaSchema import CandidaturaSchema


template_path = "candidaturas/"


def atualizar(id: int) -> str:
    try:
        dict = request.form.to_dict()
        dict["id"] = str(id)
        candidatura = cast(Candidatura, CandidaturaSchema().load(dict))
        repository.atualizar(candidatura)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def cadastrar() -> str:
    try:
        return render_template(
            f"{template_path}cadastro.html",
            empresas=EmpresaRepository.listar(),
            stacks=StackRepository.listar(),
        )
    except Exception as e:
        return mostrar_erro(e)


def editar(id: int) -> str:
    try:
        return render_template(
            f"{template_path}edicao.html",
            candidatura=CandidaturaSchema().dump(repository.procurar(id)),
            empresas=EmpresaRepository.listar(),
            stacks=StackRepository.listar(),
        )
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
        candidatura = cast(Candidatura, CandidaturaSchema().load(request.form))
        repository.inserir(candidatura)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def listar() -> str:
    try:
        candidaturas = repository.listar()
        schema = CandidaturaSchema(many=True).dump(candidaturas)
        return render_template(f"{template_path}lista.html", candidaturas=schema)
    except Exception as e:
        return mostrar_erro(e)
