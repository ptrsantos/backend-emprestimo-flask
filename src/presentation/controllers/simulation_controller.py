from flask import jsonify, request
from ...application.services.simulation_service import SimulationService

class SimulationController:
    def __init__(self, simulation_service: SimulationService):
        self.simulation_service = simulation_service
    
    def calculate_price(self):
        try:
            data = request.get_json()
            result = self.simulation_service.calculate_price_simulation(data)
            return jsonify(result)
        except ValueError as e:
            if "não encontrado" in str(e):
                return jsonify({'error': str(e)}), 404
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def get_all(self):
        try:
            page = int(request.args.get('pagina', 1))
            per_page = int(request.args.get('qtdRegistrosPagina', 200))
            result = self.simulation_service.get_all_simulations(page, per_page)
            return jsonify(result)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def get_volume_by_date(self, data_referencia):
        try:
            result = self.simulation_service.get_volume_by_product_and_date(data_referencia)
            return jsonify(result)
        except Exception as e:
            return jsonify({'error': str(e)}), 500