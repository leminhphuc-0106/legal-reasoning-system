import os

PROJECT_DIR = os.environ.get(
    "XKT_PROJECT_DIR",
    "/content/drive/MyDrive/Project/Xet_Khen_Thuong/Fine-Tune-Vi-T5-Tach-Cau",
)

MODEL_DIR = os.environ.get(
    "XKT_MODEL_DIR",
    "/content/drive/MyDrive/Project/Xet_Khen_Thuong/Models/Vi-T5-Base-Tach-Cau",
)

DATA_TRAIN_PATH = os.path.join(PROJECT_DIR, "data", "train")
DATA_TEST_PATH = os.path.join(PROJECT_DIR, "data", "test")
CHECKPOINT_DIR = os.path.join(PROJECT_DIR, "Checkpoints")
SAVE_PATH = MODEL_DIR

MODEL_NAME = "VietAI/vit5-base"
MAX_LENGTH = 512

NUM_TRAIN_EPOCHS = 4
PER_DEVICE_TRAIN_BATCH_SIZE = 1
PER_DEVICE_EVAL_BATCH_SIZE = 1
GRADIENT_ACCUMULATION_STEPS = 8
LEARNING_RATE = 2e-5
WEIGHT_DECAY = 0.01
WARMUP_RATIO = 0.05
LR_SCHEDULER_TYPE = "cosine"
SAVE_TOTAL_LIMIT = 3
REPORT_TO = "none"

LOGGING_FRACTION = 20
PREDICT_WITH_GENERATE = True
USE_BF16 = True
