from flask import Blueprint
from ..controllers.simulation_controller import SimulationController
from ...application.services.simulation_service import SimulationService
from ...infrastructure.repositories.product_repository import ProductRepository
from ...infrastructure.repositories.simulation_repository import SimulationRepository

simulation_bp = Blueprint('simulations', __name__)

# Dependency injection
product_repository = ProductRepository()
simulation_repository = SimulationRepository()
simulation_service = SimulationService(product_repository, simulation_repository)
simulation_controller = SimulationController(simulation_service)

@simulation_bp.route('/', methods=['POST'])
def calculate_price():
    return simulation_controller.calculate_price()

@simulation_bp.route('/', methods=['GET'])
def get_all_simulations():
    return simulation_controller.get_all()

@simulation_bp.route('/volume/<string:data_referencia>', methods=['GET'])
def get_volume_by_date(data_referencia):
    return simulation_controller.get_volume_by_date(data_referencia)