from flask import Blueprint
from ..controllers.product_controller import ProductController
from ...application.services.product_service import ProductService
from ...infrastructure.repositories.product_repository import ProductRepository

product_bp = Blueprint('products', __name__)

# Dependency injection
product_repository = ProductRepository()
product_service = ProductService(product_repository)
product_controller = ProductController(product_service)

@product_bp.route('/', methods=['GET'])
def get_all_products():
    return product_controller.get_all()

@product_bp.route('/<int:product_id>', methods=['GET'])
def get_product_by_id(product_id):
    return product_controller.get_by_id(product_id)

@product_bp.route('/', methods=['POST'])
def create_product():
    return product_controller.create()

@product_bp.route('/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    return product_controller.update(product_id)

@product_bp.route('/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    return product_controller.delete(product_id)