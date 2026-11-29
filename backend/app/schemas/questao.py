from typing import Literal
from pydantic import BaseModel, Field
from app.schemas.base import CamelMode

from sqlmodel import SQLModel, Field as SQLField

Dificuldade = Literal["Fácil", "Médio", "Difícil"]

class Questao(SQLModel):
    # id: int
    enunciado: str
    alternativas: list[str]
    correta: int
    justificativa: str
    dificuldade: Dificuldade

class QuestaoCreate(Questao):
    material_id: int | None = SQLField(default=None, foreign_key="material.id")
    user_id: int | None = SQLField(default=None, foreign_key="user.id")

class QuestaoRead(QuestaoCreate):
    pass

class QuestaoResposta(Questao):
    ja_salva: bool = False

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