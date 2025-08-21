import os
import sys
from dotenv import load_dotenv

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

load_dotenv()

from src.infrastructure.database.models import db, ProductModel, SimulationModel
from flask import Flask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    try:
        # Consultar produtos
        produtos = ProductModel.query.all()
        print(f"=== PRODUTOS ({len(produtos)} registros) ===")
        for produto in produtos:
            print(f"ID: {produto.id}, Nome: {produto.nome}, Taxa: {produto.taxa}, Prazo: {produto.prazo}")
        
        # Consultar simulações
        simulacoes = SimulationModel.query.all()
        print(f"\n=== SIMULAÇÕES ({len(simulacoes)} registros) ===")
        for sim in simulacoes:
            print(f"ID: {sim.id}, ID Simulação: {sim.id_simulacao}, Produto ID: {sim.produto_id}, Valor: {sim.valor_desejado}")
            
    except Exception as e:
        print(f"Erro ao consultar banco: {e}")