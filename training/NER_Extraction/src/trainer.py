def train_model(model, datasets: dict, config: dict):
    """Huấn luyện GLiNER.

    TODO:
    API fine-tuning của GLiNER phụ thuộc phiên bản thư viện. Hãy đối chiếu
    tài liệu/API đúng phiên bản bạn cài rồi hoàn thiện phần Trainer tại đây.
    Dữ liệu hiện tại đang ở dạng raw span JSON:
      {"text": ..., "ner": [{"start": ..., "end": ..., "label": ...}]}
    Không truyền trực tiếp raw span JSON vào Trainer nếu API yêu cầu
    tokenized_text/ner theo định dạng riêng.
    """
    raise NotImplementedError(
        "Bạn cần cấu hình Trainer theo phiên bản GLiNER đang sử dụng. "
        "Xem README.md và chỉnh src/trainer.py."
    )
