def validate_sample(sample: dict, allowed_labels: set[str]) -> None:
    if not isinstance(sample, dict) or not isinstance(sample.get("text"), str):
        raise ValueError("Mỗi mẫu phải có trường 'text' kiểu string.")

    text = sample["text"]
    if not text.strip():
        raise ValueError("Trường 'text' không được rỗng.")

    entities = sample.get("ner")
    if not isinstance(entities, list):
        raise ValueError("Mỗi mẫu phải có trường 'ner' kiểu list.")

    for entity in entities:
        if not isinstance(entity, dict):
            raise ValueError(f"Entity phải là object: {entity}")
        start, end, label = entity.get("start"), entity.get("end"), entity.get("label")
        if not isinstance(start, int) or not isinstance(end, int) or not (0 <= start < end <= len(text)):
            raise ValueError(f"Span không hợp lệ: {entity}")
        if text[start:end] == "":
            raise ValueError(f"Entity span rỗng: {entity}")
        if label not in allowed_labels:
            raise ValueError(f"Nhãn '{label}' chưa được khai báo trong config.yaml.")


def validate_dataset(data: list, labels: list[str], split_name: str = "dataset") -> None:
    allowed_labels = set(labels)
    for index, sample in enumerate(data):
        try:
            validate_sample(sample, allowed_labels)
        except Exception as error:
            raise ValueError(f"Lỗi tại {split_name}[{index}]: {error}") from error
    print(f"{split_name}: {len(data)} mẫu hợp lệ.")
