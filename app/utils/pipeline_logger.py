# Ghi lại kết quả từng bước của pipeline (phân đoạn, kế thừa ngữ cảnh, ViT5,
# phân loại câu, GLiNER, Knowledge Graph, mapping, Qwen) vào một file txt theo mỗi lượt chạy.
import json
from datetime import datetime
from pathlib import Path
from threading import Lock

# Thư mục gốc của project (app/utils/pipeline_logger.py -> app -> project root).
LOG_DIR = Path(__file__).resolve().parents[2] / "result" / "full_pipeline"

_loggers: dict[str, "PipelineLogger"] = {}
_registry_lock = Lock()


class PipelineLogger:
    """Ghi nhật ký kết quả của một lượt chạy full luồng vào file txt."""

    def __init__(self, run_id: str | None = None):
        self.started_at = datetime.now()
        self.run_id = run_id or self.started_at.strftime("%Y%m%d_%H%M%S_%f")[:-3]
        self.path = LOG_DIR / f"{self.run_id}.txt"
        self._lock = Lock()

        LOG_DIR.mkdir(parents=True, exist_ok=True)
        self._write(
            "=" * 80 + "\n"
            "NHẬT KÝ PIPELINE XÉT KHEN THƯỞNG\n"
            f"Mã lượt chạy: {self.run_id}\n"
            f"Bắt đầu: {self.started_at.strftime('%Y-%m-%d %H:%M:%S')}\n"
            + "=" * 80 + "\n"
        )

    def _write(self, content: str) -> None:
        # Lỗi ghi log không được làm gián đoạn pipeline chính.
        with self._lock:
            try:
                with self.path.open("a", encoding="utf-8") as file:
                    file.write(content)
            except OSError as error:
                print(f"Không ghi được file log pipeline: {error}")

    def section(self, title: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._write(
            "\n" + "-" * 80 + "\n"
            f"[{timestamp}] {title}\n"
            + "-" * 80 + "\n"
        )

    def text(self, title: str, content: str) -> None:
        self.section(title)
        self._write(f"{content}\n")

    def json(self, title: str, data) -> None:
        self.section(title)
        try:
            content = json.dumps(data, ensure_ascii=False, indent=2, default=str)
        except (TypeError, ValueError):
            content = str(data)
        self._write(f"{content}\n")

    def message(self, title: str, message: str) -> None:
        self.section(title)
        self._write(f"{message}\n")


def start_logger(run_id: str | None = None) -> PipelineLogger:
    """Tạo logger cho một lượt chạy mới và lưu vào registry để dùng lại ở bước sau."""
    logger = PipelineLogger(run_id=run_id)
    with _registry_lock:
        _loggers[logger.run_id] = logger
    return logger


def get_logger(run_id: str | None) -> PipelineLogger | None:
    if not run_id:
        return None
    with _registry_lock:
        return _loggers.get(run_id)
