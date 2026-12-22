import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = PROJECT_ROOT / "data" / "synthetic"


def load_jsonl(filename: str) -> list[dict]:
    """Load records from a JSONL file."""

    file_path = DATA_DIR / filename

    records = []

    with file_path.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def load_candidates() -> list[dict]:
    return load_jsonl("candidates.jsonl")


def load_jobs() -> list[dict]:
    return load_jsonl("jobs.jsonl")