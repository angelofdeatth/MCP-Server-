# config.py
from pathlib import Path

# Базовая директория проекта
BASE_DIR = Path(__file__).parent

# Директории
WORKSPACE_DIR = BASE_DIR / "workspace"
INPUT_DIR = WORKSPACE_DIR / "input"
OUTPUT_DIR = WORKSPACE_DIR / "output"
TEMP_DIR = WORKSPACE_DIR / "temp"
LOGS_DIR = BASE_DIR / "logs"

# Создаем директории при импорте
for directory in [INPUT_DIR, OUTPUT_DIR, TEMP_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Настройки сервера
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8000

# Настройки агентов
AGENT_DELAY = 1.0  # Задержка для имитации работы (секунды)

# Настройки логирования
LOG_FILE = LOGS_DIR / "orchestrator.log"
LOG_LEVEL = "INFO"