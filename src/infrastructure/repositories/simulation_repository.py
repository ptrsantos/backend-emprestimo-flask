import json
from typing import List, Dict, Any
from ..database.models import db, SimulationModel
from ...domain.entities.simulation import SimulationResult

class SimulationRepository:
    def save(self, simulation_result, valor_desejado: float, prazo: int, produto_id: int):
        # Aceita tanto SimulationResult quanto dict
        if hasattr(simulation_result, 'to_dict'):
            resultado_json = json.dumps(simulation_result.to_dict())
            id_simulacao = simulation_result.id_simulacao
        else:
            resultado_json = json.dumps(simulation_result)
            id_simulacao = simulation_result.get('idSimulacao', 0)
            
        simulation = SimulationModel(
            id_simulacao=id_simulacao,
            produto_id=produto_id,
            valor_desejado=valor_desejado,
            prazo=prazo,
            resultado_json=resultado_json
        )
        db.session.add(simulation)
        db.session.commit()
    
    def get_all(self, page: int = 1, per_page: int = 200) -> Dict[str, Any]:
        simulations = SimulationModel.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return {
            'simulacoes': [s.to_dict() for s in simulations.items],
            'totalRegistros': simulations.total,
            'paginaAtual': page,
            'totalPaginas': simulations.pages
        }
    
    def get_volume_by_date(self, data_referencia: str) -> List[Dict[str, Any]]:
        # Implementação simplificada - retorna volume por produto na data
        from sqlalchemy import func, and_
        from datetime import datetime
        
        try:
            date_obj = datetime.strptime(data_referencia, '%Y-%m-%d').date()
            
            results = db.session.query(
                SimulationModel.produto_id,
                func.count(SimulationModel.id).label('volume'),
                func.sum(SimulationModel.valor_desejado).label('valor_total')
            ).filter(
                func.date(SimulationModel.created_at) == date_obj
            ).group_by(SimulationModel.produto_id).all()
            
            return [
                {
                    'produtoId': r.produto_id,
                    'volume': r.volume,
                    'valorTotal': float(r.valor_total or 0)
                }
                for r in results
            ]
        except ValueError:
            return []