from src.connections.DatabaseConnection import db


class Empresa(db.Model):
    __tablename__ = "empresas"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(63), nullable=False, unique=True)

    candidaturas = db.relationship(
        "Candidatura", back_populates="empresa", cascade="all, delete-orphan"
    )
