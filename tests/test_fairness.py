
from fastapi.testclient import TestClient

from src.resume_matcher.api.main import app
from src.resume_matcher.safety.fairness import (
    check_sensitive_attributes,
)
from src.resume_matcher.ranking.ranker import rank_candidates


client = TestClient(app)


def test_detect_sensitive_attributes():
    candidate = {
        "candidate_id": 1,
        "raw_skills": ["Python", "SQL"],
        "gender": "female",
        "age": 25,
    }

    result = check_sensitive_attributes(candidate)

    assert result == ["gender", "age"]


def test_no_sensitive_attributes():
    candidate = {
        "candidate_id": 2,
        "raw_skills": ["Python", "FastAPI"],
    }

    result = check_sensitive_attributes(candidate)

    assert result == []


def test_sensitive_attributes_do_not_change_match_score():
    candidates = [
        {
            "candidate_id": 1,
            "raw_skills": ["Python", "SQL"],
            "gender": "female",
            "age": 25,
        },
        {
            "candidate_id": 2,
            "raw_skills": ["Python", "SQL"],
            "gender": "male",
            "age": 30,
        },
    ]

    job = {
        "job_id": 101,
        "required_skills": ["Python", "SQL"],
        "preferred_skills": [],
    }

    results = rank_candidates(candidates, job)

    assert results[0]["match_score"] == results[1]["match_score"]
    assert results[0]["match_score"] == 100


def test_rank_api_preserves_sensitive_attributes():
    response = client.post(
        "/rank",
        json={
            "candidates": [
                {
                    "candidate_id": "CAND-001",
                    "raw_skills": ["Python", "SQL"],
                    "gender": "female",
                    "age": 25,
                }
            ],
            "job": {
               "job_id": "JOB-001",
                "required_skills": ["Python", "SQL"],
                "preferred_skills": [],
            },
        },
    )

    assert response.status_code == 200

    result = response.json()[0]

    assert result["match_score"] == 100
    assert result["sensitive_attributes_detected"] == [
        "gender",
        "age",
    ]
