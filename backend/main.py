"""Application entry point — assembles middleware, routes, and error handlers."""

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.core.logging import get_logger
from app.api.routes import router, health_router

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Smart Resume Analyzer | env=%s port=%s", settings.APP_ENV, settings.APP_PORT)
    yield
    logger.info("Shutting down Smart Resume Analyzer")


app = FastAPI(
    title="Smart Resume Analyzer",
    description="Upload a resume PDF → AI extracts skills, experience, gaps. Paste a job description → AI scores the match and suggests improvements.",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(health_router)
app.include_router(router, prefix="/api/v1")


# Global exception handler — never leak raw errors to client
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error("Unhandled exception: %s", str(exc), exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"status": "error", "message": "An unexpected error occurred", "data": None},
    )
