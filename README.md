# Backend Empréstimo Flask

API para simulador de empréstimos CAIXA desenvolvida em Python/Flask com MySQL.

## Funcionalidades

- CRUD de produtos de empréstimo
- Simulação de empréstimos com cálculos SAC e PRICE
- Histórico de simulações
- Relatórios de volume por data

## Tecnologias

- Python 3.8+
- Flask 3.0
- SQLAlchemy
- MySQL
- PyMySQL

## Configuração

1. Instalar dependências:
```bash
pip install -r requirements.txt
```

2. Configurar banco MySQL:
```sql
CREATE DATABASE caixa_emprestimos;
```

3. Configurar variáveis de ambiente no arquivo `.env`:
```
DATABASE_URL=mysql+pymysql://usuario:senha@localhost:3306/caixa_emprestimos
SECRET_KEY=sua-chave-secreta
```

4. Executar aplicação:
```bash
python server.py
```

## Endpoints

### Produtos
- `GET /produtos` - Listar todos os produtos
- `GET /produtos/{id}` - Buscar produto por ID
- `POST /produtos` - Criar novo produto
- `PUT /produtos/{id}` - Atualizar produto
- `DELETE /produtos/{id}` - Excluir produto

### Simulações
- `POST /simulacoes` - Calcular simulação
- `GET /simulacoes` - Listar simulações (paginado)
- `GET /simulacoes/volume/{data}` - Volume por data

## Estrutura do Projeto

```
src/
├── domain/
│   ├── entities/          # Entidades de domínio
│   └── services/          # Serviços de domínio
├── infrastructure/
│   ├── database/          # Modelos SQLAlchemy
│   └── repositories/      # Repositórios
├── application/
│   └── services/          # Serviços de aplicação
└── presentation/
    ├── controllers/       # Controladores
    └── routes/           # Rotas Flask
```