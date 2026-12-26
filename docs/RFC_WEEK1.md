# Week 1 RFC: Resume Matcher Architecture and Data Contract

## Goals and non-goals

Week 1 establishes reproducible synthetic data and a measurable retrieval and
ranking design. It does not make employment decisions or infer candidate
quality from protected or proxy attributes.

## Two-stage matching architecture and latency targets

1. **Recall:** retrieve a broad set of potentially relevant candidates using
   normalized skills and lightweight lexical features. Target p95 latency is
   below 25 ms.
2. **Re-rank:** score only the recalled candidates using mandatory-skill
   coverage, preferred-skill coverage, and job-relevant experience. Target
   p95 latency is below 125 ms.

The end-to-end target is below 150 ms p95. Measure each stage and the complete
request at p95 under the same representative load; a stage target does not
replace the end-to-end target.

## Skill taxonomy and scoring

Normalize casing, whitespace, and aliases before comparing skills. The initial
aliases include:

| Input aliases | Canonical skill |
| --- | --- |
| `Node.js`, `NodeJS` | Node.js |
| `Vue.js`, `Vue3` | Vue.js |
| `sklearn`, `Scikit-learn` | Scikit-learn |
| `Postgres`, `PostgreSQL` | PostgreSQL |
| `ML`, `Machine Learning` | Machine Learning |
| `python`, `Python` | Python |

`required_skills` are mandatory criteria and `preferred_skills` are additive
signals; preferred skills must never compensate for a missing mandatory skill
without an explicit, visible policy. Report matches and gaps separately.

## FastAPI JSON contract

The matching request accepts a candidate and a job:

```json
{
  "candidate": {
    "candidate_id": "CAND-001",
    "raw_skills": ["Python", "NodeJS"],
    "years_exp": 2
  },
  "job": {
    "job_id": "JOB-001",
    "required_skills": ["Python", "Node.js"],
    "preferred_skills": ["Docker"]
  }
}
```

Return JSON with a normalized score and an auditable breakdown:

```json
{
  "candidate_id": "CAND-001",
  "job_id": "JOB-001",
  "match_score": 100.0,
  "matched_required_skills": ["Node.js", "Python"],
  "missing_required_skills": [],
  "matched_preferred_skills": [],
  "missing_preferred_skills": ["Docker"],
  "score_cap_applied": false,
  "warnings": []
}
```

Scores range from 0 to 100. When at least half of the required skills are
missing (`missing / required >= 0.5`), apply a 50% penalty to the computed score
and cap the final score at 49.99. Return `score_cap_applied: true` and a warning
identifying the mandatory-skill shortfall. With no required skills, do not
apply this rule; report the missing-required list as empty.

## Evaluation split

Split outcomes chronologically by `applied_at`, never randomly:

* **Train:** January through April 2026.
* **Validation:** May 2026.
* **Test:** June 2026.

Do not tune thresholds or ranking weights using the June test outcomes. Keep
candidate/job pair overlap controlled when evaluating so repeated entities do
not leak future outcome information.

## Proxy exclusions and safeguards

Do not use or infer protected traits, including age, race/ethnicity, sex or
gender, disability, religion, or national origin. Exclude direct identifiers
and likely proxies from recall and ranking, including names, photos, city or
address, postal code, school, graduation year, and employment gaps. In
particular, the generated `city` field is for dataset realism only and must
not contribute to match scores. Keep `years_exp` bounded to explicit,
job-related requirements and do not treat it as a proxy for age.

Return job-related evidence and missing skills rather than opaque judgments.
Do not present a score as a hiring recommendation; retain human review and
provide a path to inspect or contest the evidence.

## Embedding fallback

Use normalized lexical retrieval and skill overlap as the deterministic
baseline. If embedding generation or the embedding service is unavailable,
fall back to this baseline, mark the response with an `embedding_fallback`
warning, and preserve the same response schema and safety exclusions. Do not
silently return an empty candidate set or a success-shaped zero score due to a
service error.
