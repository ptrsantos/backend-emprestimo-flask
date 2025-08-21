from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class Simulation:
    valor_desejado: float
    prazo: int

@dataclass
class Parcela:
    numero: int
    valor_amortizacao: float
    valor_juros: float
    valor_prestacao: float
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'numero': self.numero,
            'valorAmortizacao': round(self.valor_amortizacao, 2),
            'valorJuros': round(self.valor_juros, 2),
            'valorPrestacao': round(self.valor_prestacao, 2)
        }

@dataclass
class SimulationResult:
    id_simulacao: int
    produto: Dict[str, Any]
    resultado_simulacao: List[Dict[str, Any]]
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'idSimulacao': self.id_simulacao,
            'produto': self.produto,
            'resultadoSimulacao': self.resultado_simulacao
        }