from src.connections.DatabaseConnection import db
from src.models.Empresa import Empresa
from src.models.Stack import Stack


class Candidatura(db.Model):
    __tablename__ = "candidaturas"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    data = db.Column(db.Date, nullable=False)
    empresa_id = db.Column(db.Integer, db.ForeignKey("empresas.id"), nullable=False)
    stack_id = db.Column(db.Integer, db.ForeignKey("stacks.id"), nullable=False)

    empresa = db.relationship("Empresa", back_populates="candidaturas")
    stack = db.relationship("Stack", back_populates="candidaturas")
