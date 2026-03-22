"""Resume improvement suggestion generation."""
import re
from typing import List

REQUIRED_KEYWORDS = {"experience", "project", "education"}


def generate_score_message(score: int, skills: List[str]) -> str:
    """Generate summary message based on resume score."""
    if score >= 85:
        return "Excellent resume! Well-structured with good skill coverage."
    if score >= 70:
        top_skills = ", ".join(skills[:5]) if skills else "N/A"
        return f"Good resume. Add more project details and impact. Current skills: {top_skills}."
    if score >= 50:
        return "Resume needs improvement. Add quantifiable achievements, more skills, and clear structure."
    return "Significant improvements needed. Include education, work experience, and relevant skills."


def generate_suggestions(text: str, skills: List[str], score: int) -> List[str]:
    """Generate actionable improvement suggestions for resume."""
    suggestions = []
    suggestions.extend(_suggest_skills_improvements(skills))
    suggestions.extend(_suggest_keyword_additions(text))
    suggestions.extend(_suggest_by_score(score))
    suggestions.extend(_suggest_length_improvements(text))
    return suggestions


def _suggest_skills_improvements(skills: List[str]) -> List[str]:
    """Suggest adding more technical/soft skills based on current count."""
    skill_count = len(skills)
    if skill_count < 5:
        return [
            f"Add more technical skills. Currently identified: {skill_count} skill(s). "
            "Aim for 5-7 relevant skills."
        ]
    if skill_count < 10:
        return [
            "Consider adding more diverse skills to broaden appeal. "
            "Include both technical and soft skills."
        ]
    return []


def _suggest_keyword_additions(text: str) -> List[str]:
    """Suggest adding missing resume sections."""
    normalized = text.lower()
    missing = [
        "work experience"
        for kw in REQUIRED_KEYWORDS
        if not re.search(rf"\b{kw}\b", normalized)
    ]

    if not missing:
        return []

    return [
        f"Add details about: {', '.join(missing)}. "
        "Include job titles, durations, achievements, and qualifications."
    ]


def _suggest_by_score(score: int) -> List[str]:
    """Provide suggestions based on resume score tier."""
    if score < 50:
        return [
            "Structure resume with clear sections: Contact Info, Summary, Skills, "
            "Experience, Education.",
            "Add quantifiable metrics to achievements "
            "(e.g., 'Increased efficiency by 30%').",
        ]

    if score < 70:
        return [
            "Use action verbs in experience section "
            "(e.g., 'Developed', 'Led', 'Implemented').",
            "Add metrics to demonstrate impact. "
            "Instead of 'Worked on projects', state 'Led 5+ projects resulting in X'.",
        ]

    if score < 85:
        return [
            "Add a professional summary highlighting key strengths.",
            "Include relevant certifications, awards, or volunteer experience.",
        ]

    return [
        "Great resume! Keep it updated with latest skills and projects."
    ]


def _suggest_length_improvements(text: str) -> List[str]:
    """Suggest adjustments based on resume word count."""
    word_count = len(text.split())

    if word_count < 150:
        return [
            "Expand your resume. Currently too brief. Add responsibilities, "
            "improvements, and measurable outcomes."
        ]

    if word_count > 1500:
        return [
            "Condense to 1-2 pages (300-1000 words). Remove outdated or "
            "less relevant experience."
        ]

    return []

