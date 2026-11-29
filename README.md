# Omnia - Banco Integrado de Questões

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-orange)
![Next.js](https://img.shields.io/badge/Next.js-16.4.6-black?logo=nextdotjs)
![FastAPI](https://img.shields.io/badge/FastAPI-0.162.5-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python)

O **Omnia** é uma plataforma educacional para apoiar a educação básica. A aplicação reúne materiais didáticos, autenticação de usuários, questões geradas por IA e consultas a provas e simulados do ENEM.

## O que o projeto faz

- apresenta materiais didáticos organizados por ano escolar, disciplina e tema;
- exibe o conteúdo de estudo e um vídeo associado;
- permite cadastro e autenticação de usuários com token JWT;
- gera questões de múltipla escolha com o Google Gemini;
- salva materiais, usuários e questões geradas em um banco SQLite;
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

- Python 3.10 ou superior;
- FastAPI e Uvicorn;
- SQLModel e SQLite;
- JWT com python-jose/PyJWT;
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
│   │   ├── core/          # conexão e sessão do SQLite
│   │   ├── crud/          # operações de banco
│   │   ├── models/        # tabelas SQLModel
│   │   ├── routers/       # rotas da API
│   │   ├── schemas/       # entrada e saída dos dados
│   │   ├── services/      # autenticação, Gemini e ENEM
│   │   ├── config.py
│   │   └── main.py
│   ├── database.db        # banco SQLite local
│   ├── .env.example
│   └── requirements.txt
├── frontend/
│   ├── app/
│   ├── public/
│   ├── .env
│   ├── package.json
│   └── package-lock.json
├── .gitignore
└── README.md
```

## API

### Recursos principais

| Método | Endpoint | Autenticação | Descrição |
| --- | --- | --- | --- |
| `GET` | `/` | Não | verifica se a API está ativa |
| `POST` | `/cadastrar/` | Não | cadastra um usuário |
| `POST` | `/token` | Não | autentica e devolve um token JWT |
| `GET` | `/users/me/` | Sim | retorna o usuário autenticado |
| `GET` | `/users/` | Sim | lista os usuários |
| `GET` | `/users/{username}` | Sim | busca um usuário pelo nome |
| `GET` | `/materiais/` | Sim | lista os materiais didáticos |
| `POST` | `/materiais/` | Sim | cadastra um material |
| `GET` | `/materiais/{material_id}` | Sim | obtém um material pelo ID |
| `POST` | `/questoes?material_id={id}` | Sim | gera questões com IA |
| `GET` | `/questoes` | Sim | lista as questões geradas |
| `GET` | `/questoes/{material_id}` | Sim | lista questões de um material |
| `POST` | `/questoes-gerar` | Sim | salva uma questão informada |
| `GET` | `/provas/enem` | Não | lista provas disponíveis por ano e área |
| `GET` | `/provas/enem/{ano}/{area}` | Não | busca uma prova específica |
| `GET` | `/provas/enem/simulado?area={area}&quantidade={n}` | Não | gera um simulado |

Áreas aceitas para provas e simulados:

- `linguagens`
- `ciencias-humanas`
- `ciencias-natureza`
- `matematica`

A documentação interativa fica disponível em `/docs` e a documentação alternativa em `/redoc`.

## Como começar

### Requisitos

- Python 3.10 ou superior;
- Node.js 20 ou superior;
- npm;
- chave da API do Google Gemini para gerar questões.

### 1. Configure o backend

Em um terminal, a partir da raiz do projeto:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy .env.example .env
```

Edite `backend/.env`:

```env
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-3.8-flash
CORS_ORIGINS=http://localhost:3000

SECRET_KEY=uma_chave_longa_e_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Para permitir outra origem do frontend, inclua-a em `CORS_ORIGINS`, separando os endereços por vírgula:

```env
CORS_ORIGINS=http://localhost:3000,https://seu-front.onrender.com
```

Inicie a API:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Ao iniciar, o backend cria as tabelas no arquivo `backend/database.db`, caso elas ainda não existam.

- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 2. Configure o frontend

Em outro terminal:

```powershell
cd frontend
npm install
npm run dev
```

A interface fica disponível em `http://localhost:3000`.

O endereço da API é definido por `NEXT_PUBLIC_API_URL`. O projeto inclui um arquivo `.env` que aponta para a API publicada. Para desenvolvimento local, substitua o valor em `frontend/.env` por:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

## Exemplos de uso

### Verificar o estado da API

```powershell
curl http://localhost:8000/
```

### Cadastrar e autenticar

```powershell
curl -X POST "http://localhost:8000/cadastrar/" `
  -H "Content-Type: application/json" `
  -d '{\"username\":\"aluno\",\"email\":\"aluno@example.com\",\"full_name\":\"Aluno\",\"password\":\"senha123\"}'
```

```powershell
curl -X POST "http://localhost:8000/token" `
  -H "Content-Type: application/x-www-form-urlencoded" `
  -d "username=aluno&password=senha123"
```

Use o valor `access_token` recebido no header das requisições autenticadas:

```text
Authorization: Bearer seu_token_aqui
```

### Listar materiais

```powershell
curl http://localhost:8000/materiais/ `
  -H "Authorization: Bearer seu_token_aqui"
```

### Gerar questões

Envie uma quantidade entre 1 e 10 e uma das dificuldades disponíveis:

```powershell
curl -X POST "http://localhost:8000/questoes?material_id=1" `
  -H "Authorization: Bearer seu_token_aqui" `
  -H "Content-Type: application/json" `
  -d '{\"dificuldade\":\"Médio\",\"quantidade\":5}'
```

Valores válidos para `dificuldade`:

- `Fácil`
- `Médio`
- `Difícil`

Cada questão gerada contém enunciado, quatro alternativas, índice da resposta correta e justificativa.

### Consultar uma prova do ENEM

```powershell
curl http://localhost:8000/provas/enem/2023/matematica
```

### Gerar um simulado

```powershell
curl "http://localhost:8000/provas/enem/simulado?area=linguagens&quantidade=10"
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
- as questões do ENEM são obtidas em tempo real da API pública [api.enem.dev](https://api.enem.dev/v1);
- os dados locais são persistidos em `backend/database.db`;
- a chave JWT e as demais configurações sensíveis devem permanecer no arquivo `.env`, não sendo enviadas ao repositório.
