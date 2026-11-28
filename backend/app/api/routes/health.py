#Importando FastApi
#uma classe do FastAPI utilizada para agrupar endpoints relacionados.
from fastapi import APIRouter

#?
router = APIRouter()

#decorator Python. Ele registra a função seguinte como responsável por atender requisições HTTP GET no caminho /health


#def: declara uma função.
#health_check: nome da função.
@router.get("/health")
def health_check():
    return {"status": "ok"}