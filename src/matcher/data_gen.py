
import json
from pathlib import Path
import random
from datetime import datetime, timedelta, timezone


CITIES = [
    "Islamabad",
    "Rawalpindi",
    "Lahore",
    "Karachi",
    "Peshawar",
    "Gilgit",
    "Skardu",
]

SKILLS = [
    "Python",
    "python ",
    "Java",
    "SQL",
    "Machine Learning",
    "machine learning ",
    "FastAPI",
    "Django",
    "React",
    "Node.js",
    "NodeJS",
    "Vue.js",
    "Vue3",
    "sklearn",
    "Postgres",
    "PostgreSQL",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "NLP",
    "Docker",
    "Git",
]

JOB_TITLES = [
    "Python Developer",
    "AI Engineer",
    "Machine Learning Engineer",
    "Backend Developer",
    "Data Scientist",
    "NLP Engineer",
    "Software Engineer",
    "Junior ML Engineer",
]

START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 6, 30)


def random_timestamp(rng, month):
    """Generate a UTC timestamp within a selected month."""
    year = START_DATE.year

    if month == 12:
        next_month = datetime(year + 1, 1, 1, tzinfo=timezone.utc)
    else:
        next_month = datetime(year, month + 1, 1, tzinfo=timezone.utc)

    first_day = datetime(year, month, 1, tzinfo=timezone.utc)
    days = (next_month - first_day).days

    random_day = rng.randrange(days)
    random_hour = rng.randrange(24)
    random_minute = rng.randrange(60)

    timestamp = first_day + timedelta(
        days=random_day,
        hours=random_hour,
        minutes=random_minute,
    )

    return timestamp.isoformat().replace("+00:00", "Z")


def random_timestamp_after(rng, timestamp):
    """Generate a UTC timestamp later in the same month as timestamp."""
    created_at = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    if created_at.month == 12:
        next_month = datetime(
            created_at.year + 1, 1, 1, tzinfo=timezone.utc
        )
    else:
        next_month = datetime(
            created_at.year, created_at.month + 1, 1, tzinfo=timezone.utc
        )

    remaining_seconds = int((next_month - created_at).total_seconds())
    applied_at = created_at + timedelta(
        seconds=rng.randrange(remaining_seconds)
    )
    return applied_at.isoformat().replace("+00:00", "Z")


def generate_dataset(seed=42):
    """Generate a reproducible synthetic recruitment dataset."""

    rng = random.Random(seed)

    # 1. Generate 300 candidates
    candidates = []

    for candidate_number in range(1, 301):

        years_exp = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7, 8],
            weights=[25, 20, 15, 12, 10, 7, 5, 4, 2],
        )[0]

        skill_count = rng.choices(
            [0, 1, 2, 3, 4, 5, 6],
            weights=[5, 10, 15, 25, 25, 15, 5],
        )[0]

        raw_skills = rng.sample(SKILLS, k=skill_count)

        resume_text = (
            f"Candidate with {years_exp} years of experience. "
            f"Skills: {', '.join(raw_skills)}"
        )

        candidates.append({
            "candidate_id": f"CAND-{candidate_number:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })

    # 2. Generate 60 job postings
    jobs = []

    for job_number in range(1, 61):

        required_count = rng.randint(2, 4)
        required_skills = rng.sample(SKILLS, k=required_count)

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_count = rng.randint(1, 3)
        preferred_skills = rng.sample(
            remaining_skills,
            k=preferred_count,
        )

        month = ((job_number - 1) % 6) + 1

        jobs.append({
            "job_id": f"JOB-{job_number:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_timestamp(rng, month),
        })

    # 3. Generate 1,200 application outcomes
    all_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, k=1200)

    outcomes = []

    for candidate, job in selected_pairs:
        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": random_timestamp_after(rng, job["created_at"]),
            "shortlisted": rng.randint(0, 1),
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes,
    }


def save_dataset(data, output_dir="data/synthetic"):
    """Save generated datasets as JSONL files."""

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for name, records in data.items():
        file_path = output_path / f"{name}.jsonl"

        with file_path.open("w", encoding="utf-8", newline="\n") as file:
            for record in records:
                file.write(
                    json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
                )

    print(f"Dataset files saved to: {output_path}")


def write_dataset(output_dir, seed=42):
    """Generate and write reproducible JSONL dataset files."""
    data = generate_dataset(seed=seed)
    save_dataset(data, output_dir=output_dir)
