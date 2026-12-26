from src.resume_matcher.data_gen import write_dataset


if __name__ == "__main__":
    write_dataset("data/synthetic", seed=42)