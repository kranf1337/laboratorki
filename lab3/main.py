#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Побег из заброшенной обсерватории — Lab 3, вариант 2.

Игровая логика разбита на функции; данные комнат — в модуле observatory.
"""

import random

import observatory

# Фиксированный seed — воспроизводимость случайных событий при отладке.
random.seed(42)

# Состояние игрока (без словарей и классов — отдельные переменные).
has_lens = False
has_gear = False


def take_item(arg, room):
    """Попытка подобрать предмет. Меняет глобальное состояние has_lens/has_gear."""
    global has_lens, has_gear

    if arg == "lens":
        if room != observatory.LIBRARY:
            print("lens находится в " + observatory.LIBRARY + ".")
        elif has_lens:
            print("lens уже взят.")
        else:
            has_lens = True
            print("Вы взяли lens (линзу).")
    elif arg == "gear":
        if room != observatory.BASEMENT:
            print("gear находится в " + observatory.BASEMENT + ".")
        elif has_gear:
            print("gear уже взят.")
        else:
            has_gear = True
            print("Вы взяли gear (шестерёнку).")
    else:
        print("Здесь нечего взять: '" + arg + "'.")


def missing_parts():
    """Возвращает строку со списком недостающих деталей."""
    if not has_lens and not has_gear:
        return "lens и gear"
    elif not has_lens:
        return "lens"
    elif not has_gear:
        return "gear"
    return ""


def use_mechanism(room):
    """Использование механизма в мастерской. Возвращает True при победе."""
    if room != observatory.MECHANIC:
        print("Механизм находится в " + observatory.MECHANIC + ".")
        return False

    if not (has_lens and has_gear):
        print("Для починки нужны обе детали. Не хватает: " + missing_parts() + ".")
        return False

    angle = observatory.dome_rotation_angle()
    print("Шестерня на " + str(observatory.GEAR_TEETH) + " зубьев: купол должен "
          + "повернуться на " + format(angle, ".1f") + " градусов.")
    print("")
    print("*** Победа! Механизм купола починен. Вы выходите через exit. ***")
    return True


def handle_go(arg, room):
    """Обработка команды go. Возвращает новую комнату."""
    new_room = observatory.move(room, arg)
    # Случайное событие срабатывает после успешного перехода.
    if new_room != room:
        event = observatory.random_event()
        text = observatory.event_text(event)
        if text != "":
            print(text)
    return new_room


def handle_exit_command(room):
    """Обработка команды exit (подсказка игроку)."""
    if room == observatory.EXIT:
        print("Сначала почините механизм купола в "
              + observatory.MECHANIC + " (use mechanism).")
    else:
        print("Выход находится в комнате " + observatory.EXIT
              + ". Доберитесь до " + observatory.MECHANIC + " → " + observatory.EXIT + ".")


def game_loop():
    """Главный игровой цикл."""
    global has_lens, has_gear

    room = observatory.START_ROOM

    print("Почините механизм купола и выйдите через exit.")
    observatory.show_help()
    print("")
    observatory.look(room)

    while True:
        line = input("\n> ").strip().lower()
        if line == "":
            continue

        # Разбор ввода вручную — без split (чтобы не создавать списки).
        sp = line.find(" ")
        if sp == -1:
            cmd = line
            arg = ""
        else:
            cmd = line[:sp]
            arg = line[sp + 1:].strip()

        if cmd == "help":
            observatory.show_help()
        elif cmd == "look":
            observatory.look(room)
        elif cmd == "go":
            room = handle_go(arg, room)
        elif cmd == "take":
            take_item(arg, room)
        elif cmd == "use":
            if use_mechanism(room):
                break
        elif cmd == "exit":
            handle_exit_command(room)
        else:
            print("Неизвестная команда. Введите help.")


if __name__ == "__main__":
    game_loop()
