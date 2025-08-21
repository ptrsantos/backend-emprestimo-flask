from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

from src.infrastructure.database.models import db
from src.presentation.routes.product_routes import product_bp
from src.presentation.routes.simulation_routes import simulation_bp

def create_app():
    load_dotenv()
    
    app = Flask(__name__)
    
    # Configurações
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Inicializar extensões
    db.init_app(app)
    CORS(app, 
         origins=["*"], 
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
         allow_headers=["Content-Type", "Authorization", "Cache-Control"],
         supports_credentials=True)
    
    # Rota de teste
    @app.route('/')
    def health_check():
        return {'status': 'API funcionando', 'message': 'Backend Flask no Vercel'}
    
    # Registrar blueprints
    app.register_blueprint(product_bp, url_prefix='/produtos')
    app.register_blueprint(simulation_bp, url_prefix='/simulacoes')
    
    # Criar tabelas e dados iniciais
    with app.app_context():
        try:
            db.create_all()
            
            # Inserir dados iniciais se não existirem
            from src.infrastructure.database.models import ProductModel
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
        except Exception as e:
            print(f"Erro ao inicializar banco: {e}")
    
    # Código antigo comentado
    if False:
        with app.app_context():
            try:
                db.create_all()
                
                # Inserir dados iniciais se não existirem
                from src.infrastructure.database.models import ProductModel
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
            except Exception as e:
                print(f"Erro ao inicializar banco: {e}")
    
    return app