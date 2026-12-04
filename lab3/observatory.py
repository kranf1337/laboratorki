# -*- coding: utf-8 -*-
"""Модуль игры «Побег из заброшенной обсерватории» (Вариант 2, лаб. №3).

Содержит:
  - описание комнат (купол, библиотека, подвал, механическая, выход);
  - функции show_help(), look(room), move(room, direction, silent=False),
    random_event();
  - расчёт угла поворота купола через math (условно).
"""

import math
import random


# ---------- Описание комнат ----------
# Каждая комната: название, описание, предметы, выходы.

ROOMS = {
    "dome": {
        "title": "Главный купол обсерватории",
        "desc": "Телескоп разбит, механизм заклинен.",
        "items": [],
        "exits": ["library", "basement"],
    },
    "library": {
        "title": "Библиотека",
        "desc": "Пыльные книги, шкаф с оптикой.",
        "items": ["lens"],
        "exits": ["dome", "mechanic"],
    },
    "basement": {
        "title": "Подвал",
        "desc": "Ящики с запчастями, сырость.",
        "items": ["gear"],
        "exits": ["dome", "mechanic"],
    },
    "mechanic": {
        "title": "Механическая мастерская",
        "desc": "Механизм купола и верстак.",
        "items": [],
        "exits": ["library", "basement", "exit"],
    },
    "exit": {
        "title": "Выход из обсерватории",
        "desc": "Ночное небо.",
        "items": [],
        "exits": ["mechanic"],
    },
}

START_ROOM = "dome"


# ---------- Расчёт угла купола через math ----------

def dome_angle(degrees: float) -> float:
    """Нормализует угол в [0, 360) и переводит в радианы."""
    normalized = degrees % 360.0
    return math.radians(normalized)


def describe_dome(degrees: float) -> str:
    """Текстовое описание положения купола."""
    rad = dome_angle(degrees)
    deg = math.degrees(rad)
    if math.isclose(deg, 0.0, abs_tol=1e-6):
        return "Купол смотрит строго на север (0°)."
    if math.isclose(deg, 90.0, abs_tol=1e-6):
        return "Купол направлен на восток (90°)."
    if math.isclose(deg, 180.0, abs_tol=1e-6):
        return "Купол направлен на юг (180°)."
    if math.isclose(deg, 270.0, abs_tol=1e-6):
        return "Купол направлен на запад (270°)."
    return f"Купол повёрнут на {deg:.1f}°."


# ---------- Случайные события ----------

def _event_squeak() -> None:
    print("🔧 Событие: скрип механизма купола раздался в тишине.")


def _event_tool_drop() -> None:
    print("🛠 Событие: вы уронили инструмент. Эхо прокатилось по обсерватории.")


def _event_found_note() -> None:
    print("📜 Событие: вы нашли записку с расчётами угла купола (45°).")
    print("   " + describe_dome(45.0))


_EVENTS = [
    (_event_squeak, 0.4),
    (_event_tool_drop, 0.3),
    (_event_found_note, 0.3),
]


def random_event(chance: float = 0.25) -> str:
    """С шансом `chance` запускает одно случайное событие.

    Возвращает имя сработавшего события или "none".
    """
    if random.random() > chance:
        return "none"
    funcs, weights = zip(*_EVENTS)
    chosen = random.choices(funcs, weights=weights, k=1)[0]
    chosen()
    return chosen.__name__


# ---------- Действия ----------

def show_help() -> None:
    """Выводит список команд."""
    print("Команды:")
    print("  help             — показать помощь")
    print("  look             — осмотреть комнату")
    print("  move <room>      — перейти в комнату")
    print("  take <item>      — взять предмет")
    print("  use mechanism    — починить механизм купола")
    print("  exit             — выйти из обсерватории")


def look(room: str, inventory: list = None) -> None:
    """Осматривает комнату `room` (с учётом уже взятых предметов)."""
    if room not in ROOMS:
        print("Такой комнаты нет.")
        return
    info = ROOMS[room]
    print(f"[{room}] {info['title']}. {info['desc']}")
    inventory = inventory or []
    items = [i for i in info["items"] if i not in inventory]
    print("Предметы: " + (", ".join(items) if items else "—"))
    print("Выходы: " + ", ".join(info["exits"]))


def move(room: str, direction: str, silent: bool = False) -> str:
    """Перемещает из комнаты `room` в `direction`.

    silent=True — без сообщения о переходе (для внутренних вызовов).
    Возвращает новую комнату (или старую, если перехода нет).
    При переходе в dome выводит расчёт угла поворота купола через math.
    """
    if room not in ROOMS or direction not in ROOMS[room]["exits"]:
        if not silent:
            print("Нет такого перехода.")
        return room

    if not silent:
        print("Вы в комнате: " + direction)

    # Условный расчёт угла поворота купола при входе в dome
    if direction == "dome":
        print("  " + describe_dome(0.0))

    # Случайное событие при перемещении
    random_event()

    return direction
