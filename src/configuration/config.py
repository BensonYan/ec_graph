import os
from pathlib import Path

# 1. Project paths
ROOT_DIR = Path(__file__).parent.parent.parent


def _load_env_file(path: Path) -> None:
    """Load simple KEY=VALUE pairs from .env without requiring extra packages."""
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


_load_env_file(ROOT_DIR / ".env")


def _get_env(name: str, default: str = "") -> str:
    return os.getenv(name, default)


def _get_int_env(name: str, default: int) -> int:
    value = _get_env(name)
    return int(value) if value else default


def _get_float_env(name: str, default: float) -> float:
    value = _get_env(name)
    return float(value) if value else default


DATA_DIR = ROOT_DIR / "data"
NER_DIR = "ner"
RAW_DATA_DIR = DATA_DIR / NER_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / NER_DIR / "processed"

LOG_DIR = ROOT_DIR / "logs"
CHECKPOINT_DIR = ROOT_DIR / "checkpoints"

# Web static directory
WEB_STATIC_DIR = ROOT_DIR / "src" / "web" / "static"

# 2. Data files and model settings
RAW_DATA_FILE = str(RAW_DATA_DIR / "data.json")
MODEL_NAME = _get_env("MODEL_NAME", "google-bert/bert-base-chinese")

# 3. Training hyperparameters
BATCH_SIZE = _get_int_env("BATCH_SIZE", 2)
EPOCHS = _get_int_env("EPOCHS", 5)
LEARNING_RATE = _get_float_env("LEARNING_RATE", 5e-5)
SAVE_STEPS = _get_int_env("SAVE_STEPS", 20)

# 4. NER labels
LABELS = ["B", "I", "O"]

# 5. Database and API configuration
MYSQL_CONFIG = {
    "host": _get_env("MYSQL_HOST", "localhost"),
    "port": _get_int_env("MYSQL_PORT", 3306),
    "user": _get_env("MYSQL_USER", "root"),
    "password": _get_env("MYSQL_PASSWORD"),
    "database": _get_env("MYSQL_DATABASE", "gmall"),
}

NEO4J_CONFIG = {
    "uri": _get_env("NEO4J_URI", "neo4j://localhost:7687"),
    "auth": (
        _get_env("NEO4J_USERNAME", "neo4j"),
        _get_env("NEO4J_PASSWORD"),
    ),
}

API_KEY = _get_env("DEEPSEEK_API_KEY")

HF_ENDPOINT = _get_env("HF_ENDPOINT")
if HF_ENDPOINT:
    os.environ.setdefault("HF_ENDPOINT", HF_ENDPOINT)
