from typing import Annotated

from fastapi import Query
from sqlmodel import select

from app.models.user import User, UserInDB
from app.core.database import Session

class UsernameErro(Exception):
    pass

class EmailErro(Exception):
    pass

def listar_users(
        session: Session,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100,
) -> list[User]:
    users = session.exec(select(User).offset(offset).limit(limit)).all()
    return users

def buscar_user_username(
        session: Session,
        username: str
    ) -> User | None:
    return session.exec(select(User).where(User.username == username)).first()

def buscar_user_email(
        session: Session,
        email: str
    ) -> User | None:
    return session.exec(select(User).where(User.email == email)).first()

def adicionar_user(session: Session, novo_user: UserInDB) -> bool:
    if buscar_user_username(session, novo_user.username):
            raise UsernameErro("Username já está sendo utilizado por outro usuário!")
    
    if buscar_user_email(session, novo_user.email):
        raise EmailErro("Esse e-mail já foi cadastrado por outro usuário!")
    
    db_user = User.model_validate(novo_user)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return True
