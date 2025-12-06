from typing import cast
from flask import render_template, request

from src.controllers.ErroController import mostrar_erro
from src.models.Stack import Stack
from src.repositories.LinguagemDeProgramacaoRepository import (
    LinguagemDeProgramacaoRepository,
)
from src.repositories.StackRepository import StackRepository as repository
from src.schemas.StackSchema import StackSchema


template_path = "stacks/"


def atualizar(id: int) -> str:
    try:
        dict = request.form.to_dict()
        dict["id"] = str(id)
        stack = cast(Stack, StackSchema().load(dict))
        repository.atualizar(stack)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def cadastrar() -> str:
    try:
        return render_template(
            f"{template_path}cadastro.html",
            linguagens_de_programacao=LinguagemDeProgramacaoRepository.listar(),
        )
    except Exception as e:
        return mostrar_erro(e)


def editar(id: int) -> str:
    try:
        return render_template(
            f"{template_path}edicao.html",
            stack=StackSchema().dump(repository.procurar(id)),
            linguagens_de_programacao=LinguagemDeProgramacaoRepository.listar(),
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
        stack = cast(Stack, StackSchema().load(request.form))
        repository.inserir(stack)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def listar() -> str:
    try:
        stacks = repository.listar()
        schema = StackSchema(many=True).dump(stacks)
        return render_template(f"{template_path}lista.html", stacks=schema)
    except Exception as e:
        return mostrar_erro(e)
