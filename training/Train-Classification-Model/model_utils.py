import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


def create_tfidf_vectorizer():
    return TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        min_df=1,
        sublinear_tf=True,
    )


def train_svm_classifier(texts, labels):
    model = Pipeline([
        ("tfidf", create_tfidf_vectorizer()),
        ("svm", LinearSVC(class_weight="balanced", random_state=42)),
    ])
    model.fit(texts, labels)
    return model


def train_logistic_classifier(texts, labels):
    model = Pipeline([
        ("tfidf", create_tfidf_vectorizer()),
        ("logistic", LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42,
        )),
    ])
    model.fit(texts, labels)
    return model


def save_sklearn_model(model, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    print(f"Đã lưu mô hình tại: {path}")


def predict_fasttext_labels(model, texts):
    predictions, _ = model.predict(list(texts), k=1)
    return [
        (
            prediction[0]
            if isinstance(prediction, (list, tuple))
            else prediction
        ).replace("__label__", "", 1)
        for prediction in predictions
    ]
