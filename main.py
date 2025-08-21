import os
import sys

# Adicionar o diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import create_app

app = create_app()

# Para o Vercel, a aplicação deve estar disponível como 'app'
if __name__ == '__main__':
    app.run()