from sqlmodel import SQLModel

class MaterialBase(SQLModel):
    anoEscolar: str
    disciplina: str
    tema: str
    conteudo: str
    videoUrl: str = ""

class MaterialCreate(MaterialBase):
    pass

class MaterialRead(MaterialBase):
    id: int
