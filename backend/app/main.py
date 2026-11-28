from fastapi import FastAPI #Importa a classe responsável por criar a aplicação HTTP.

from app.api.routes.health import router as health_router

#Os argumentos title, description e version são metadados utilizados, entre outras coisas, na documentação automática da API.
app = FastAPI(
    title="LinkedIn AI Agent",
    description="API for the LinkedIn AI Agent application",
    version="0.1.0",
)

app.include_router(health_router)