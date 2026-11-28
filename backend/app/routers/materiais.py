from fastapi import APIRouter, Depends, HTTPException

from app.crud.material import listar_materiais, buscar_material_id, adicionar_material

from app.services.login import get_current_active_user
from app.core.database import SessionDep
from app.schemas.material import MaterialCreate, MaterialRead

router_materiais = APIRouter(
    prefix="/materiais",
    tags=["Materiais"],
    dependencies=[Depends(get_current_active_user)],
)

@router_materiais.get("/", response_model=list[MaterialRead])
def listar(session: SessionDep):
    return listar_materiais(session)

@router_materiais.get("/{material_id}", response_model=MaterialRead)
def obter(session: SessionDep, material_id: int):
    material = buscar_material_id(session, material_id)

    if material is None: raise HTTPException(status_code=404, detail="Material não encontrado!")
    return material

@router_materiais.post("/", response_model=MaterialCreate)
def adicionar(session: SessionDep, novo_material: MaterialCreate):
    try:
        material_cadastrado = adicionar_material(session, novo_material)
    except:
        raise HTTPException(status_code=409, detail="Erro ao criar material!")
    
    return material_cadastrado
