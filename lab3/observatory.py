# -*- coding: utf-8 -*-
"""Модуль предметной области: Побег из заброшенной обсерватории."""

import math
import random

# Глобальные переменные состояния игры
current_room = "dome"
has_lens = False
has_gear = False
game_won = False

# ---------- Расчёт угла поворота купола (math) ----------
def dome_angle(degrees):
    """Нормализует угол в [0, 360) и переводит в радианы."""
    normalized = degrees % 360.0
    return math.radians(normalized)

def describe_dome(degrees):
    """Текстовое описание положения купола."""
    rad = dome_angle(degrees)
    deg = math.degrees(rad)
    
    if math.isclose(deg, 0.0, abs_tol=1e-6):
        return "Купол смотрит строго на север (0°)."
    elif math.isclose(deg, 90.0, abs_tol=1e-6):
        return "Купол направлен на восток (90°)."
    elif math.isclose(deg, 180.0, abs_tol=1e-6):
        return "Купол направлен на юг (180°)."
    elif math.isclose(deg, 270.0, abs_tol=1e-6):
        return "Купол направлен на запад (270°)."
    else:
        return "Купол повёрнут на " + str(round(deg, 1)) + "°."

# ---------- Случайные события ----------
def event_squeak():
    print("🔧 Событие: скрип механизма купола раздался в тишине.")

def event_tool_drop():
    print("🛠 Событие: вы уронили инструмент. Эхо прокатилось по обсерватории.")

def event_found_note():
    print("📜 Событие: вы нашли записку с расчётами угла купола (45°).")
    print("   " + describe_dome(45.0))

def random_event():
    """Запускает случайное событие с вероятностью 25%."""
    if random.random() > 0.25:
        return

    roll = random.randint(1, 100)
    if roll <= 40:
        event_squeak()
    elif roll <= 70:
        event_tool_drop()
    else:
        event_found_note()

# ---------- Действия ----------
def show_help():
    """Выводит список команд."""
    print("Команды:")
    print("  help             — показать помощь")
    print("  look             — осмотреть комнату")
    print("  move <room>      — перейти в комнату")
    print("  take <item>      — взять предмет")
    print("  use mechanism    — починить механизм купола")
    print("  exit             — выйти из обсерватории")

def look(room):
    """Осматривает комнату."""
    if room == "dome":
        print("[dome] Главный купол обсерватории. Телескоп разбит, механизм заклинен.")
        print("Предметы: —")
        print("Выходы: library, basement")
    elif room == "library":
        print("[library] Библиотека. Пыльные книги, шкаф с оптикой.")
        if not has_lens:
            print("Предметы: lens")
        else:
            print("Предметы: —")
        print("Выходы: dome, mechanic")
    elif room == "basement":
        print("[basement] Подвал. Ящики с запчастями, сырость.")
        if not has_gear:
            print("Предметы: gear")
        else:
            print("Предметы: —")
        print("Выходы: dome, mechanic")
    elif room == "mechanic":
        print("[mechanic] Механическая мастерская. Механизм купола и верстак.")
        print("Предметы: —")
        print("Выходы: library, basement, exit")
    elif room == "exit":
        print("[exit] Выход из обсерватории. Ночное небо.")
        print("Предметы: —")
        print("Выходы: mechanic")

def move(room, direction, silent=False):
    """Перемещает из комнаты room в direction. Возвращает новую комнату."""
    ok = False
    
    if room == "dome" and (direction == "library" or direction == "basement"):
        ok = True
    elif room == "library" and (direction == "dome" or direction == "mechanic"):
        ok = True
    elif room == "basement" and (direction == "dome" or direction == "mechanic"):
        ok = True
    elif room == "mechanic" and (direction == "library" or direction == "basement" or direction == "exit"):
        ok = True
    elif room == "exit" and direction == "mechanic":
        ok = True

    if not ok:
        if not silent:
            print("Нет такого перехода.")
        return room

    if not silent:
        print("Вы в комнате: " + direction)

    if direction == "dome":
        print("  " + describe_dome(0.0))

    random_event()
    return direction
