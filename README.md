# Resume Matcher AI - Week 1

This project includes a deterministic synthetic dataset and an engineering RFC
for a resume-matching internship exercise. It runs locally on CPU and requires
no paid API keys.

## Setup and run

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install the pinned dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Generate the sample data and run its tests:

   ```powershell
   python generate_data.py
   python -m pytest tests/test_data_gen.py -q
   ```

## Project layout

```text
src/matcher/
├── __init__.py
└── data_gen.py
docs/
└── RFC_WEEK1_TASK2.md
tests/
└── test_data_gen.py
data/synthetic/
├── candidates.jsonl
├── jobs.jsonl
└── outcomes.jsonl
```

## Synthetic dataset

The generator uses seed `42` by default and creates:

| File | Records |
|---|---:|
| `data/synthetic/candidates.jsonl` | 300 |
| `data/synthetic/jobs.jsonl` | 60 |
| `data/synthetic/outcomes.jsonl` | 1,200 |

Candidates include varied experience, sparse skill lists, inconsistent casing,
and skill aliases. Job and application timestamps span six months. Running the
generator with the same seed produces byte-identical JSONL files.

All candidate and job data is synthetic; no real personal information is used.
