from src.connections.DatabaseConnection import db
from src.models.LinguagemDeProgramacao import LinguagemDeProgramacao


class Stack(db.Model):
    __tablename__ = "stacks"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    framework = db.Column(db.String(63), nullable=False, unique=True)
    linguagem_de_programacao_id = db.Column(
        db.Integer, db.ForeignKey("linguagens_de_programacao.id"), nullable=False
    )

    linguagem_de_programacao = db.relationship(
        "LinguagemDeProgramacao", back_populates="stacks"
    )

    candidaturas = db.relationship(
        "Candidatura", back_populates="stack", cascade="all, delete-orphan"
    )
