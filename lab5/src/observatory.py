# -*- coding: utf-8 -*-
"""Модуль предметной области «Побег из заброшенной обсерватории» (Lab 4 + Lab 5)."""

import math
import random

# --- Константы ---
DOME = "dome"
LIBRARY = "library"
BASEMENT = "basement"
MECHANIC = "mechanic"
EXIT = "exit"

START_ROOM = DOME
GEAR_TEETH = 12

# --- Списки и Словари (Требование ЛР4) ---
rooms = [DOME, LIBRARY, BASEMENT, MECHANIC, EXIT]

descriptions = {
    DOME: "Главный купол обсерватории. Телескоп разбит, механизм заклинен.",
    LIBRARY: "Библиотека. Пыльные книги, шкаф с оптикой.",
    BASEMENT: "Подвал. Ящики с запчастями, сырость.",
    MECHANIC: "Механическая мастерская. Механизм купола и верстак.",
    EXIT: "Выход из обсерватории. Ночь, звёзды, свежий воздух."
}

exits = {
    DOME: [LIBRARY, BASEMENT],
    LIBRARY: [DOME, MECHANIC],
    BASEMENT: [DOME, MECHANIC],
    MECHANIC: [LIBRARY, BASEMENT, EXIT],
    EXIT: [MECHANIC]
}

# --- Функции (ЛР4) ---

def describe(room):
    """Возвращает описание комнаты (использует словарь)."""
    return descriptions.get(room, "Неизвестное помещение.")

def move(room, direction, silent=False):
    """Перемещение между комнатами (использует словарь exits)."""
    if direction in exits.get(room, []):
        if not silent:
            print(f"Вы переходите в: {direction}")
        return direction
    if not silent:
        print("Нет такого перехода.")
    return room

def add_part(parts, p):
    """Добавляет деталь в множество (set). Возвращает обновленное множество."""
    parts.add(p)
    return parts

def has_all(parts, needed):
    """Проверяет, все ли необходимые детали собраны (использует set)."""
    return needed.issubset(parts)

def dome_rotation_angle():
    """Расчёт угла поворота купола через math."""
    return math.degrees(2 * math.pi / GEAR_TEETH)

def random_event():
    """Случайное событие."""
    roll = random.randint(1, 10)
    if roll <= 2:
        return "creak"
    elif roll <= 4:
        return "tool"
    elif roll <= 5:
        return "note"
    return ""

def event_text(event):
    """Текст события."""
    if event == "creak":
        return "Слышен скрип: где-то наверху скрипит механизм купола..."
    elif event == "tool":
        return "С полки падает инструмент! Вы чудом успеваете отскочить."
    elif event == "note":
        return "Вы находите записку: «Оптика лежит в библиотеке, шестерёнка — в подвале»."
    return ""

# --- Генераторы списков (Требование ЛР4) ---

def get_long_parts(parts):
    """Генератор: возвращает детали длиннее 3 символов."""
    return [p for p in parts if len(p) > 3]

def get_uppercase_rooms():
    """Генератор: возвращает список комнат в верхнем регистре."""
    return [r.upper() for r in rooms]

def show_help():
    print("Команды: help, look, go <направление>, take <деталь>, use mechanism, exit, save, load, quit.")

# --- ЛР5: генераторы и работа с деталями ---

ALL_DETAILS = ["lens", "gear"]
REQUIRED_DETAILS = ["lens", "gear"]

OBJECTS_BY_ROOM = {
    DOME: ["telescope", "broken_mechanism"],
    LIBRARY: ["books", "lens"],
    BASEMENT: ["boxes", "gear"],
    MECHANIC: ["workbench", "mechanism"],
    EXIT: ["stars"],
}

def get_collected(all_details, inventory):
    """Собранные детали (list comprehension)."""
    return [d for d in all_details if d in inventory]

def get_missing(required_details, inventory):
    """Недостающие детали (list comprehension)."""
    return [d for d in required_details if d not in inventory]

def available_objects(room, inventory=(), dome_status="closed"):
    """Возвращает только оставшиеся в комнате объекты."""
    objects = OBJECTS_BY_ROOM.get(room, [])
    return [
        "mechanism" if obj == "broken_mechanism" and dome_status == "fixed" else obj
        for obj in objects if obj not in inventory
    ]


def final_readiness(inventory, dome_status, room=None):
    """Показывает выполненные условия и текущий этап пути."""
    conditions = [
        ("all_details_collected", has_all(inventory, set(REQUIRED_DETAILS))),
        ("dome_fixed", dome_status == "fixed"),
        ("in_mechanic", room == MECHANIC),
        ("at_exit", room == EXIT),
    ]
    return [name for name, done in conditions if done]


def check_game_state(state):
    """Проверяет, что сохранение соответствует карте и правилам игры."""
    if state["current_room"] not in rooms:
        raise ValueError("Неизвестная комната.")
    parts = set(state["collected"])
    if not parts.issubset(ALL_DETAILS):
        raise ValueError("Неизвестная деталь.")
    if state["dome_status"] == "fixed" and not set(REQUIRED_DETAILS).issubset(parts):
        raise ValueError("Для починенного купола нужны обе детали.")
