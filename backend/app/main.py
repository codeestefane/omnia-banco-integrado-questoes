from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import configuracao
from app.routers import materiais
from app.routers import questoes
from app.routers import users
from app.routers import cadastrar
from app.routers import login 
from app.routers import provas

from app.core.database import create_db_and_tables

app = FastAPI(
    title="Omnia API",
    description="API de apoio à educação básica com geração de questões por IA",
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.add_middleware(
    CORSMiddleware,
    allow_origins=configuracao.origens_permitidas,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(materiais.router_materiais)
app.include_router(questoes.router_questoes)
app.include_router(cadastrar.router_cadastrar)
app.include_router(users.router_users)
app.include_router(login.router_login)
app.include_router(provas.router_provas)

@app.get("/")
def status():
    return {"status": "ok"}