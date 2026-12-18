# -*- coding: utf-8 -*-
"""Модуль хранения состояния обсерватории в JSON (Lab 5, вариант 2)."""

import json

REQUIRED_FIELDS = ("current_room", "collected", "dome_status")


def save_state(path, state):
    """Сохраняет состояние обсерватории в JSON-файл."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def load_state(path):
    """Загружает состояние из JSON-файла и проверяет обязательные поля."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    for field in REQUIRED_FIELDS:
        if field not in data:
            raise KeyError(f"Отсутствует обязательное поле: {field}")
    return data
