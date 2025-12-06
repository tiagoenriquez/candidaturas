from dotenv import load_dotenv
import os
from flask import Flask, redirect, url_for
from werkzeug import Response

from config.database.init_db import init_db
from src.routes.CandidaturaRoute import candidatura_blueprint
from src.routes.EmpresaRoute import empresa_blueprint
from src.routes.LinguagemDeProgramacaoRoute import linguagem_de_programacao_blueprint
from src.routes.StackRoute import stack_blueprint


app = Flask(__name__)


load_dotenv()
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("SQLALCHEMY_DATABASE_URI")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
init_db(app)


@app.route("/")
def index() -> Response:
    return redirect(url_for("candidatura.listar"))


app.register_blueprint(candidatura_blueprint)
app.register_blueprint(empresa_blueprint)
app.register_blueprint(linguagem_de_programacao_blueprint)
app.register_blueprint(stack_blueprint)


if __name__ == "__main__":
    app.run(port=9046)
