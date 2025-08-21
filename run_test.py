#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import create_app
from src.infrastructure.database.models import db, ProductModel

def test_simulation_logic():
    """Testa a lógica de simulação diretamente"""
    app = create_app()
    
    with app.app_context():
        # Importar após o contexto da aplicação
        from src.application.services.simulation_service import SimulationService
        from src.infrastructure.repositories.product_repository import ProductRepository
        from src.infrastructure.repositories.simulation_repository import SimulationRepository
        
        # Criar instâncias dos repositórios
        product_repo = ProductRepository()
        simulation_repo = SimulationRepository()
        service = SimulationService(product_repo, simulation_repo)
        
        print("=== Teste da Lógica de Simulação ===")
        
        # Teste do controller com ambos os formatos
        from src.presentation.controllers.simulation_controller import SimulationController
        controller = SimulationController(service)
        
        # Simular request com formato PRICE
        print("\n1. Testando formato PRICE via controller:")
        try:
            # Simular o request.get_json()
            import json
            from unittest.mock import Mock
            from flask import Flask
            
            test_app = Flask(__name__)
            with test_app.test_request_context(
                '/simulacoes', 
                method='POST',
                json={"produtoId": 1, "valorEmprestimo": 10000, "numeroMeses": 12}
            ):
                response = controller.calculate()
                print(f"[OK] Controller funcionando - Status: {response.status_code}")
                
        except Exception as e:
            print(f"[ERRO] Erro no controller: {e}")
        
        # Teste direto do service
        print("\n2. Testando service diretamente:")
        try:
            data2 = {"produtoId": 1, "valorEmprestimo": 10000, "numeroMeses": 12}
            result2 = service.calculate_price_simulation(data2)
            print(f"[OK] Service - Produto: {result2.get('produto')}")
            print(f"Parcela: R$ {result2.get('parcelaMensal')}")
        except Exception as e:
            print(f"[ERRO] Erro no service: {e}")

if __name__ == "__main__":
    test_simulation_logic()