
from src.resume_matcher.ranking.matcher import calculate_match
from src.resume_matcher.safety.fairness import check_sensitive_attributes


def rank_candidates(candidates: list[dict], job: dict) -> list[dict]:
    """Rank candidates using job-related skills only."""

    results = []

    for candidate in candidates:
        # Identify sensitive attributes for fairness auditing
        sensitive_attributes = check_sensitive_attributes(candidate)

        # Calculate score using job-related skills
        match_result = calculate_match(candidate, job)

        # Add audit information without changing the score
        match_result["sensitive_attributes_detected"] = (
            sensitive_attributes
        )

        results.append(match_result)

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    for rank, result in enumerate(results, start=1):
        result["rank"] = rank

    return results
