from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

from app.config import settings
from app.db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)


class Health(BaseModel):
    status: str
    app: str


@app.get("/health")
def health() -> Health:
    return Health(status="ok", app=settings.app_name)
