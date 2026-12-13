from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parents[1]
DATA_DIR = BASE_DIR / "data"

TRAIN_PATH = DATA_DIR / "train.txt"
TEST_PATH = DATA_DIR / "test.txt"

MODEL_DIR = PROJECT_ROOT / "models"
FASTTEXT_MODEL_PATH = MODEL_DIR / "Fast_text_model" / "fast_text_model.bin"
SVM_MODEL_PATH = MODEL_DIR / "SVM_Model" / "svm_model.joblib"
LOGISTIC_MODEL_PATH = (
    MODEL_DIR
    / "Logistic_Regression_Model"
    / "logistic_regression_model.joblib"
)

LABEL_ORDER = ["KEEP", "DROP"]
