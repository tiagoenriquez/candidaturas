from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def config_db(app: Flask) -> None:
    from src.models.TipoDeCompetencia import TipoDeCompetencia
    from src.models.Competencia import Competencia
    from src.models.Candidatura import Candidatura
    from src.models.CompetenciaDeCandidatura import CompetenciaDeCandidatura

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///.database.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    with app.app_context():
        db.create_all()
