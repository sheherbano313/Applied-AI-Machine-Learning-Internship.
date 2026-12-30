# Engineering RFC: Explainable Resume-to-Job Matching

**Status:** Proposed  
**Scope:** Week 1 design for 50,000 candidate profiles and 5,000 active jobs

## 1. Two-stage architecture flow

Normalize each candidate profile and job posting on ingestion, retaining the
original skill strings for audit while indexing canonical skill IDs. Keep a
reverse inverted index from each skill to candidate and job IDs; refresh changed
documents incrementally and exclude inactive jobs from retrieval. Where an
embedding model is available, maintain a CPU approximate-nearest-neighbor index
as an additional recall path. The indexes avoid scoring all 250 million
candidate-job pairs for each request.

**Stage 1 — recall.** For a candidate seeking jobs, intersect and union postings
for their required and preferred skills; for an employer seeking candidates,
query the same index in the opposite direction. Optionally union the results
with nearest neighbors, then remove inactive or explicitly ineligible records
and return at most 100 candidates for re-ranking. Acceptance target: warm-index
p95 under 25 ms and Recall@100 at least 0.90 on a held-out query set. Measure
service time without client network latency and report cold-start latency
separately.

**Stage 2 — explainable re-ranker.** Score the retrieved batch on CPU using
canonical skill coverage and job-defined experience requirements: 70 points
for mandatory-skill coverage, 20 for preferred-skill coverage, and 10 for
experience fit. Sum and round to an integer from 0 to 100. Return matched and
missing mandatory skills with the score components; a missing mandatory skill
lowers the score and remains visible rather than being hidden. A job may
explicitly enable a hard mandatory-skill filter, but the default is to show
partial matches. Acceptance target: p95 under 125 ms to score the full batch of
100 pairs on a normal CPU laptop. Track Recall@100, NDCG@10, and p50/p95 latency
offline and in service metrics.

## 2. Canonical skill taxonomy design

Trim whitespace, Unicode-normalize, case-fold, and resolve aliases through a
versioned registry; never discard the raw input. Initial mappings:

| Input aliases | Canonical skill ID |
|---|---|
| `Vue3`, `Vue.js`, `Vue` | `vue` |
| `scikit-learn`, `sklearn` | `scikit-learn` |
| `Postgres`, `PostgreSQL` | `postgresql` |
| `Node.js`, `NodeJS` | `node.js` |
| `React.js`, `ReactJS` | `react` |
| `PyTorch`, `pytorch` | `pytorch` |
| `TensorFlow`, `TensorFlow 2` | `tensorflow` |
| `Fast API`, `FastAPI` | `fastapi` |
| `K8s`, `Kubernetes` | `kubernetes` |
| `JS`, `JavaScript` | `javascript` |

Store job skills in separate `required_skills` and `preferred_skills` fields
based on the employer's explicit posting, not inferred from job title. Required
skills contribute to the larger score weight and populate
`matched_required`/`missing_required`; preferred skills can improve fit but
cannot compensate for a missing required skill without showing it. Unknown
skills are preserved as normalized unresolved terms for review, not silently
mapped to a possibly incorrect skill.

## 3. Explainable API JSON contract

`GET /jobs/{job_id}/matches?candidate_id={candidate_id}` returns one response
per candidate-job pair. IDs and skills are validated; `score` is an integer in
`[0, 100]`, and score-breakdown points sum to it before rounding.

```json
{
  "candidate_id": "CAND-104",
  "job_id": "JOB-028",
  "score": 78,
  "matched_required": ["python", "fastapi", "sql"],
  "missing_required": ["postgresql"],
  "score_breakdown": {
    "required": {"matched": 3, "total": 4, "points": 52.5, "max_points": 70},
    "preferred": {"matched": 4, "total": 5, "points": 16.0, "max_points": 20},
    "experience_fit": {"points": 9.5, "max_points": 10},
    "total_points": 78.0
  },
  "model_version": "hybrid-v1",
  "upskilling_tip": "Build a small project using PostgreSQL to practice relational queries."
}
```

The tip is a deterministic template based on the first missing mandatory skill,
not an unsupported claim about a candidate. Unknown IDs or malformed input
return a documented 404 or 422 error; an empty skill profile yields a valid
low-evidence result with missing skills rather than a fabricated high score.

## 4. Anti-leakage split, fairness, and fallback policy

Split labeled application outcomes by `applied_at`: January-April for training,
May for validation/model selection, and June for the final test. Random splits
can put later outcomes or near-duplicate applications into training and make
offline quality look better than future performance. Build every feature from
the candidate/job snapshot available at application time; never use shortlist
outcomes, later profile edits, or future job state as input. Freeze the June
test set until model selection is complete.

Exclude gender, age, university name, and city-based stereotypes from score
features. City may be used only as an explicit user-selected location filter,
never as a proxy for capability. Keep any legally permitted audit attributes
separate from the scoring feature store and use them only to measure group
selection rates and error rates; investigate disparities before release.

If embedding weights fail to load or inference errors, log and alert on the
failure, set `model_version` to `lexical-fallback-v1`, and continue with the
canonical-skill inverted index plus the same deterministic scoring contract.
If both embedding and lexical indexes are unavailable, return a retryable 503
instead of empty or success-shaped matches. Monitor fallback rate and keep a
monthly 5xx error budget below 0.5%; test model-load failure, unknown skills,
empty profiles, malformed IDs, and missing mandatory skills in CI.
