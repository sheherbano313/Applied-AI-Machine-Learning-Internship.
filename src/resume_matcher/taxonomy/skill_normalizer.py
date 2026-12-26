SKILL_ALIASES = {
    "python": "Python",
    "nodejs": "Node.js",
    "node.js": "Node.js",
    "vue.js": "Vue.js",
    "vue3": "Vue.js",
    "ml": "Machine Learning",
    "machine learning": "Machine Learning",
    "sklearn": "Scikit-learn",
    "scikit-learn": "Scikit-learn",
    "postgres": "PostgreSQL",
    "postgresql": "PostgreSQL",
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