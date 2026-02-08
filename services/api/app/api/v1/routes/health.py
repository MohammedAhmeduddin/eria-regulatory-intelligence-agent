# services/api/app/api/v1/routes/health.py

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health():
    return {"status": "ok", "service": "api", "app": settings.app_name, "env": settings.env}
