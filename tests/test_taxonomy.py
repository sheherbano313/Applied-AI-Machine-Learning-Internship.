
from src.resume_matcher.taxonomy.skill_normalizer import (
    normalize_skill,
    normalize_skills,
)


def test_normalize_python():
    assert normalize_skill(" python ") == "Python"
    assert normalize_skill("PYTHON") == "Python"


def test_normalize_aliases():
    assert normalize_skill("NodeJS") == "Node.js"
    assert normalize_skill("ml") == "Machine Learning"


def test_remove_duplicate_skills():
    result = normalize_skills(
        ["Python", "python ", "PYTHON", "NodeJS"]
    )

    assert result == ["Node.js", "Python"]


def test_normalize_fastapi():
    assert normalize_skill("fastapi") == "FastAPI"
    assert normalize_skill("FastAPI") == "FastAPI"
