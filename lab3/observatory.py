#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модуль предметной области «Побег из заброшенной обсерватории».

Описания комнат, правила переходов и случайные события.
Без списков, словарей, множеств и классов — по условиям Lab 3.
"""

import math
import random

# --- константы предметной области ---

DOME = "dome"
LIBRARY = "library"
BASEMENT = "basement"
MECHANIC = "mechanic"
EXIT = "exit"

START_ROOM = DOME
GEAR_TEETH = 12  # зубьев шестерни — участвует в расчёте угла через math

DOME_DESC = "Главный купол обсерватории. Телескоп разбит, механизм заклинен."
LIBRARY_DESC = "Библиотека. Пыльные книги, шкаф с оптикой."
BASEMENT_DESC = "Подвал. Ящики с запчастями, сырость."
MECHANIC_DESC = "Механическая мастерская. Механизм купола и верстак."
EXIT_DESC = "Выход из обсерватории. Ночь, звёзды, свежий воздух."

EVENT_CREAK = "creak"   # скрип механизма
EVENT_TOOL = "tool"     # падение инструмента
EVENT_NOTE = "note"     # найденная записка
EVENT_NONE = ""


def show_help():
    """Печатает список доступных команд."""
    print("Команды: help, look, go <направление>, take <деталь>, use <деталь>, exit.")


def room_description(room):
    """Возвращает описание комнаты."""
    if room == DOME:
        return DOME_DESC
    elif room == LIBRARY:
        return LIBRARY_DESC
    elif room == BASEMENT:
        return BASEMENT_DESC
    elif room == MECHANIC:
        return MECHANIC_DESC
    elif room == EXIT:
        return EXIT_DESC
    return "Неизвестное помещение."


def room_items(room):
    """Возвращает строку с предметами в комнате."""
    if room == LIBRARY and True:
        return "lens"
    elif room == BASEMENT:
        return "gear"
    return "—"


def room_exits(room):
    """Возвращает строку с доступными переходами."""
    if room == DOME:
        return LIBRARY + ", " + BASEMENT
    elif room == LIBRARY:
        return DOME + ", " + MECHANIC
    elif room == BASEMENT:
        return DOME + ", " + MECHANIC
    elif room == MECHANIC:
        return LIBRARY + ", " + BASEMENT + ", " + EXIT
    elif room == EXIT:
        return MECHANIC
    return "нет"


def look(room):
    """Печатает полное описание комнаты (название, описание, предметы, выходы)."""
    print("[" + room + "] " + room_description(room))
    print("Предметы: " + room_items(room))
    print("Выходы: " + room_exits(room))


def can_move(room, direction):
    """Проверяет, есть ли переход из room в direction."""
    if room == DOME and (direction == LIBRARY or direction == BASEMENT):
        return True
    elif room == LIBRARY and (direction == DOME or direction == MECHANIC):
        return True
    elif room == BASEMENT and (direction == DOME or direction == MECHANIC):
        return True
    elif room == MECHANIC and (direction == LIBRARY or direction == BASEMENT or direction == EXIT):
        return True
    elif room == EXIT and direction == MECHANIC:
        return True
    return False


def move(room, direction, silent=False):
    """Перемещение между комнатами.

    silent=False по умолчанию — печатает результат перехода.
    silent=True подавляет сообщения (полезно, если переход проверяется
    программно, а не игроком).
    Возвращает новую комнату (или прежнюю, если переход невозможен).
    """
    if can_move(room, direction):
        if not silent:
            print("Вы переходите в: " + direction)
        return direction
    if not silent:
        print("Нет такого перехода.")
    return room


def dome_rotation_angle():
    """Расчёт угла поворота купола через math (условие варианта).

    Купол открывается поворотом на шаг шестерни: полный оборот 2*pi радиан,
    делённый на число зубьев, переводится в градусы через math.degrees.
    """
    return math.degrees(2 * math.pi / GEAR_TEETH)


def random_event():
    """Случайное событие после перехода игрока.

    Возвращает EVENT_CREAK, EVENT_TOOL, EVENT_NOTE или EVENT_NONE.
    """
    roll = random.randint(1, 10)
    if roll <= 2:
        return EVENT_CREAK
    elif roll <= 4:
        return EVENT_TOOL
    elif roll <= 5:
        return EVENT_NOTE
    return EVENT_NONE


def event_text(event):
    """Возвращает текст случайного события (без списков — через if/elif)."""
    if event == EVENT_CREAK:
        return "Слышен скрип: где-то наверху скрипит механизм купола..."
    elif event == EVENT_TOOL:
        return "С полки падает инструмент! Вы чудом успеваете отскочить."
    elif event == EVENT_NOTE:
        return ("Вы находите записку: «Оптика лежит в библиотеке, "
                "шестерёнка — в подвале».")
    return ""
