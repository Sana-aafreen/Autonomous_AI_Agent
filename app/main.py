from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import router
from app.core.config import settings
from app.database.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Autonomous AI Agent API",
    lifespan=lifespan
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Autonomous AI Agent is running."
    }