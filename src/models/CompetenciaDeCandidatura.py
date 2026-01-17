from src.config.DatabaseConfig import db


class CompetenciaDeCandidatura(db.Model):
    __tablename__ = "competencias_de_candidaturas"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    candidatura_id = db.Column(
        db.Integer, db.ForeignKey("candidaturas.id"), nullable=False
    )
    competencia_id = db.Column(
        db.Integer, db.ForeignKey("competencias.id"), nullable=False
    )

    candidatura = db.relationship("Candidatura", back_populates="competencias")
    competencia = db.relationship("Competencia", back_populates="candidaturas")
