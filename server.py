import os
import sys

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8081))
    print(f"API rodando em http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)