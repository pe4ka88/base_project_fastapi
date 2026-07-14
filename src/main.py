import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config import settings
from src.healthcheck.router import healthcheck_router
from src.lifespan import app_lifespan
from src.middleware import LoggingMiddleware

app = FastAPI(
    debug=settings.debug,
    lifespan=app_lifespan,
)


app.include_router(
    healthcheck_router, prefix="/healthcheck", tags=["Healthcheck"]
)
# app.include_router(tasks_router)

app.add_middleware(LoggingMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
