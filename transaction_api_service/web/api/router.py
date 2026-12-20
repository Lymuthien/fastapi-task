from fastapi.routing import APIRouter

from transaction_api_service.web.api import monitoring

api_router = APIRouter()
api_router.include_router(monitoring.router)
