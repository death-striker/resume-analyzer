"""Resume API endpoints."""
import os
import tempfile
from typing import List

import aiofiles
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status, Request
from sqlalchemy.orm import Session

from app.crud import resume as crud_resume
from app.database.session import get_db
from app.schemas import resume as schemas
from app.services.analyzer import analyze_resume_text
from app.services.file_validator import validate_pdf_file
from app.services.pdf_extractor import extract_text_from_pdf
from app.services.rate_limiter import RateLimiter
from app.services.suggestions import generate_score_message, generate_suggestions
from app.utils.text_processing import calculate_resume_score, extract_skills

router = APIRouter()


@router.post("/", response_model=schemas.Resume, status_code=status.HTTP_201_CREATED)
def create_resume(resume_in: schemas.ResumeCreate, db: Session = Depends(get_db)):
    """Create a new resume record."""
    existing = (
        db.query(crud_resume.models.Resume)
        .filter(crud_resume.models.Resume.email == resume_in.email)
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")
    return crud_resume.create_resume(db=db, resume_in=resume_in)


@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_resume_pdf(file: UploadFile = File(...)):
    """Upload and save a resume PDF file temporarily."""
    validate_pdf_file(file)

    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            temp_path = tmp.name

        async with aiofiles.open(temp_path, "wb") as out_file:
            while content := await file.read(1024):
                await out_file.write(content)

        return {
            "filename": os.path.basename(temp_path),
            "status": "saved",
            "path": temp_path,
        }

    except Exception as exc:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=f"Upload failed: {exc}")


@router.post("/analyze", response_model=schemas.AnalyzeResult)
async def analyze_pdf(
    request: Request,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Analyze resume PDF with rate limiting (2 free analyses per 24h)."""
    validate_pdf_file(file)

    ip_address = request.client.host
    is_allowed, remaining = RateLimiter.is_allowed(db, ip_address)
    
    if not is_allowed:
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded. 2 free analyses per 24h. Try again tomorrow.",
        )

    try:
        file_content = await file.read()
        if not file_content:
            raise HTTPException(status_code=400, detail="File is empty")

        resume_text = extract_text_from_pdf(file_content)
        if not resume_text.strip():
            raise HTTPException(status_code=400, detail="No text extracted from PDF")

        skills = extract_skills(resume_text)
        score = calculate_resume_score(resume_text)

        message = generate_score_message(score, skills)
        suggestions = generate_suggestions(resume_text, skills, score)

        RateLimiter.increment(db, ip_address)

        return schemas.AnalyzeResult(
            skills=skills,
            score=score,
            message=message,
            suggestions=suggestions,
        )

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {exc}")


@router.get("/usage", tags=["usage"])
def get_usage_stats(request: Request, db: Session = Depends(get_db)):
    """Get current usage stats for client IP."""
    ip_address = request.client.host
    stats = RateLimiter.get_usage(db, ip_address)
    return stats


@router.get("/{resume_id}", response_model=schemas.Resume)
def read_resume(resume_id: int, db: Session = Depends(get_db)):
    """Retrieve a resume by ID."""
    resume = crud_resume.get_resume(db, resume_id)
    if not resume:
        raise HTTPException(status_code=404, detail="Not found")
    return resume


@router.get("/", response_model=List[schemas.Resume])
def read_resumes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all resumes with pagination."""
    return crud_resume.get_resumes(db, skip=skip, limit=limit)


@router.put("/{resume_id}", response_model=schemas.Resume)
def update_resume(
    resume_id: int, resume_in: schemas.ResumeUpdate, db: Session = Depends(get_db)
):
    """Update a resume record."""
    updated = crud_resume.update_resume(db, resume_id=resume_id, resume_in=resume_in)
    if not updated:
        raise HTTPException(status_code=404, detail="Not found")
    return updated


@router.delete("/{resume_id}", response_model=schemas.Resume)
def delete_resume(resume_id: int, db: Session = Depends(get_db)):
    """Delete a resume record."""
    deleted = crud_resume.delete_resume(db, resume_id=resume_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Not found")
    return deleted


@router.post("/{resume_id}/analyze", response_model=schemas.ResumeAnalysis)
def analyze_resume(resume_id: int, db: Session = Depends(get_db)):
    resume = crud_resume.get_resume(db, resume_id)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")

    resume_text = " ".join(filter(None, [resume.summary, resume.skills, resume.experience, resume.education]))
    return analyze_resume_text(resume_text)
