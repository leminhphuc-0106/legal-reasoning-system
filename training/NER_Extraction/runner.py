import random
import numpy as np
import torch

from src.config_loader import load_config
from src.data_loader import load_all_datasets
from src.model_config import build_model
from src.preprocessing import validate_dataset
from src.trainer import train_model


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def main() -> None:
    config = load_config("config.yaml")
    set_seed(config["project"]["seed"])

    datasets = load_all_datasets(config)
    for split_name, split_data in datasets.items():
        validate_dataset(split_data, config["model"]["labels"], split_name)

    model = build_model(config)
    trainer = train_model(model, datasets, config)

    output_dir = config["training"]["output_dir"]
    model.save_pretrained(output_dir)
    print(f"Đã lưu model tại: {output_dir}")

    # Có thể bổ sung evaluator riêng sau khi chốt API Trainer/GLiNER.
    if trainer is not None:
        print("Huấn luyện hoàn tất.")


if __name__ == "__main__":
    main()
