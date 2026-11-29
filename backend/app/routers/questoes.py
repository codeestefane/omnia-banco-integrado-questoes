from typing import Annotated
from fastapi import APIRouter, HTTPException, Depends

from app.schemas.questao import Questao, GerarQuestoesRequest, QuestaoRead, QuestaoCreate
from app.crud.material import buscar_material_id
from app.services.gemini import IAErro, IAIndisponivel, IACotaExcedida, QuantidadeErro, gerar_questoes

from app.schemas.user import UserInDB
from app.services.login import get_current_active_user
from app.core.database import SessionDep

from app.crud.questao import buscar_questoesIA_material_id, listar_questoesIA, adicionar_questaoIA

router_questoes = APIRouter(
    tags=["Questões (IA)"],
    dependencies=[Depends(get_current_active_user)]
)

@router_questoes.post("/questoes", response_model=list[Questao])
def gerar(session: SessionDep, material_id: int, dados: GerarQuestoesRequest):
    material = buscar_material_id(session, material_id)
    if material is None:
        raise HTTPException(status_code=404, detail="Material não encontrado!")
    try:
        return gerar_questoes(session, material, dados.dificuldade, dados.quantidade)
    except IACotaExcedida:
        raise HTTPException(status_code=429, detail="O limite diário de uso da IA foi atingido. Tente novamente mais tarde.")
    except IAIndisponivel:
        raise HTTPException(status_code=503, detail="Serviço de IA não configurado!")
    except IAErro:
        raise HTTPException(status_code=502, detail="Não foi possível gerar as questões com a IA!") # é mais dificil de verificar o erro, por isso (e)
    except QuantidadeErro:
        raise HTTPException(status_code=422, detail="Por favor, insira uma quantidade válida!")

@router_questoes.get("/questoes", response_model=list[QuestaoRead])
def listar(session: SessionDep):
    return listar_questoesIA(session)

@router_questoes.get("/questoes/{material_id}", response_model=list[QuestaoRead])
def obter(session: SessionDep, material_id: int):
    questoes = buscar_questoesIA_material_id(session, material_id)

    if questoes is None: raise HTTPException(status_code=404, detail="Não foram geradas questões para esse material!")
    return questoes

@router_questoes.post("/questoes-gerar", response_model=QuestaoCreate)
def adicionar(session: SessionDep, nova_questao: QuestaoCreate):
    try:
        questao_cadastrada = adicionar_questaoIA(session, nova_questao)
    except:
        raise HTTPException(status_code=409, detail="Erro ao salvar questão gerada!")
    
    return questao_cadastrada