
from src.resume_matcher.ranking.ranker import rank_candidates


def test_candidates_are_ranked_by_score():
    candidates = [
        {"candidate_id": 1, "raw_skills": ["Python"]},
        {"candidate_id": 2, "raw_skills": ["Python", "SQL"]},
        {"candidate_id": 3, "raw_skills": ["SQL"]},
    ]

    job = {
        "job_id": 101,
        "required_skills": ["Python", "SQL"],
        "preferred_skills": [],
    }

    results = rank_candidates(candidates, job)

    assert results[0]["candidate_id"] == 2
    assert results[0]["rank"] == 1
    assert results[1]["rank"] == 2
    assert results[2]["rank"] == 3
