from typing import Literal
from pydantic import BaseModel, Field
from app.schemas.base import CamelMode

from sqlmodel import SQLModel

Dificuldade = Literal["Fácil", "Médio", "Difícil"]

class Questao(SQLModel):
    # id: int
    enunciado: str
    alternativas: list[str]
    correta: int
    justificativa: str
    dificuldade: Dificuldade

class QuestaoCreate(Questao):
    material_id: int | None = Field(default=None, foreign_key="material.id")

class QuestaoRead(QuestaoCreate):
    pass

# valida o pedido de requisição POST
class GerarQuestoesRequest(CamelMode):
    dificuldade: Dificuldade
    quantidade: int = Field(default=2)

# o que será devolvido
class QuestaoGerada(BaseModel):
    enunciado: str
    alternativas: list[str]
    correta: int
    justificativa: str