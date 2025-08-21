import requests
import json

# Testar endpoint
response = requests.get("http://localhost:8081/produtos/")
print("Status:", response.status_code)
print("Response:", response.json())

# Verificar se está usando o banco correto
import os
import sys
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
load_dotenv()

print("\nDatabase URL:", os.getenv('DATABASE_URL')[:50] + "...")

from src.infrastructure.database.models import db, ProductModel
from flask import Flask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    produtos = ProductModel.query.all()
    print(f"\nProdutos no banco: {len(produtos)}")
    for p in produtos:
        print(f"  ID: {p.id}, Nome: {p.nome}, Taxa: {p.taxa}, Prazo: {p.prazo}")