"""Resume Analyzer FastAPI application entry point."""
from fastapi import FastAPI

from app.database.session import get_engine
from app.models.base import Base
from app.routers import resume as resume_router

app = FastAPI(
    title="Resume Analyzer",
    version="1.0.0",
    description="AI-powered resume analysis and scoring",
)

app.include_router(
    resume_router.router,
    prefix="/api/v1/resumes",
    tags=["resumes"],
)


@app.on_event("startup")
def initialize_database() -> None:
    """Create database tables on application startup."""
    engine = get_engine()
    Base.metadata.create_all(bind=engine)


@app.get("/", tags=["health"])
def health_check() -> dict[str, str]:
    """Service health check endpoint."""
    return {"status": "ok", "service": "resume-analyzer"}
