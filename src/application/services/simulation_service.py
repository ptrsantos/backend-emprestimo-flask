from typing import Dict, Any, List
from ...domain.entities.simulation import Simulation, SimulationResult
from ...domain.services.loan_calculator_service import LoanCalculatorService
from ...infrastructure.repositories.product_repository import ProductRepository
from ...infrastructure.repositories.simulation_repository import SimulationRepository

class SimulationService:
    def __init__(self, product_repository: ProductRepository, simulation_repository: SimulationRepository):
        self.product_repository = product_repository
        self.simulation_repository = simulation_repository
        self.loan_calculator = LoanCalculatorService()
    
    def calculate_price_simulation(self, simulation_data: dict) -> Dict[str, Any]:
        produto_id = simulation_data.get('produtoId')
        valor_desejado = simulation_data.get('valorDesejado')
        prazo = simulation_data.get('prazo')
        
        if not all([produto_id, valor_desejado, prazo]):
            raise ValueError("Dados de simulação incompletos")
        
        product = self.product_repository.get_by_id(produto_id)
        if not product:
            raise ValueError("Produto não encontrado")
        
        simulation = Simulation(valor_desejado, prazo)
        result = self.loan_calculator.calculate(simulation, product)
        
        # Salvar simulação no banco
        self.simulation_repository.save(result, valor_desejado, prazo, produto_id)
        
        return result.to_dict()
    
    def get_all_simulations(self, page: int = 1, per_page: int = 200) -> Dict[str, Any]:
        return self.simulation_repository.get_all(page, per_page)
    
    def get_volume_by_product_and_date(self, data_referencia: str) -> List[Dict[str, Any]]:
        return self.simulation_repository.get_volume_by_date(data_referencia)