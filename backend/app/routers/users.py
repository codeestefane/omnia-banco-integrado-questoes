from fastapi import APIRouter, Depends, HTTPException

from app.schemas.user import UserInDB
from app.crud.user import listar_users, buscar_user_username
from app.services.login import get_current_active_user
from app.core.database import SessionDep

router_users = APIRouter(tags=["Users"])

router_users = APIRouter(
    prefix="/users",
    tags=["Users"],
    dependencies=[Depends(get_current_active_user)],
)

@router_users.get("/", response_model=list[UserInDB])
def listar(session: SessionDep):
    return listar_users(session)

@router_users.get("/{username}", response_model=UserInDB)
def obter(session: SessionDep, username: str):
    user = buscar_user_username(session, username)
    if user is None: raise HTTPException(status_code=404, detail="Usuário não encontrado!")
    return user
