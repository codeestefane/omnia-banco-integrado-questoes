from typing import Annotated

from fastapi import Query
from sqlmodel import Session, select

from app.models.material import Material
from app.schemas.material import MaterialBase


def adicionar_material(session: Session, novo_material: MaterialBase) -> Material:
    db_material = Material.model_validate(novo_material)
    session.add(db_material)
    session.commit()
    session.refresh(db_material)

    return db_material

def listar_materiais(
        session: Session,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100,
) -> list[Material]:
    materiais = session.exec(select(Material).offset(offset).limit(limit)).all()
    return materiais

def buscar_material_id(
        session: Session,
        id_material: str,
    ) -> Material | None:
    return session.exec(select(Material).where(Material.id == int(id_material))).first()