#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Побег из заброшенной обсерватории — Lab 4 + Lab 5, вариант 2."""

import random
import observatory
import storage

# Фиксированный seed (требование ЛР3)
random.seed(42)

SAVE_PATH = "observatory_save.json"


def main():
    """Главная функция игры."""
    room = observatory.START_ROOM
    parts = set()
    needed_parts = {"lens", "gear"}
    dome_status = "closed"

    print("Почините механизм купола и выйдите через exit.")
    observatory.show_help()
    print(f"Доступные комнаты: {observatory.get_uppercase_rooms()}")
    print("")
    print(f"[{room}] {observatory.describe(room)}")

    while True:
        try:
            line = input("\n> ").strip().lower()
        except EOFError:
            break

        if not line:
            continue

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
            print(f"[{room}] {observatory.describe(room)}")
            long_rooms = [r for r in observatory.rooms if len(r) > 5]
            print(f"Комнаты с длинным названием: {long_rooms}")
            print(f"Объекты в комнате: {list(observatory.available_objects(room))}")
            print(f"Собрано: {observatory.get_collected(observatory.ALL_DETAILS, parts)}")
            print(f"Не хватает: {observatory.get_missing(observatory.REQUIRED_DETAILS, parts)}")
            print(f"Готовность к финалу: {list(observatory.final_readiness(parts, dome_status, room))}")

        elif cmd == "go":
            new_room = observatory.move(room, arg)
            if new_room != room:
                room = new_room
                event = observatory.random_event()
                text = observatory.event_text(event)
                if text:
                    print(text)

        elif cmd == "take":
            if arg in ("lens", "gear"):
                if room == observatory.LIBRARY and arg == "lens":
                    observatory.add_part(parts, "lens")
                    print("Вы взяли lens (линзу).")
                elif room == observatory.BASEMENT and arg == "gear":
                    observatory.add_part(parts, "gear")
                    print("Вы взяли gear (шестерёнку).")
                else:
                    print(f"{arg} находится не здесь.")
            else:
                print("Здесь нечего взять.")

        elif cmd == "use":
            if arg == "mechanism" and room == observatory.MECHANIC:
                if observatory.has_all(parts, needed_parts):
                    dome_status = "fixed"
                    angle = observatory.dome_rotation_angle()
                    print(f"Шестерня на {observatory.GEAR_TEETH} зубьев: купол должен повернуться на {angle:.1f} градусов.")
                    print("\n*** Победа! Механизм купола починен. Вы выходите через exit. ***")
                    break
                else:
                    missing = needed_parts - parts
                    print(f"Для починки нужны обе детали. Не хватает: {', '.join(missing)}.")
            elif arg == "mechanism":
                print("Механизм находится в mechanic.")
            else:
                print("Здесь это использовать нельзя.")

        elif cmd == "exit":
            if room == observatory.EXIT:
                print("Сначала почините механизм купола в mechanic (use mechanism).")
            else:
                print("Выход находится в комнате exit. Доберитесь до mechanic -> exit.")

        elif cmd == "save":
            state = {
                "current_room": room,
                "collected": sorted(parts),
                "dome_status": dome_status,
            }
            storage.save_state(SAVE_PATH, state)
            print(f"Состояние сохранено в {SAVE_PATH}.")

        elif cmd == "load":
            try:
                state = storage.load_state(SAVE_PATH)
            except FileNotFoundError:
                print("Файл сохранения не найден.")
            except (ValueError, KeyError) as e:
                print(f"Ошибка загрузки: {e}")
            else:
                room = state["current_room"]
                parts = set(state["collected"])
                dome_status = state["dome_status"]
                print(f"Состояние загружено. Комната: {room}, детали: {sorted(parts)}, купол: {dome_status}.")

        else:
            print("Неизвестная команда. Введите help.")


if __name__ == "__main__":
    main()
