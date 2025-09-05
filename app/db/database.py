from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from ..cores.config import settings

# Buat engine asinkron ke CockroachDB
engine = create_async_engine(
    settings.DATABASE_URL,
    connect_args={
        "server_settings": {
            "application_name": "rancang-ajar",
        }
    }
)

# Buat session maker yang akan kita gunakan untuk membuat sesi baru
AsyncSessionLocal = async_sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    class_=AsyncSession
)

# Base class untuk model SQLAlchemy kita
Base = declarative_base()

# Dependency untuk mendapatkan sesi database di setiap request
async def get_db_session() -> AsyncSession: # type: ignore
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
