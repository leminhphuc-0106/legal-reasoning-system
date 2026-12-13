import sys

from config import (
    LOGISTIC_MODEL_PATH,
    SVM_MODEL_PATH,
    TRAIN_PATH,
    TEST_PATH,
)
from data_utils import load_fasttext_dataset
from evaluation import evaluate_predictions
from model_utils import (
    save_sklearn_model,
    train_logistic_classifier,
    train_svm_classifier,
)

# Đảm bảo in tiếng Việt đúng trên Windows.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


# Huấn luyện và đánh giá hai mô hình SVM và Logistic Regression.
def main():
    X_train, y_train = load_fasttext_dataset(TRAIN_PATH)
    X_test, y_test = load_fasttext_dataset(TEST_PATH)

    print(f"Số mẫu huấn luyện: {len(X_train)}")
    print(f"Số mẫu kiểm thử   : {len(X_test)}")

    # Huấn luyện và đánh giá SVM trên tập kiểm thử.
    svm_model = train_svm_classifier(X_train, y_train)
    save_sklearn_model(svm_model, SVM_MODEL_PATH)
    evaluate_predictions(y_test, svm_model.predict(X_test), "SVM (TF-IDF + LinearSVC)")

    # Huấn luyện và đánh giá Logistic Regression trên tập kiểm thử.
    logistic_model = train_logistic_classifier(X_train, y_train)
    save_sklearn_model(logistic_model, LOGISTIC_MODEL_PATH)
    evaluate_predictions(
        y_test,
        logistic_model.predict(X_test),
        "Logistic Regression (TF-IDF)",
    )


if __name__ == "__main__":
    main()
