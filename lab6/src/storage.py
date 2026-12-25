"""Сохранение в формате лабораторной работы № 5."""

import json
from pathlib import Path


class SaveManager:
    def __init__(self, path="observatory_save.json"):
        self.path = Path(path)

    def save(self, state):
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(state, file, ensure_ascii=False, indent=2)

    def load(self):
        with self.path.open(encoding="utf-8") as file:
            state = json.load(file)
        if not isinstance(state, dict):
            raise ValueError("Ожидался объект JSON.")
        for field in ("current_room", "collected", "dome_status"):
            if field not in state:
                raise KeyError(f"Отсутствует поле {field}")
        parts = state["collected"]
        if not isinstance(parts, list) or not all(isinstance(p, str) for p in parts):
            raise ValueError("Неверный список деталей.")
        if not isinstance(state["current_room"], str):
            raise ValueError("Неверное название комнаты.")
        if state["dome_status"] not in ("closed", "fixed"):
            raise ValueError("Неверное состояние купола.")
        return state
