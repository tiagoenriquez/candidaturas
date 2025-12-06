from flask import render_template


def mostrar_erro(erro: Exception) -> str:
    return render_template("erro.html", erro=erro.args[0])
