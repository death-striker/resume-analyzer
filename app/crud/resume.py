"""Resume CRUD operations."""
from typing import Optional, List

from sqlalchemy.orm import Session

from app.models import resume as models
from app.schemas import resume as schemas


def create_resume(db: Session, resume_in: schemas.ResumeCreate) -> models.Resume:
    """Create and store a new resume record."""
    resume = models.Resume(**resume_in.dict())
    db.add(resume)
    db.commit()
    db.refresh(resume)
    return resume


def get_resume(db: Session, resume_id: int) -> Optional[models.Resume]:
    """Retrieve a resume by ID."""
    return db.query(models.Resume).filter(models.Resume.id == resume_id).first()


def get_resumes(
    db: Session, skip: int = 0, limit: int = 100
) -> List[models.Resume]:
    """List resumes with pagination."""
    return db.query(models.Resume).offset(skip).limit(limit).all()


def update_resume(
    db: Session, resume_id: int, resume_in: schemas.ResumeUpdate
) -> Optional[models.Resume]:
    """Update a resume record."""
    resume = get_resume(db, resume_id)
    if not resume:
        return None
    
    for field, value in resume_in.dict(exclude_unset=True).items():
        setattr(resume, field, value)
    
    db.commit()
    db.refresh(resume)
    return resume


def delete_resume(db: Session, resume_id: int) -> Optional[models.Resume]:
    """Delete a resume record."""
    resume = get_resume(db, resume_id)
    if not resume:
        return None
    db.delete(resume)
    db.commit()
    return resume
