from src.resume_matcher.ranking.matcher import calculate_match


def test_full_skill_match():
    candidate = {
        "candidate_id": 1,
        "raw_skills": ["Python", "SQL", "FastAPI"]
    }

    job = {
        "job_id": 101,
        "required_skills": ["Python", "SQL"],
        "preferred_skills": ["FastAPI"]
    }

    result = calculate_match(candidate, job)

    assert result["match_score"] == 100.0


def test_missing_required_skill():
    candidate = {
        "candidate_id": 2,
        "raw_skills": ["Python"]
    }

    job = {
        "job_id": 102,
        "required_skills": ["Python", "SQL"],
        "preferred_skills": []
    }

    result = calculate_match(candidate, job)

    assert result["match_score"] == 50.0
    assert result["missing_required_skills"] == ["SQL"]