# Lưu dấu vân tay (SHA-256) của file luật giữa các lượt chạy.
# Nhờ đó nếu người dùng không đổi file luật thì bỏ qua bước xây dựng lại
# (phân đoạn, kế thừa ngữ cảnh, ViT5, lọc câu, GLiNER, build graph)
# và chỉ chạy bước so khớp hồ sơ với luật đã có trong Knowledge Graph.
import hashlib
import json
from datetime import datetime
from pathlib import Path
from threading import Lock

CACHE_FILE = (
    Path(__file__).resolve().parents[2]
    / "result"
    / "full_pipeline"
    / "criteria_cache.json"
)

_lock = Lock()


def compute_hash(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def load_cache() -> dict:
    if not CACHE_FILE.exists():
        return {}
    try:
        with CACHE_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, ValueError):
        return {}


def is_same_law(content: bytes) -> bool:
    """True nếu file luật trùng với file đã xây dựng Knowledge Graph lần trước."""
    cached = load_cache()
    return bool(cached) and cached.get("sha256") == compute_hash(content)


def save_cache(content: bytes, file_name: str | None = None) -> None:
    """Ghi lại dấu vân tay của file luật sau khi build graph thành công."""
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "sha256": compute_hash(content),
        "file_name": file_name,
        "built_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    with _lock:
        with CACHE_FILE.open("w", encoding="utf-8") as file:
            json.dump(payload, file, ensure_ascii=False, indent=2)
