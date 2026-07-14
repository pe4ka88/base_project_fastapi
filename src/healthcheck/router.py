from fastapi import APIRouter
from src.healthcheck.schemas import HealthcheckResponseSchema

healthcheck_router = APIRouter()


@healthcheck_router.get(
    "",
    description="Application status",
    response_model=HealthcheckResponseSchema,
)
async def get_healthcheck_status() -> HealthcheckResponseSchema:
    return HealthcheckResponseSchema()
