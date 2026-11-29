from sqlmodel import JSON, Column, Field

from app.schemas.questao import QuestaoCreate

class QuestaoIA(QuestaoCreate, table = True):
    id: int | None = Field(default=None, primary_key=True)
    alternativas: list[str] = Field(default_factory=list, sa_column=Column(JSON))
    dificuldade: str