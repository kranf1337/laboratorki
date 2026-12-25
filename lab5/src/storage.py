"""Чтение и запись сохранений обсерватории."""

import json
from pathlib import Path

REQUIRED_FIELDS = ("current_room", "collected", "dome_status")


def validate_state(state):
    """Проверяет структуру сохранения до записи или загрузки."""
    if not isinstance(state, dict):
        raise ValueError("Ожидался объект JSON.")
    for field in REQUIRED_FIELDS:
        if field not in state:
            raise KeyError(f"Отсутствует обязательное поле: {field}")

    room = state["current_room"]
    if not isinstance(room, str) or not room.strip():
        raise ValueError("Некорректное название комнаты.")
    parts = state["collected"]
    if not isinstance(parts, list) or not all(isinstance(p, str) for p in parts):
        raise ValueError("Детали должны быть списком строк.")
    if len(parts) != len(set(parts)):
        raise ValueError("В списке есть повторяющиеся детали.")
    if state["dome_status"] not in ("closed", "fixed"):
        raise ValueError("Неизвестный статус купола.")


def save_state(path, state):
    """Заменяет предыдущее сохранение только после успешной записи."""
    validate_state(state)
    path = Path(path)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    temp.replace(path)


def load_state(path):
    state = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_state(state)
    return state
