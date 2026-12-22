
def explain_match(match_result: dict) -> dict:
    """Generate a human-readable explanation of a job match."""

    score = match_result["match_score"]

    if score >= 80:
        summary = "Strong match for this job."
    elif score >= 50:
        summary = "Moderate match. Some skills need improvement."
    else:
        summary = "Low match. Several skills are missing."

    matched_required = match_result["matched_required_skills"]
    missing_required = match_result["missing_required_skills"]
    matched_preferred = match_result["matched_preferred_skills"]
    missing_preferred = match_result["missing_preferred_skills"]

    recommendations = []

    if missing_required:
        recommendations.append(
            "Focus on learning required skills: "
            + ", ".join(missing_required)
        )

    if missing_preferred:
        recommendations.append(
            "Consider developing preferred skills: "
            + ", ".join(missing_preferred)
        )

    if not recommendations:
        recommendations.append(
            "Candidate has all listed required and preferred skills."
        )

    return {
        "match_score": score,
        "summary": summary,
        "matched_required_skills": matched_required,
        "missing_required_skills": missing_required,
        "matched_preferred_skills": matched_preferred,
        "missing_preferred_skills": missing_preferred,
        "recommendations": recommendations,
    }
