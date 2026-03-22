"""File upload validation service."""
from fastapi import HTTPException, UploadFile


def validate_pdf_file(file: UploadFile) -> None:
    """Validate that uploaded file is a PDF."""
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=415, detail="Only PDF files are allowed")

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="File extension must be .pdf")
