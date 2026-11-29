from typing import Annotated
from fastapi import Depends
from sqlmodel import SQLModel, create_engine, Session

from app.config import configuracao

url = configuracao.database_url
connect_args = {"check_same_thread": False} if url.startswith("sqlite") else {}
engine = create_engine(url, connect_args=connect_args, pool_pre_ping=True, pool_recycle=3600)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]
