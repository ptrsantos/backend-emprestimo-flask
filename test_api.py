# Script de teste da API de empréstimos
# Testa os endpoints de produtos e simulações
import requests
import json

# URL base da API (ajustada para porta 8081)
BASE_URL = "http://localhost:8081"

def test_products():
    """Testa os endpoints de produtos"""
    print("=== Testando Produtos ===")
    
    # Listar todos os produtos disponíveis
    response = requests.get(f"{BASE_URL}/produtos")
    print(f"GET /produtos: {response.status_code}")
    if response.status_code == 200:
        products = response.json()
        print(f"Produtos encontrados: {len(products)}")
        if products:
            print(f"Primeiro produto: {products[0]}")
    
    # Buscar produto específico por ID
    response = requests.get(f"{BASE_URL}/produtos/1")
    print(f"GET /produtos/1: {response.status_code}")
    if response.status_code == 200:
        print(f"Produto 1: {response.json()}")

def test_simulation():
    """Testa o endpoint de simulação de empréstimo"""
    print("\n=== Testando Simulação ===")
    
    # Dados para simulação de empréstimo
    simulation_data = {
        "produtoId": 1,        # ID do produto de empréstimo
        "valorDesejado": 10000, # Valor solicitado em reais
        "prazo": 12            # Prazo em meses
    }
    
    # Enviar requisição de simulação
    response = requests.post(
        f"{BASE_URL}/simulacoes",
        json=simulation_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"POST /simulacoes: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"ID Simulação: {result['idSimulacao']}")
        print(f"Produto: {result['produto']['nome']}")
        print(f"Tipos de cálculo: {len(result['resultadoSimulacao'])}")
    else:
        print(f"Erro: {response.text}")

def test_simulation_list():
    """Testa o endpoint de listagem de simulações"""
    print("\n=== Testando Lista de Simulações ===")
    
    # Listar simulações com paginação
    response = requests.get(f"{BASE_URL}/simulacoes")
    print(f"GET /simulacoes: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Total de simulações: {result.get('totalRegistros', 0)}")

# Execução dos testes
if __name__ == "__main__":
    try:
        test_products()      # Testa endpoints de produtos
        test_simulation()    # Testa simulação de empréstimo
        test_simulation_list() # Testa listagem de simulações
        print("\n✅ Testes concluídos!")
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar à API. Verifique se ela está rodando.")
    except Exception as e:
        print(f"❌ Erro durante os testes: {e}")