
# Resume Matcher AI

An Applied AI & Machine Learning internship project
that matches candidate profiles with relevant job postings.

## Project Overview

Resume Matcher AI is a six-week project covering:

- Synthetic recruitment data generation
- SQL and resume parsing
- Skill extraction and normalization
- Machine learning-based job matching
- Candidate ranking
- FastAPI backend
- Fairness and AI safety
- Automated testing

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- Scikit-learn
- Pytest
- Git and GitHub

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── resume_matcher/
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
├── docs/
│   ├── PROGRESS.md
│   └── weekly/
├── generate_data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-ML-Internship
```

### 2. Install dependencies

```bash
python -m venv .venv
```

Activate on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Install packages:

```bash
python -m pip install -r requirements.txt
```

### 3. Generate dataset and run tests

```bash
python generate_data.py
```

Run tests:

```bash
python -m pytest tests/ -v
```

## Week 1 Dataset

The synthetic dataset contains:

| Dataset | Records |
|---|---:|
| Candidates | 300 |
| Job postings | 60 |
| Application outcomes | 1,200 |

### Dataset characteristics

- Deterministic generation using seed 42.
- Candidate experience ranging from fresh graduates to experienced professionals.
- Mixed-case and inconsistent skill names.
- Skill aliases such as Node.js and NodeJS.
- Sparse candidate profiles.
- Application timestamps spanning six months.

### Generated files

- data/synthetic/candidates.jsonl
- data/synthetic/jobs.jsonl
- data/synthetic/outcomes.jsonl

## Testing

Week 1 currently includes tests for:

- Dataset reproducibility.
- Expected record counts.
- Different seeds producing different datasets.

## Internship Roadmap

- Week 1: Project Setup & Skill Data Plan
- Week 2: SQL Features & Resume Parsing
- Week 3: Matching Engine & FastAPI Backend
- Week 4: Fairness Checks & Safe AI Advice
- Week 5: Quality Tests, Red-Teaming & Documentation
- Week 6: Final Release & Walkthrough

## Data Privacy

This project uses synthetic candidate and job data.
No real personal resumes or private candidate information
are required for Week 1.
