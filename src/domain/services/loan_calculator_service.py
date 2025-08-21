import math
from datetime import datetime
from typing import List
from ..entities.simulation import Parcela, SimulationResult

class LoanCalculatorService:
    def calculate(self, simulation, product) -> SimulationResult:
        id_simulacao = self._generate_simulation_id()
        taxa_mensal = product.taxa
        
        sac_parcelas = self._calculate_sac(simulation.valor_desejado, simulation.prazo, taxa_mensal)
        price_parcelas = self._calculate_price(simulation.valor_desejado, simulation.prazo, taxa_mensal)
        
        resultado_simulacao = [
            {'tipo': 'SAC', 'parcelas': [p.to_dict() for p in sac_parcelas]},
            {'tipo': 'PRICE', 'parcelas': [p.to_dict() for p in price_parcelas]}
        ]
        
        produto_info = {
            'id': product.id,
            'nome': product.nome,
            'taxa': product.taxa
        }
        
        return SimulationResult(id_simulacao, produto_info, resultado_simulacao)
    
    def _calculate_sac(self, valor_principal: float, prazo: int, taxa_mensal: float) -> List[Parcela]:
        parcelas = []
        amortizacao = valor_principal / prazo
        saldo_devedor = valor_principal
        
        for i in range(1, prazo + 1):
            valor_juros = saldo_devedor * taxa_mensal
            valor_prestacao = amortizacao + valor_juros
            
            parcelas.append(Parcela(i, amortizacao, valor_juros, valor_prestacao))
            saldo_devedor -= amortizacao
            
        return parcelas
    
    def _calculate_price(self, valor_principal: float, prazo: int, taxa_mensal: float) -> List[Parcela]:
        parcelas = []
        prestacao = valor_principal * (taxa_mensal * math.pow(1 + taxa_mensal, prazo)) / (math.pow(1 + taxa_mensal, prazo) - 1)
        saldo_devedor = valor_principal
        
        for i in range(1, prazo + 1):
            valor_juros = saldo_devedor * taxa_mensal
            valor_amortizacao = prestacao - valor_juros
            
            parcelas.append(Parcela(i, valor_amortizacao, valor_juros, prestacao))
            saldo_devedor -= valor_amortizacao
            
        return parcelas
    
    def _generate_simulation_id(self) -> int:
        now = datetime.now()
        year = now.year
        month = str(now.month).zfill(2)
        day = str(now.day).zfill(2)
        random_num = str(now.microsecond % 100).zfill(2)
        return int(f"{year}{month}{day}{random_num}")