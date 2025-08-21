# Deploy no Vercel

## Pré-requisitos

1. Conta no Vercel (https://vercel.com)
2. Banco PostgreSQL configurado (Neon, Supabase, etc.)
3. Vercel CLI instalado: `npm i -g vercel`

## Passos para Deploy

### 1. Configurar Variáveis de Ambiente no Vercel

No dashboard do Vercel, adicione as seguintes variáveis:

```
DATABASE_URL=postgresql+psycopg2://usuario:senha@host:porta/database
SECRET_KEY=sua-chave-secreta-segura
VERCEL=1
```

### 2. Deploy via CLI

```bash
# Login no Vercel
vercel login

# Deploy
vercel --prod
```

### 3. Deploy via GitHub

1. Conecte seu repositório ao Vercel
2. Configure as variáveis de ambiente no dashboard
3. O deploy será automático a cada push

### 4. Inicializar Banco de Dados

Após o primeiro deploy, execute uma vez:

```bash
python init_db.py
```

## Arquivos Importantes

- `main.py` - Ponto de entrada para o Vercel
- `vercel.json` - Configuração do Vercel
- `.vercelignore` - Arquivos ignorados no deploy
- `requirements.txt` - Dependências Python

## URLs dos Endpoints

Após o deploy, os endpoints estarão disponíveis em:

- `https://seu-app.vercel.app/produtos`
- `https://seu-app.vercel.app/simulacoes`