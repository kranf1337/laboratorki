# -*- coding: utf-8 -*-
"""Точка входа игры «Побег из заброшенной обсерватории» (Вариант 2, Л3)."""

from observatory import (
    ROOMS,
    START_ROOM,
    show_help,
    look,
    move,
    random_event,
)


def parse_command(line: str):
    """Разбирает строку на команду и аргумент."""
    line = line.strip().lower()
    if not line:
        return "", ""
    parts = line.split(maxsplit=1)
    cmd = parts[0]
    arg = parts[1].strip() if len(parts) > 1 else ""
    return cmd, arg


def main() -> None:
    room = START_ROOM
    inventory = []
    repaired = False

    print("Почините механизм купола и выйдите через exit.")
    show_help()
    look(room, inventory)

    while True:
        try:
            line = input("\n> ")
        except (EOFError, KeyboardInterrupt):
            print("\nИгра завершена.")
            break

        cmd, arg = parse_command(line)
        if not cmd:
            continue

        if cmd == "help":
            show_help()

        elif cmd == "look":
            look(room, inventory)

        elif cmd == "move":
            room = move(room, arg)

        elif cmd == "take":
            info = ROOMS[room]
            if arg in info["items"] and arg not in inventory:
                inventory.append(arg)
                print(f"Вы взяли {arg}.")
            elif arg in inventory:
                print(f"{arg} уже взят.")
            elif arg in info["items"]:
                print(f"{arg} уже взят.")
            else:
                print(f"Здесь нечего взять: '{arg}'.")

        elif cmd == "use":
            if arg != "mechanism":
                print(f"Здесь '{arg}' использовать нельзя.")
            elif room != "mechanic":
                print("Механизм находится в mechanic.")
            elif "lens" in inventory and "gear" in inventory:
                print("\n*** Победа! Механизм купола починен. ***")
                repaired = True
                room = move(room, "exit", silent=True)
                print("Вы вышли из обсерватории через exit.")
                break
            else:
                missing = []
                if "lens" not in inventory:
                    missing.append("lens")
                if "gear" not in inventory:
                    missing.append("gear")
                print("Для починки нужны обе детали. Не хватает: "
                      + " и ".join(missing) + ".")

        elif cmd == "exit":
            if room != "exit":
                print("Выход находится в комнате exit. "
                      "Доберитесь до mechanic → exit.")
            elif not repaired:
                print("Сначала почините механизм купола (use mechanism).")
            else:
                print("Вы покидаете обсерваторию. Победа!")
                break

        else:
            print("Неизвестная команда. Введите help.")


if __name__ == "__main__":
    main()
