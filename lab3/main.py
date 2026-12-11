#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Побег из заброшенной обсерватории — Lab 4, вариант 2."""

import random
import observatory

# Фиксированный seed (требование ЛР3)
random.seed(42)

def main():
    """Главная функция игры."""
    room = observatory.START_ROOM
    # Множество собранных деталей (требование ЛР4)
    parts = set()
    needed_parts = {"lens", "gear"}

    print("Почините механизм купола и выйдите через exit.")
    observatory.show_help()
    # Демонстрация генератора списка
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

        # Разбор ввода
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
            # Демонстрация генератора списка для длинных названий комнат
            long_rooms = [r for r in observatory.rooms if len(r) > 5]
            print(f"Комнаты с длинным названием: {long_rooms}")
            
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
        else:
            print("Неизвестная команда. Введите help.")

if __name__ == "__main__":
    main()
