from src.connections.DatabaseConnection import db


class LinguagemDeProgramacao(db.Model):
    __tablename__ = "linguagens_de_programacao"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(63), nullable=False, unique=True)

    stacks = db.relationship(
        "Stack", back_populates="linguagem_de_programacao", cascade="all, delete-orphan"
    )
