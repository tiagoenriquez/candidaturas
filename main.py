from flask import Flask, render_template

from src.config.CorsConfig import config_cors
from src.config.DatabaseConfig import config_db
from src.routes.CandidaturaRoute import candidatura_blueprint
from src.routes.CompetenciaRoute import competencia_blueprint
from src.routes.CompetenciaDeCandidaturaRoute import (
    competencia_de_candidatura_blueprint,
)
from src.routes.TipoDeCompetenciaRoute import tipos_de_competencia_blueprint


app = Flask(__name__, static_folder="./templates/dist/assets")


config_cors(app)
config_db(app)


@app.route("/")
def index() -> str:
    return render_template("dist/index.html")


@app.errorhandler(404)
def not_found(e) -> str:
    return render_template("dist/index.html")


app.register_blueprint(candidatura_blueprint)
app.register_blueprint(competencia_blueprint)
app.register_blueprint(competencia_de_candidatura_blueprint)
app.register_blueprint(tipos_de_competencia_blueprint)


if __name__ == "__main__":
    app.run(port=12183)
