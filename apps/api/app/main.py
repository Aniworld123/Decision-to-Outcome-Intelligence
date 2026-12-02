from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import Base, engine
from app.routes.decisions import router as decisions_router
from app.routes.health import router as health_router
from app.settings import settings


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Convenience for the local MVP only. Production deployments must use
    # reviewed, versioned database migrations before accepting traffic.
    if settings.auto_create_schema and settings.environment == "development":
        Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.2.0",
    description="Decision-to-Outcome Intelligence API",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-Request-ID"],
)

app.include_router(health_router, tags=["health"])
app.include_router(decisions_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
async def root() -> dict[str, str]:
    return {
        "name": settings.app_name,
        "version": "0.2.0",
        "status": "decision-ledger-mvp",
        "docs": "/docs",
    }
