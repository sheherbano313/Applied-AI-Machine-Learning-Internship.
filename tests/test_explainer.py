
from src.resume_matcher.ranking.explainer import explain_match


def test_explain_missing_skills():
    match_result = {
        "match_score": 70.0,
        "matched_required_skills": ["Python"],
        "missing_required_skills": ["SQL"],
        "matched_preferred_skills": [],
        "missing_preferred_skills": ["FastAPI"],
    }

    result = explain_match(match_result)

    assert result["match_score"] == 70.0
    assert "SQL" in result["recommendations"][0]
    assert "FastAPI" in result["recommendations"][1]


def test_explain_full_match():
    match_result = {
        "match_score": 100.0,
        "matched_required_skills": ["Python", "SQL"],
        "missing_required_skills": [],
        "matched_preferred_skills": ["FastAPI"],
        "missing_preferred_skills": [],
    }

    result = explain_match(match_result)

    assert result["summary"] == "Strong match for this job."
    assert len(result["recommendations"]) == 1
