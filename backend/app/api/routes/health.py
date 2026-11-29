#Importando FastApi
#uma classe do FastAPI utilizada para agrupar endpoints relacionados.
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db

#O APIRouter permite agrupar endpoints relacionados em módulos separados.
router = APIRouter()

#decorator Python. Ele registra a função seguinte como responsável por atender requisições HTTP GET no caminho /health


#def: declara uma função.
#health_check: nome da função.
@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.get("/health/database")
def database_health_check(
    #Injeção de Dependência
    #db: nome da variável que receberá a sessão.
    #Session: indica o tipo do objeto esperado.
    #Annotated: permite associar metadados ao tipo.
    #Depends(get_db): informa ao FastAPI que ele deve executar get_db() para fornecer essa dependência.
    db: Annotated[Session, Depends(get_db)],
):
    db.execute(text("SELECT 1"))

    return {
        "status": "ok",
        "database": "connected",
    }
