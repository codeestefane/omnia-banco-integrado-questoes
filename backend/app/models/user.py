from app.schemas.user import UserInDB

from sqlmodel import Field

class User(UserInDB, table = True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    email: str = Field(index=True, unique=True)
    