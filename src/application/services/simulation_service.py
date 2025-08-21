import math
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
    
    def calculate_loan(self, simulation_data: dict) -> Dict[str, Any]:
        valor_desejado = simulation_data.get('valorDesejado')
        prazo = simulation_data.get('prazo')
        
        if not all([valor_desejado, prazo]):
            raise ValueError("Dados de simulação incompletos")
        
        product = self.product_repository.find_valid_product(valor_desejado, prazo)
        if not product:
            raise ValueError("Nenhum produto disponível para os parâmetros informados")
        
        simulation = Simulation(valor_desejado, prazo)
        result = self.loan_calculator.calculate(simulation, product)
        
        # Salvar simulação no banco
        self.simulation_repository.save(result, valor_desejado, prazo, product.id)
        
        return result.to_dict()
    
    def calculate_price_simulation(self, simulation_data: dict) -> Dict[str, Any]:
        produto_id = simulation_data.get('produtoId')
        valor_emprestimo = simulation_data.get('valorEmprestimo')
        numero_meses = simulation_data.get('numeroMeses')
        
        if not all([produto_id, valor_emprestimo, numero_meses]):
            raise ValueError("Dados de simulação incompletos")
        
        produto = self.product_repository.get_by_id(produto_id)
        if not produto:
            raise ValueError("Produto não encontrado")
        
        # Criar entidade Simulation para persistência
        simulation = Simulation(valor_emprestimo, numero_meses)
        
        # Calcular usando a fórmula Price
        tabela_price = self.calcular_tabela_price(valor_emprestimo, produto.taxa, numero_meses)
        
        # Calcular valores totais
        parcela_mensal = tabela_price[0]['parcela']
        valor_total_com_juros = parcela_mensal * numero_meses
        
        # Preparar memória de cálculo
        memoria_calculo = [
            {
                'mes': item['periodo'],
                'juros': round(item['juros'], 2),
                'amortizacao': round(item['amortizacao'], 2),
                'saldo': round(item['saldoDevedor'], 2)
            }
            for item in tabela_price
        ]
        
        # Criar resultado da simulação para persistência
        simulation_result = SimulationResult(
            self.loan_calculator._generate_simulation_id(),
            {
                'id': produto.id,
                'nome': produto.nome,
                'taxa': produto.taxa
            },
            {
                'tipo': 'PRICE',
                'valorSolicitado': valor_emprestimo,
                'prazo': numero_meses,
                'taxaEfetivaMensal': produto.taxa,
                'parcelaMensal': round(parcela_mensal, 2),
                'valorTotalComJuros': round(valor_total_com_juros, 2),
                'memoriaCalculo': memoria_calculo
            }
        )
        
        # Persistir simulação no banco
        self.simulation_repository.save(simulation_result, valor_emprestimo, numero_meses, produto_id)
        
        # Retornar resposta no formato solicitado
        return {
            'produto': produto.nome,
            'valorSolicitado': valor_emprestimo,
            'prazo': numero_meses,
            'taxaEfetivaMensal': produto.taxa,
            'parcelaMensal': round(parcela_mensal, 2),
            'valorTotalComJuros': round(valor_total_com_juros, 2),
            'memoriaCalculo': memoria_calculo
        }
    
    def calcular_tabela_price(self, valor_presente: float, taxa: float, periodos: int) -> List[Dict[str, Any]]:
        i = taxa  # Taxa já está em decimal no banco
        parcela = (valor_presente * i) / (1 - math.pow(1 + i, -periodos))
        tabela = []
        saldo_devedor = valor_presente
        
        for periodo in range(1, periodos + 1):
            juros = saldo_devedor * i
            amortizacao = parcela - juros
            saldo_devedor -= amortizacao
            
            tabela.append({
                'periodo': periodo,
                'parcela': parcela,
                'juros': juros,
                'amortizacao': amortizacao,
                'saldoDevedor': saldo_devedor
            })
        
        return tabela
    

    
    def get_all_simulations(self, page: int = 1, per_page: int = 200) -> Dict[str, Any]:
        return self.simulation_repository.get_all(page, per_page)
    
    def get_volume_by_product_and_date(self, data_referencia: str) -> List[Dict[str, Any]]:
        return self.simulation_repository.get_volume_by_date(data_referencia)