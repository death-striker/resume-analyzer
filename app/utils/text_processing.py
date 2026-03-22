"""Text processing utilities for resume analysis."""
import re
from collections import Counter
from typing import List

SKILL_LIBRARY = {
    "Python",
    "Java",
    "SQL",
    "FastAPI",
    "Docker",
    "Kubernetes",
    "AWS",
    "GCP",
    "Azure",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "Git",
    "CI/CD",
}

RESUME_LENGTH_OPTIMAL = (300, 1000)


def sanitize_text(raw: str) -> str:
    """Normalize text to lowercase, remove punctuation, collapse whitespace."""
    normalized = raw.lower()
    normalized = re.sub(r"[^a-z0-9\s]", " ", normalized)
    return re.sub(r"\s+", " ", normalized).strip()


def extract_keywords(text: str, top_n: int = 10) -> List[str]:
    """Extract most common keywords from text (tokens > 2 chars)."""
    tokens = [t for t in text.split() if len(t) > 2]
    return [word for word, _ in Counter(tokens).most_common(top_n)]


def extract_skills(text: str) -> List[str]:
    """Extract recognized skills from text using predefined skill library."""
    normalized = sanitize_text(text)
    matched_skills = set()

    for skill in SKILL_LIBRARY:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, normalized):
            matched_skills.add(skill)

    return sorted(matched_skills)


def calculate_resume_score(text: str) -> int:
    """Score resume 0-100 based on skills (40%), keywords (30%), length (30%)."""
    normalized = sanitize_text(text)
    word_count = len(normalized.split())

    skills_score = _calculate_skills_score(text)
    keywords_score = _calculate_keywords_score(normalized)
    length_score = _calculate_length_score(word_count)

    total = skills_score + keywords_score + length_score
    return max(0, min(100, total))


def _calculate_skills_score(text: str) -> int:
    """Score based on number of recognized skills (max 40)."""
    skill_count = len(extract_skills(text))
    return min(skill_count, 10) * 4


def _calculate_keywords_score(normalized: str) -> int:
    """Score based on presence of key sections (max 30)."""
    required_keywords = ["experience", "project", "education"]
    found_count = sum(
        1 for kw in required_keywords
        if re.search(rf"\b{kw}\b", normalized)
    )
    return int((found_count / len(required_keywords)) * 30)


def _calculate_length_score(word_count: int) -> int:
    """Score based on resume length (max 30)."""
    min_optimal, max_optimal = RESUME_LENGTH_OPTIMAL
    
    if min_optimal <= word_count <= max_optimal:
        return 30
    if 150 <= word_count < min_optimal or max_optimal < word_count <= 1200:
        return 20
    if 75 <= word_count < 150 or 1200 < word_count <= 1500:
        return 10
    return 0

