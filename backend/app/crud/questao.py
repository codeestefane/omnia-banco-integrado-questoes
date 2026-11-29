from typing import Annotated

from fastapi import Query
from sqlmodel import Session, select

from app.models.questaoIA import QuestaoIA
from app.schemas.questao import Questao, QuestaoCreate

def adicionar_questaoIA(session: Session, nova_questao: QuestaoCreate) ->  QuestaoCreate:
    db_questao = QuestaoIA.model_validate(nova_questao)
    session.add(db_questao)
    session.commit()
    session.refresh(db_questao)

    return db_questao

def listar_questoesIA(
        session: Session,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100,
) -> list[QuestaoIA]:
    questoes = session.exec(select(QuestaoIA).offset(offset).limit(limit)).all()
    return questoes

def buscar_questoesIA_material_id(
        session: Session,
        id_material: str,
    ) -> list[QuestaoIA] | None:
    return session.exec(select(QuestaoIA).where(QuestaoIA.material_id == int(id_material))).all()