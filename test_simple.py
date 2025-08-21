#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import create_app

def test_endpoint():
    app = create_app()
    
    with app.test_client() as client:
        # Teste exato do formato mencionado
        data = {
            "produtoId": 1, 
            "valorEmprestimo": 10000, 
            "numeroMeses": 12
        }
        
        response = client.post('/simulacoes/', json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.get_json()}")

if __name__ == "__main__":
    test_endpoint()