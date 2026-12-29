from src.matcher.data_gen import generate_dataset, write_dataset


def test_generate_dataset_is_reproducible_with_seed_42():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_seed_42_writes_byte_identical_jsonl(tmp_path):
    first_dir = tmp_path / "first"
    second_dir = tmp_path / "second"
    write_dataset(first_dir, seed=42)
    write_dataset(second_dir, seed=42)

    for name in ("candidates", "jobs", "outcomes"):
        assert (first_dir / f"{name}.jsonl").read_bytes() == (
            second_dir / f"{name}.jsonl"
        ).read_bytes()


def test_dataset_counts():
    data = generate_dataset(seed=42)

    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["outcomes"]) == 1200


def test_dataset_schema_and_timestamps():
    data = generate_dataset(seed=42)
    expected_keys = {
        "candidates": {
            "candidate_id", "city", "years_exp", "raw_skills", "resume_text"
        },
        "jobs": {
            "job_id", "title", "required_skills", "preferred_skills",
            "created_at"
        },
        "outcomes": {
            "candidate_id", "job_id", "applied_at", "shortlisted"
        },
    }

    for name, records in data.items():
        assert all(set(record) == expected_keys[name] for record in records)

    jobs = {job["job_id"]: job for job in data["jobs"]}
    assert any(candidate["years_exp"] == 0 for candidate in data["candidates"])
    all_skills = {
        skill
        for candidate in data["candidates"]
        for skill in candidate["raw_skills"]
    }
    all_skills.update(
        skill
        for job in data["jobs"]
        for skill in job["required_skills"] + job["preferred_skills"]
    )
    assert {
        "Python", "python ", "Node.js", "NodeJS", "Vue.js", "Vue3",
        "sklearn", "Postgres", "PostgreSQL",
    }.issubset(all_skills)
    assert any(not candidate["raw_skills"] for candidate in data["candidates"])
    assert {job["created_at"][5:7] for job in jobs.values()} == {
        "01", "02", "03", "04", "05", "06"
    }
    for outcome in data["outcomes"]:
        assert outcome["shortlisted"] in (0, 1)
        assert outcome["applied_at"] >= jobs[outcome["job_id"]]["created_at"]
        assert outcome["applied_at"].endswith("Z")
        assert jobs[outcome["job_id"]]["created_at"].endswith("Z")
    assert {item["applied_at"][5:7] for item in data["outcomes"]} == {
        "01", "02", "03", "04", "05", "06"
    }


def test_different_seeds_generate_different_data():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=100)

    assert run1 != run2
