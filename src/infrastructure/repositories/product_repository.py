from typing import List, Optional
from ..database.models import db, ProductModel
from ...domain.entities.product import Product

class ProductRepository:
    def get_all(self) -> List[Product]:
        products = ProductModel.query.all()
        return [Product(p.id, p.nome, p.taxa, p.prazo) for p in products]
    
    def get_by_id(self, product_id: int) -> Optional[Product]:
        product = ProductModel.query.get(product_id)
        if product:
            return Product(product.id, product.nome, product.taxa, product.prazo)
        return None
    
    def create(self, product_data: dict) -> Product:
        product = ProductModel(
            nome=product_data['nome'],
            taxa=product_data['taxa'],
            prazo=product_data['prazo']
        )
        db.session.add(product)
        db.session.commit()
        return Product(product.id, product.nome, product.taxa, product.prazo)
    
    def update(self, product_id: int, product_data: dict) -> Optional[Product]:
        product = ProductModel.query.get(product_id)
        if product:
            product.nome = product_data.get('nome', product.nome)
            product.taxa = product_data.get('taxa', product.taxa)
            product.prazo = product_data.get('prazo', product.prazo)
            db.session.commit()
            return Product(product.id, product.nome, product.taxa, product.prazo)
        return None
    
    def delete(self, product_id: int) -> bool:
        product = ProductModel.query.get(product_id)
        if product:
            db.session.delete(product)
            db.session.commit()
            return True
        return False
    
    def find_valid_product(self, valor_desejado: float, prazo: int) -> Optional[Product]:
        # Implementação simplificada - retorna o primeiro produto disponível
        # Na implementação real, deveria verificar regras de negócio
        products = self.get_all()
        return products[0] if products else None