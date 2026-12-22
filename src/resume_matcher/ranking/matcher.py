
from src.resume_matcher.taxonomy.skill_normalizer import normalize_skills


def calculate_match(candidate: dict, job: dict) -> dict:
    """Calculate an explainable skill match score."""

    candidate_skills = set(
        normalize_skills(candidate.get("raw_skills", []))
    )

    required_skills = set(
        normalize_skills(job.get("required_skills", []))
    )

    preferred_skills = set(
        normalize_skills(job.get("preferred_skills", []))
    )

    matched_required = candidate_skills & required_skills
    missing_required = required_skills - candidate_skills

    matched_preferred = candidate_skills & preferred_skills
    missing_preferred = preferred_skills - candidate_skills

    required_score = (
        len(matched_required) / len(required_skills)
        if required_skills else 0
    )

    preferred_score = (
        len(matched_preferred) / len(preferred_skills)
        if preferred_skills else 0
    )

    if required_skills and preferred_skills:
        match_score = (
            required_score * 70 + preferred_score * 30
        )
    elif required_skills:
        match_score = required_score * 100
    elif preferred_skills:
        match_score = preferred_score * 100
    else:
        match_score = 0

    return {
        "candidate_id": candidate.get("candidate_id"),
        "job_id": job.get("job_id"),
        "match_score": round(match_score, 2),
        "matched_required_skills": sorted(matched_required),
        "missing_required_skills": sorted(missing_required),
        "matched_preferred_skills": sorted(matched_preferred),
        "missing_preferred_skills": sorted(missing_preferred),
    }
