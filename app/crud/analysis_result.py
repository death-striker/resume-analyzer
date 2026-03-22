"""Analysis result CRUD operations."""
from typing import Optional, List

from sqlalchemy.orm import Session

from app.models import analysis_result as models
from app.schemas import analysis_result as schemas


def create_analysis_result(
    db: Session, analysis_in: schemas.AnalysisResultCreate
) -> models.AnalysisResult:
    """Store a new analysis result."""
    result = models.AnalysisResult(**analysis_in.dict())
    db.add(result)
    db.commit()
    db.refresh(result)
    return result


def get_analysis_result(
    db: Session, result_id: int
) -> Optional[models.AnalysisResult]:
    """Retrieve analysis result by ID."""
    return db.query(models.AnalysisResult).filter(
        models.AnalysisResult.id == result_id
    ).first()


def get_analysis_results(
    db: Session, skip: int = 0, limit: int = 100
) -> List[models.AnalysisResult]:
    """List analysis results with pagination."""
    return db.query(models.AnalysisResult).offset(skip).limit(limit).all()


def get_analysis_by_filename(
    db: Session, filename: str
) -> List[models.AnalysisResult]:
    """Find analysis results by filename."""
    return db.query(models.AnalysisResult).filter(
        models.AnalysisResult.filename == filename
    ).all()


def delete_analysis_result(
    db: Session, result_id: int
) -> Optional[models.AnalysisResult]:
    """Delete an analysis result."""
    result = get_analysis_result(db, result_id)
    if result:
        db.delete(result)
        db.commit()
    return result
