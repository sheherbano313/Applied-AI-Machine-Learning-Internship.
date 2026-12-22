SKILL_ALIASES = {
    "python": "Python",
    "nodejs": "Node.js",
    "node.js": "Node.js",
    "ml": "Machine Learning",
    "machine learning": "Machine Learning",
    "sklearn": "Scikit-learn",
    "scikit-learn": "Scikit-learn",
    "sql": "SQL",
    "fastapi": "FastAPI",
}


def normalize_skill(skill: str) -> str:
    cleaned_skill = skill.strip().lower()

    if not cleaned_skill:
        return ""

    return SKILL_ALIASES.get(cleaned_skill, cleaned_skill.title())


def normalize_skills(skills: list[str]) -> list[str]:
    normalized = {
        normalize_skill(skill)
        for skill in skills
        if normalize_skill(skill)
    }

    return sorted(normalized)