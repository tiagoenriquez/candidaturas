from typing import cast
from flask import render_template, request

from src.controllers.ErroController import mostrar_erro
from src.models.LinguagemDeProgramacao import LinguagemDeProgramacao
from src.repositories.LinguagemDeProgramacaoRepository import (
    LinguagemDeProgramacaoRepository as repository,
)
from src.schemas.LinguagemDeProgramacaoSchema import LinguagemDeProgramacaoSchema


template_path = "linguagens-de-programacao/"


def atualizar(id: int) -> str:
    try:
        dict = request.form.to_dict()
        dict["id"] = str(id)
        linguagem_de_programacao = cast(
            LinguagemDeProgramacao, LinguagemDeProgramacaoSchema().load(dict)
        )
        repository.atualizar(linguagem_de_programacao)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def cadastrar() -> str:
    return render_template(f"{template_path}cadastro.html")


def editar(id: int) -> str:
    try:
        linguagem_de_programacao = repository.procurar(id)
        schema = LinguagemDeProgramacaoSchema().dump(linguagem_de_programacao)
        return render_template(
            f"{template_path}edicao.html", linguagem_de_programacao=schema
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
        linguagem_de_programacao = cast(
            LinguagemDeProgramacao, LinguagemDeProgramacaoSchema().load(request.form)
        )
        repository.inserir(linguagem_de_programacao)
        return listar()
    except Exception as e:
        return mostrar_erro(e)


def listar() -> str:
    try:
        linguagens_de_programacao = repository.listar()
        schema = LinguagemDeProgramacaoSchema(many=True).dump(linguagens_de_programacao)
        return render_template(
            f"{template_path}lista.html", linguagens_de_programacao=schema
        )
    except Exception as e:
        return mostrar_erro(e)
