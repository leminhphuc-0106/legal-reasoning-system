import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def mount_drive_if_colab():
    try:
        from google.colab import drive
    except ImportError:
        return
    drive.mount("/content/drive")


if __name__ == "__main__":
    mount_drive_if_colab()
    from src.train import run_training

    run_training()
