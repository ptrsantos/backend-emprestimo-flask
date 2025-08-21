from typing import List, Optional
from ...domain.entities.product import Product
from ...infrastructure.repositories.product_repository import ProductRepository

class ProductService:
    def __init__(self, product_repository: ProductRepository):
        self.product_repository = product_repository
    
    def get_all_products(self) -> List[Product]:
        return self.product_repository.get_all()
    
    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        return self.product_repository.get_by_id(product_id)
    
    def create_product(self, product_data: dict) -> Product:
        return self.product_repository.create(product_data)
    
    def update_product(self, product_id: int, product_data: dict) -> Optional[Product]:
        return self.product_repository.update(product_id, product_data)
    
    def delete_product(self, product_id: int) -> bool:
        return self.product_repository.delete(product_id)