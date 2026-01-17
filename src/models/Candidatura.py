from typing import List
from sqlalchemy.orm import Mapped, relationship

from src.config.DatabaseConfig import db
from src.models.Competencia import Competencia


class Candidatura(db.Model):
    __tablename__ = "candidaturas"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    empresa = db.Column(db.String(127), nullable=False)
    nome = db.Column(db.String(127), nullable=False)
    data = db.Column(db.Date)

    competencias = db.relationship(
        "CompetenciaDeCandidatura", back_populates="candidatura"
    )
