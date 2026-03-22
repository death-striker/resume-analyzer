"""Analysis result storage model."""
from sqlalchemy import Column, Integer, String, DateTime, JSON, func

from app.models.base import Base


class AnalysisResult(Base):
    """Stores resume analysis results including skills and scores."""

    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False, index=True)
    extracted_skills = Column(JSON, nullable=False, default=list)
    score = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
