
from src.resume_matcher.data_gen import generate_dataset


def test_dataset_is_reproducible():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_counts():
    data = generate_dataset(seed=42)

    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["outcomes"]) == 1200


def test_different_seeds_generate_different_data():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=100)

    assert run1 != run2
