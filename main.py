from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_tables, delete_tables, new_session  # Импортируем нужные функции
from router import router as tasks_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    print("База очищена")
    await create_tables()
    print("База готова к работе")
    yield
    print("Выключение")

app = FastAPI(lifespan=lifespan)
app.include_router(tasks_router)

# Ваши остальные эндпоинты...