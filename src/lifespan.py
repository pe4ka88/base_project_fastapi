from contextlib import asynccontextmanager

from fastapi import FastAPI
from src.core.loggers import set_logging


@asynccontextmanager
async def app_lifespan(app: FastAPI):
    set_logging()
    yield
