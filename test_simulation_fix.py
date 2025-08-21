#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import json

BASE_URL = "http://localhost:5000"

def test_simulation_formats():
    """Testa os dois formatos de simulação"""
    print("=== Testando Simulações Corrigidas ===")
    
    # Teste 1: Formato original (SAC e PRICE)
    print("\n1. Testando formato original (valorDesejado/prazo):")
    simulation_data_1 = {
        "valorDesejado": 10000,
        "prazo": 12
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/simulacoes",
            json=simulation_data_1,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Sucesso - ID: {result.get('idSimulacao')}")
            print(f"Produto: {result.get('produto', {}).get('nome')}")
            print(f"Tipos: {[r['tipo'] for r in result.get('resultadoSimulacao', [])]}")
        else:
            print(f"❌ Erro: {response.text}")
    except Exception as e:
        print(f"❌ Erro de conexão: {e}")
    
    # Teste 2: Formato específico PRICE
    print("\n2. Testando formato PRICE (produtoId/valorEmprestimo/numeroMeses):")
    simulation_data_2 = {
        "produtoId": 1,
        "valorEmprestimo": 10000,
        "numeroMeses": 12
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/simulacoes/price",
            json=simulation_data_2,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Sucesso - Produto: {result.get('produto')}")
            print(f"Parcela mensal: R$ {result.get('parcelaMensal')}")
            print(f"Valor total: R$ {result.get('valorTotalComJuros')}")
            print(f"Memória de cálculo: {len(result.get('memoriaCalculo', []))} parcelas")
        else:
            print(f"❌ Erro: {response.text}")
    except Exception as e:
        print(f"❌ Erro de conexão: {e}")

if __name__ == "__main__":
    test_simulation_formats()