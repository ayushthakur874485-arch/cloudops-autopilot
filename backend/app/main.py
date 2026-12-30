
from fastapi import FastAPI

from app.core.config import settings
from app.api.routes import health, system, aws

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered Cloud Operations Platform for SaaS companies",
    version=settings.APP_VERSION
)

app.include_router(system.router)
app.include_router(health.router)
app.include_router(aws.router)
