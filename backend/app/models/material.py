from sqlmodel import Field

from app.schemas.material import MaterialBase

class Material(MaterialBase, table = True):
    id: int | None = Field(default=None, primary_key=True)