from pathlib import Path
import yaml


def load_config(config_path: str = "config.yaml") -> dict:
    path = Path(config_path)
    if not path.is_file():
        raise FileNotFoundError(f"Không tìm thấy file config: {path}")
    with path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)
    if not isinstance(config, dict):
        raise ValueError("config.yaml phải chứa YAML mapping.")
    return config
