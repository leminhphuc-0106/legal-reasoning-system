from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)

from config import LABEL_ORDER


def print_confusion_matrix_table(matrix, labels):
    print("Confusion matrix (hàng = thực tế, cột = dự đoán):")
    header = " " * 18 + "".join(f"{label:>10}" for label in labels)
    print(header)

    for label, row in zip(labels, matrix):
        values = "".join(f"{value:>10}" for value in row)
        print(f"{'Thực tế ' + label:<18}{values}")


def evaluate_predictions(y_true, y_pred, model_name, labels=None):
    labels = labels or LABEL_ORDER

    matrix = confusion_matrix(y_true, y_pred, labels=labels)
    accuracy = accuracy_score(y_true, y_pred)
    macro = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, average="macro", zero_division=0
    )
    weighted = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, average="weighted", zero_division=0
    )

    print("\n" + "=" * 70)
    print(f"KẾT QUẢ ĐÁNH GIÁ: {model_name}")
    print("=" * 70)

    print_confusion_matrix_table(matrix, labels)

    print("\nBáo cáo chi tiết theo từng nhãn:")
    print(classification_report(
        y_true, y_pred, labels=labels, digits=4, zero_division=0
    ))

    print("Chỉ số tổng hợp:")
    print(f"  Accuracy          : {accuracy:.4f}")
    print(f"  Precision (macro) : {macro[0]:.4f}")
    print(f"  Recall    (macro) : {macro[1]:.4f}")
    print(f"  F1-score  (macro) : {macro[2]:.4f}")
    print(f"  Precision (weighted): {weighted[0]:.4f}")
    print(f"  Recall    (weighted): {weighted[1]:.4f}")
    print(f"  F1-score  (weighted): {weighted[2]:.4f}")

    return {
        "model": model_name,
        "accuracy": accuracy,
        "precision_macro": macro[0],
        "recall_macro": macro[1],
        "f1_macro": macro[2],
        "precision_weighted": weighted[0],
        "recall_weighted": weighted[1],
        "f1_weighted": weighted[2],
        "confusion_matrix": matrix.tolist(),
    }


def print_model_comparison(results):
    print("\n" + "=" * 70)
    print("BẢNG SO SÁNH CÁC MÔ HÌNH")
    print("=" * 70)
    print(f"{'Mô hình':<34}{'Accuracy':>10}{'Precision':>12}{'Recall':>10}{'F1':>10}")

    for item in results:
        print(
            f"{item['model']:<34}"
            f"{item['accuracy']:>10.4f}"
            f"{item['precision_macro']:>12.4f}"
            f"{item['recall_macro']:>10.4f}"
            f"{item['f1_macro']:>10.4f}"
        )
