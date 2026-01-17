from typing import cast

from sqlalchemy import Integer
from src.config.DatabaseConfig import db


class Competencia(db.Model):
    __tablename__ = "competencias"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(63), nullable=False, unique=True)
    tipo_de_competencia_id = db.Column(
        db.Integer, db.ForeignKey("tipos_de_competencia.id"), nullable=False
    )

    tipo_de_competencia = db.relationship(
        "TipoDeCompetencia", back_populates="competencias"
    )
    candidaturas = db.relationship(
        "CompetenciaDeCandidatura", back_populates="competencia"
    )

    @property
    def ocorrencias(self) -> int:
        candidaturas = cast(list[Integer], self.candidaturas)
        return len(candidaturas)
