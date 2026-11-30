# Omnia - Banco Integrado de Questões

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-orange)
![Next.js](https://img.shields.io/badge/Next.js-16.4.6-black?logo=nextdotjs)
![FastAPI](https://img.shields.io/badge/FastAPI-0.165.0-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python)

O **Omnia** é uma plataforma educacional para apoiar a educação básica. A aplicação reúne materiais didáticos, autenticação de usuários, questões geradas por IA e consultas a provas e simulados do ENEM.

## O que o projeto faz

- apresenta materiais didáticos organizados por ano escolar, disciplina e tema;
- exibe o conteúdo de estudo e um vídeo associado;
- permite cadastro e autenticação de usuários com token JWT;
- gera questões de múltipla escolha com o Google Gemini;
- salva materiais, usuários e questões geradas em um banco SQL configurável;
- lista provas do ENEM por ano e área;
- monta simulados aleatórios a partir das questões disponíveis na API pública do ENEM.

## Por que o projeto é útil

- concentra materiais e exercícios em uma única interface;
- facilita a revisão por disciplina, tema e etapa escolar;
- oferece níveis fácil, médio e difícil na geração de questões;
- usa uma API separada da interface web, permitindo manutenção e evolução independentes;
- fornece documentação interativa dos endpoints pelo FastAPI.

## Tecnologias

### Backend

- Python 3.11 ou superior;
- FastAPI e Uvicorn;
- SQLModel; SQLite por padrão e PostgreSQL quando configurado;
- JWT com PyJWT e hashes de senha com pwdlib;
- Google Gen AI SDK;
- HTTPX para consulta à API do ENEM.

### Frontend

- Next.js 16;
- React 19;
- TypeScript;
- Tailwind CSS;
- React Select e React Toastify.

## Estrutura do projeto

```text
.
├── backend/
│   ├── app/
│   │   ├── core/          # engine e sessão do banco configurado
│   │   ├── crud/          # operações de banco
│   │   ├── models/        # tabelas SQLModel
│   │   ├── routers/       # rotas da API
│   │   ├── schemas/       # entrada e saída dos dados
│   │   ├── services/      # autenticação, Gemini e ENEM
│   │   ├── config.py
│   │   └── main.py
│   └── requirements.txt
├── frontend/
│   ├── app/
│   ├── public/
│   ├── package.json
│   └── package-lock.json
└── README.md
```

O backend oferece cadastro e login, consulta de materiais, geração de questões e acesso a provas e simulados do ENEM. Os endpoints e modelos de requisição podem ser consultados na documentação interativa do FastAPI em `/docs` ou `/redoc`.

## Como começar

### Requisitos

- Python 3.11 ou superior;
- Node.js 20.9 ou superior;
- npm;
- chave da API do Google Gemini para gerar questões.

### 1. Configure o backend

Em um terminal, a partir da raiz do projeto:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Configure as variáveis no mesmo terminal do backend:

```powershell
$env:GEMINI_API_KEY = "sua_chave_aqui"
$env:GEMINI_MODEL = "gemini-3.8-flash"
$env:CORS_ORIGINS = "http://localhost:3000"
$env:DATABASE_URL = "sqlite:///database.db"
$env:SECRET_KEY = "uma_chave_longa_e_secreta"
$env:ALGORITHM = "HS256"
$env:ACCESS_TOKEN_EXPIRE_MINUTES = "60"
```

Substitua os valores de exemplo. Use uma chave JWT longa e aleatória; `GEMINI_API_KEY` é necessária apenas para gerar questões.

Esse endereço usa SQLite local. Para conectar a um PostgreSQL, substitua `DATABASE_URL` por:

```powershell
$env:DATABASE_URL = "postgresql+psycopg2://usuario:senha@host:5432/banco"
```

Para permitir outras origens do frontend, informe-as em `CORS_ORIGINS`, separadas por vírgula:

```powershell
$env:CORS_ORIGINS = "http://localhost:3000,https://seu-front.onrender.com"
```

Inicie a API:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Ao iniciar, o backend cria as tabelas no banco selecionado por `DATABASE_URL`. Se a variável não for definida, usa SQLite e cria `database.db` em tempo de execução dentro do diretório `backend`; esse arquivo não faz parte da estrutura versionada do projeto. Um banco novo começa sem materiais: cadastre um material usando uma conta autenticada antes de gerar questões.

- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 2. Configure o frontend

Em outro terminal:

```powershell
cd frontend
npm install
```

A interface fica disponível em `http://localhost:3000`.

O endereço da API é definido pela variável `NEXT_PUBLIC_API_URL`. Para desenvolvimento local, configure-a no terminal antes de iniciar o frontend:

```powershell
$env:NEXT_PUBLIC_API_URL = "http://127.0.0.1:8000"
npm run dev
```

## Exemplos de uso

### Verificar o estado da API

```powershell
curl.exe http://localhost:8000/
```

### Cadastrar e autenticar

```powershell
curl.exe -X POST "http://localhost:8000/cadastrar/" `
  -H "Content-Type: application/json" `
  -d '{"username":"aluno","email":"aluno@example.com","full_name":"Aluno","password":"senha123"}'
```

```powershell
curl.exe -X POST "http://localhost:8000/token" `
  -H "Content-Type: application/x-www-form-urlencoded" `
  -d "username=aluno&password=senha123"
```

Use o valor `access_token` recebido no header das requisições protegidas:

```text
Authorization: Bearer seu_token_aqui
```

### Listar materiais

```powershell
curl.exe http://localhost:8000/materiais/ `
  -H "Authorization: Bearer seu_token_aqui"
```

### Cadastrar um material

Use o token obtido no login. A resposta inclui o ID do material:

```powershell
curl.exe -X POST "http://localhost:8000/materiais/" `
  -H "Authorization: Bearer seu_token_aqui" `
  -H "Content-Type: application/json" `
  -d '{"anoEscolar":"8º ano","disciplina":"Ciências","tema":"Ecossistemas","conteudo":"Texto do material didático.","videoUrl":""}'
```

### Gerar questões

Envie uma quantidade entre 1 e 10 e uma das dificuldades disponíveis:

```powershell
curl.exe -X POST "http://localhost:8000/questoes?material_id=ID_DO_MATERIAL" `
  -H "Authorization: Bearer seu_token_aqui" `
  -H "Content-Type: application/json" `
  -d '{"dificuldade":"Médio","quantidade":5}'
```

Substitua `ID_DO_MATERIAL` pelo ID retornado ao cadastrar o material.

Valores válidos para `dificuldade`:

- `Fácil`
- `Médio`
- `Difícil`

Cada questão gerada contém enunciado, quatro alternativas, índice da resposta correta e justificativa.

### Consultar provas e gerar simulados do ENEM

```powershell
curl.exe http://localhost:8000/provas/enem
```

### Gerar um simulado

```powershell
curl.exe "http://localhost:8000/provas/enem/simulado?area=linguagens&quantidade=10"
```

## Validação

No backend:

```powershell
cd backend
python -m compileall app
```

No frontend:

```powershell
cd frontend
npm run lint
npm run build
```

## Observações

- a geração de questões exige `GEMINI_API_KEY`;
- sem a chave, o endpoint de geração retorna HTTP 503;
- o limite diário da chave do Gemini pode produzir HTTP 429;
- provas e questões do ENEM são obtidas da API pública [api.enem.dev](https://api.enem.dev/v1), portanto esses recursos dependem de conexão externa;
- a persistência usa o banco selecionado por `DATABASE_URL` (SQLite por padrão; PostgreSQL se configurado);
- não compartilhe nem versione chaves de API, segredos JWT ou outras credenciais.
