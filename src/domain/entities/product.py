from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class Product:
    id: int
    nome: str
    taxa: float
    prazo: int
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'nome': self.nome,
            'taxa': self.taxa,
            'prazo': self.prazo
        }