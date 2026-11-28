
from fastapi import FastAPI

from app.core.config import get_settings
from app.api.routes.health import router as health_router

# Recupera as configurações centralizadas.
settings = get_settings()

# Instancia a aplicação utilizando as configurações.
app = FastAPI(
    title=settings.app_name,
    description="API for the LinkedIn AI Agent application",
    version="0.1.0",
    debug=settings.debug,
)

app.include_router(health_router)
