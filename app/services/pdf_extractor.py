"""PDF text extraction service."""
import pdfplumber
from io import BytesIO


def extract_text_from_pdf(file_content: bytes) -> str:
    """Extract text from PDF byte content."""
    try:
        pdf_file = BytesIO(file_content)
        pages_text = []

        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages_text.append(text)

        return " ".join(pages_text)
    except Exception as exc:
        raise ValueError(f"PDF extraction failed: {exc}")
