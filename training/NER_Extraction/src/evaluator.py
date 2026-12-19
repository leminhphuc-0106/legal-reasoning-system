def evaluate_model(model, data: list, labels: list[str], threshold: float = 0.5) -> dict:
    """Khung đánh giá span-level exact match; cần kiểm tra lại offset theo tokenizer/model."""
    total_gold, total_pred, true_positive = 0, 0, 0

    for sample in data:
        gold = {(item["start"], item["end"], item["label"]) for item in sample["ner"]}
        pred_entities = model.predict_entities(sample["text"], labels, threshold=threshold)
        pred = {(item["start"], item["end"], item["label"]) for item in pred_entities}
        total_gold += len(gold)
        total_pred += len(pred)
        true_positive += len(gold & pred)

    precision = true_positive / total_pred if total_pred else 0.0
    recall = true_positive / total_gold if total_gold else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}
