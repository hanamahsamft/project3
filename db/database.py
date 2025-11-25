from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.engine import URL
from Base.base import BaseModel

POSTGRES_USER = "postgres"
POSTGRES_PASSWORD = "$7280Hhmrs"
POSTGRES_DB = "school"
POSTGRES_HOST = "localhost"
POSTGRES_PORT = 5432

DATABASE_URL = URL.create(
    drivername="postgresql+asyncpg",
    username=POSTGRES_USER,
    password=POSTGRES_PASSWORD,
    host=POSTGRES_HOST,
    port=POSTGRES_PORT,
    database=POSTGRES_DB,
)

engine = create_async_engine(
    DATABASE_URL,
    echo=True,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession,
)


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.create_all)


# مهم: نام تابع باید get_db باشد تا با routeها سازگار باشد
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
