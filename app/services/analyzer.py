"""Resume text analysis service."""
from app.schemas.resume import ResumeAnalysis
from app.utils.text_processing import sanitize_text, extract_keywords


def analyze_resume_text(text: str) -> ResumeAnalysis:
    """Generate analysis insights from resume text."""
    normalized_text = sanitize_text(text)
    keywords = extract_keywords(normalized_text)

    strengths = _extract_strengths(keywords)
    improvements = _extract_improvements()
    recommended_roles = _recommend_roles()

    return ResumeAnalysis(
        strengths=strengths,
        improvements=improvements,
        recommended_roles=recommended_roles,
    )


def _extract_strengths(keywords: list[str]) -> str:
    """Generate strengths summary from top keywords."""
    if not keywords:
        return "N/A"
    top_5 = keywords[:5]
    return f"Strong in: {', '.join(top_5)}"


def _extract_improvements() -> str:
    """Generate generic improvement suggestion."""
    return (
        "Expand summary with specific achievements. "
        "Add metrics and quantifiable impact to experience entries."
    )


def _recommend_roles() -> str:
    """Generate role recommendations based on common skill patterns."""
    return "Data Scientist, Machine Learning Engineer, Software Engineer"
