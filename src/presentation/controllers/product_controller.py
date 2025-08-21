from flask import jsonify, request
from ...application.services.product_service import ProductService

class ProductController:
    def __init__(self, product_service: ProductService):
        self.product_service = product_service
    
    def get_all(self):
        try:
            products = self.product_service.get_all_products()
            return jsonify([product.to_dict() for product in products])
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def get_by_id(self, product_id):
        try:
            product = self.product_service.get_product_by_id(product_id)
            if not product:
                return jsonify({'error': 'Produto não encontrado'}), 404
            return jsonify(product.to_dict())
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def create(self):
        try:
            data = request.get_json()
            product = self.product_service.create_product(data)
            return jsonify(product.to_dict()), 201
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def update(self, product_id):
        try:
            data = request.get_json()
            product = self.product_service.update_product(product_id, data)
            if not product:
                return jsonify({'error': 'Produto não encontrado'}), 404
            return jsonify(product.to_dict())
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def delete(self, product_id):
        try:
            deleted = self.product_service.delete_product(product_id)
            if not deleted:
                return jsonify({'error': 'Produto não encontrado'}), 404
            return '', 204
        except Exception as e:
            return jsonify({'error': str(e)}), 500