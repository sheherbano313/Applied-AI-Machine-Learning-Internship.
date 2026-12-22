from src.resume_matcher.data_gen import generate_dataset, save_dataset


if __name__ == "__main__":
    dataset = generate_dataset(seed=42)
    save_dataset(dataset)