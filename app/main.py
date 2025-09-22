from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.api.routes.auth import router as auth_router
from app.api.routes.notes import router as notes_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup logic
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield  # 👈 FastAPI runs the app while this is open

    # shutdown logic
    await engine.dispose()

app = FastAPI(lifespan=lifespan)


app.include_router(auth_router)
app.include_router(notes_router)
