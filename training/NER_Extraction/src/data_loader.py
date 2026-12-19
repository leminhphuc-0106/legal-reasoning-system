import json
from pathlib import Path


def load_dataset(file_path: str) -> list:
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy dataset: {path}")
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError(f"{path}: dữ liệu phải là một JSON list.")
    return data


def load_all_datasets(config: dict) -> dict:
    data_config = config["data"]
    return {
        "train": load_dataset(data_config["train_path"]),
        "valid": load_dataset(data_config["valid_path"]),
        "test": load_dataset(data_config["test_path"]),
    }
