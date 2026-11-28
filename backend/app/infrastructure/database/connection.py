
from sqlalchemy import create_engine

from app.core.config import get_settings

settings = get_settings() #Cria o mecanismo de conexão do SQLAlchemy. Ele será responsável por administrar as conexões utilizadas pela aplicação.

engine = create_engine(
    settings.database_url, #Obtém a URL centralizada que configuramos no .env.
    pool_pre_ping=True, #Faz uma verificação da conexão antes de reutilizar uma conexão do pool. Isso ajuda a evitar problemas com conexões que foram encerradas pelo servidor.
)
