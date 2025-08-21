import os
import sys

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import create_app
from src.infrastructure.database.models import db, ProductModel

def init_database():
    app = create_app()
    
    with app.app_context():
        try:
            # Criar tabelas
            db.create_all()
            print("Tabelas criadas com sucesso!")
            
            # Inserir dados iniciais se não existirem
            if ProductModel.query.count() == 0:
                initial_products = [
                    ProductModel(id=1, nome="Produto 1", taxa=0.0179, prazo=24),
                    ProductModel(id=2, nome="Produto 2", taxa=0.0175, prazo=48),
                    ProductModel(id=3, nome="Produto 3", taxa=0.0182, prazo=96),
                    ProductModel(id=4, nome="Produto 4", taxa=0.0151, prazo=120)
                ]
                for product in initial_products:
                    db.session.add(product)
                db.session.commit()
                print("Dados iniciais inseridos com sucesso!")
            else:
                print("Dados já existem no banco!")
                
        except Exception as e:
            print(f"Erro ao inicializar banco: {e}")

if __name__ == '__main__':
    init_database()