from src.config.DatabaseConfig import db


class TipoDeCompetencia(db.Model):
    __tablename__ = "tipos_de_competencia"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(127), nullable=False, unique=True)

    competencias = db.relationship("Competencia", back_populates="tipo_de_competencia")
