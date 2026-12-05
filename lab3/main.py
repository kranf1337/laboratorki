# -*- coding: utf-8 -*-
"""Главный файл игры «Побег из заброшенной обсерватории»."""

import random
import observatory

def main():
    # Фиксируем seed для воспроизводимости случайных событий
    random.seed(42)

    print("Почините механизм купола и выйдите через exit.")
    observatory.show_help()
    observatory.look(observatory.current_room)

    while True:
        try:
            line = input("\n> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nИгра завершена.")
            break

        if line == "":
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
            observatory.look(observatory.current_room)

        elif cmd == "move":
            observatory.current_room = observatory.move(observatory.current_room, arg)

        elif cmd == "take":
            if arg == "lens" and observatory.current_room == "library" and not observatory.has_lens:
                observatory.has_lens = True
                print("Вы взяли lens (линзу).")
            elif arg == "lens" and observatory.current_room == "library":
                print("lens уже взят.")
            elif arg == "lens":
                print("lens находится в library.")
            elif arg == "gear" and observatory.current_room == "basement" and not observatory.has_gear:
                observatory.has_gear = True
                print("Вы взяли gear (шестерёнку).")
            elif arg == "gear" and observatory.current_room == "basement":
                print("gear уже взят.")
            elif arg == "gear":
                print("gear находится в basement.")
            else:
                print("Здесь нечего взять: '" + arg + "'.")

        elif cmd == "use":
            if arg == "mechanism" and observatory.current_room == "mechanic":
                if observatory.has_lens and observatory.has_gear:
                    print("\n*** Победа! Механизм купола починен. ***")
                    observatory.current_room = observatory.move(observatory.current_room, "exit", silent=True)
                    print("Вы вышли из обсерватории через exit.")
                    break
                else:
                    missing = ""
                    if not observatory.has_lens:
                        missing = "lens"
                    if not observatory.has_gear:
                        if missing != "":
                            missing = missing + " и gear"
                        else:
                            missing = "gear"
                    print("Для починки нужны обе детали. Не хватает: " + missing + ".")
            elif arg == "mechanism":
                print("Механизм находится в mechanic.")
            else:
                print("Здесь '" + arg + "' использовать нельзя.")

        elif cmd == "exit":
            if observatory.current_room == "exit":
                print("Сначала почините механизм купола в mechanic (use mechanism).")
            else:
                print("Выход находится в комнате exit. Доберитесь до mechanic → exit.")

        else:
            print("Неизвестная команда. Введите help.")

if __name__ == "__main__":
    main()
