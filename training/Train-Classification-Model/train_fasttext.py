import sys

import fasttext

from config import (
    FASTTEXT_MODEL_PATH,
    TEST_PATH,
    TRAIN_PATH,
)
from data_utils import load_fasttext_dataset
from evaluation import evaluate_predictions
from model_utils import predict_fasttext_labels


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def train_fasttext_model():
    model = fasttext.train_supervised(
        input=str(TRAIN_PATH),
        epoch=50,
        lr=0.2,
        wordNgrams=2,
        dim=100,
        loss="softmax",
        verbose=2,
    )

    FASTTEXT_MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    model.save_model(str(FASTTEXT_MODEL_PATH))
    print(f"Đã lưu mô hình tại: {FASTTEXT_MODEL_PATH}")
    return model


def evaluate_fasttext_model(model):
    texts, true_labels = load_fasttext_dataset(TEST_PATH)
    predicted_labels = predict_fasttext_labels(model, texts)
    print("Samples :", len(true_labels))
    return evaluate_predictions(true_labels, predicted_labels, "FastText")


def main():
    model = train_fasttext_model()
    evaluate_fasttext_model(model)


if __name__ == "__main__":
    main()