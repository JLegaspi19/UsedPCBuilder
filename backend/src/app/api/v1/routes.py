from fastapi import APIRouter
from app.routes import parts, build_list  # Import from app.routes, NOT app.api.v1.routes

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(parts.api_router)
api_router.include_router(build_list.api_router)