# services/api/app/main.py
from fastapi import FastAPI

from app.api.v1.router import router as v1_router
from app.core.config import settings
from app.core.logging import setup_logging


def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title=settings.app_name)

    app.include_router(v1_router, prefix=settings.api_v1_prefix)


    @app.get("/health", tags=["health"])
    def root_health():
        return {"status": "ok", "service": "api", "app": settings.app_name, "env": settings.env}


    return app


app = create_app()
