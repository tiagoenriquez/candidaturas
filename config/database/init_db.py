from flask import Flask

from src.connections.DatabaseConnection import db
from src.models import Empresa, LinguagemDeProgramacao, Stack, Candidatura


def init_db(app: Flask) -> None:
    db.init_app(app)
    with app.app_context():
        db.create_all()
