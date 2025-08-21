from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class ProductModel(db.Model):
    __tablename__ = 'produtos'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    taxa = db.Column(db.Float, nullable=False)
    prazo = db.Column(db.Integer, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'taxa': self.taxa,
            'prazo': self.prazo
        }

class SimulationModel(db.Model):
    __tablename__ = 'simulacoes'
    
    id = db.Column(db.Integer, primary_key=True)
    id_simulacao = db.Column(db.BigInteger, nullable=False, unique=True)
    produto_id = db.Column(db.Integer, db.ForeignKey('produtos.id'), nullable=False)
    valor_desejado = db.Column(db.Float, nullable=False)
    prazo = db.Column(db.Integer, nullable=False)
    resultado_json = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    produto = db.relationship('ProductModel', backref='simulacoes')
    
    def to_dict(self):
        return {
            'id': self.id,
            'idSimulacao': self.id_simulacao,
            'produtoId': self.produto_id,
            'valorDesejado': self.valor_desejado,
            'prazo': self.prazo,
            'createdAt': self.created_at.isoformat() if self.created_at else None
        }