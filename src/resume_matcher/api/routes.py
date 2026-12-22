from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field
from fastapi import APIRouter, HTTPException
from src.resume_matcher.api.data_loader import load_candidates, load_jobs
from src.resume_matcher.ranking.matcher import calculate_match
from src.resume_matcher.ranking.ranker import rank_candidates
from src.resume_matcher.ranking.explainer import explain_match


router = APIRouter()


class Candidate(BaseModel):
    model_config = ConfigDict(extra="allow")

    candidate_id: str
    raw_skills: list[str]


class Job(BaseModel):
    model_config = ConfigDict(extra="allow")

    job_id: str
    required_skills: list[str]
    preferred_skills: list[str] = Field(default_factory=list)


class MatchRequest(BaseModel):
    candidate: Candidate
    job: Job


class RankRequest(BaseModel):
    candidates: list[Candidate]
    job: Job


@router.get("/health")
def health_check():
    return {"status": "healthy"}


@router.get("/candidates")
def get_candidates():
    return load_candidates()


@router.get("/jobs")
def get_jobs():
    return load_jobs()


@router.post("/match")
def match_candidate(request: MatchRequest):
    result = calculate_match(
        request.candidate.model_dump(),
        request.job.model_dump()
    )

    return explain_match(result)


@router.post("/rank")
def rank_candidate_list(request: RankRequest):
    results = rank_candidates(
        [candidate.model_dump() for candidate in request.candidates],
        request.job.model_dump()
    )

    return results
@router.get("/rank/dataset/{job_id}")
def rank_dataset_candidates(job_id: str):

    candidates = load_candidates()
    jobs = load_jobs()

    selected_job = next(
        (job for job in jobs if job["job_id"] == job_id),
        None
    )

    if selected_job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    results = rank_candidates(
        candidates,
        selected_job
    )

    return results