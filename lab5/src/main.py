"""Лабораторная работа № 5. Побег из заброшенной обсерватории."""

import random

if __package__:
    from . import observatory as obs, storage
else:
    import observatory as obs
    import storage

SAVE_PATH = "observatory_save.json"


def show_room(room, dome_status):
    if room == obs.DOME and dome_status == "fixed":
        print("[dome] Главный купол обсерватории. Механизм снова работает.")
    else:
        print(f"[{room}] {obs.describe(room)}")
    print("Переходы:", ", ".join(obs.exits[room]))


def main():
    random.seed(42)
    room = obs.START_ROOM
    parts = set()
    dome_status = "closed"

    print("Соберите lens и gear. Почините купол в mechanic, затем введите go exit и exit.")
    obs.show_help()
    print("Доступные комнаты:", obs.get_uppercase_rooms())
    show_room(room, dome_status)

    while True:
        try:
            line = input("\n> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        cmd, _, arg = line.partition(" ")
        arg = arg.strip()

        if cmd == "quit":
            break
        elif cmd == "help":
            obs.show_help()
        elif cmd == "look":
            show_room(room, dome_status)
            print("Комнаты с длинным названием:", [r for r in obs.rooms if len(r) > 5])
            print("Объекты в комнате:", obs.available_objects(room, parts, dome_status))
            print("Собрано:", obs.get_collected(obs.ALL_DETAILS, parts))
            print("Не хватает:", obs.get_missing(obs.REQUIRED_DETAILS, parts))
            print("Готовность к финалу:", obs.final_readiness(parts, dome_status, room))
        elif cmd == "go":
            if arg == obs.EXIT and room == obs.MECHANIC and dome_status != "fixed":
                print("Проход закрыт. Сначала почините купол командой use mechanism.")
                continue
            new_room = obs.move(room, arg)
            if new_room != room:
                room = new_room
                text = obs.event_text(obs.random_event())
                if text:
                    print(text)
                show_room(room, dome_status)
                if room == obs.EXIT:
                    print("Введите exit, чтобы покинуть обсерваторию.")
        elif cmd == "take":
            if arg in parts:
                print("Эта деталь уже у вас.")
            elif arg in obs.ALL_DETAILS and arg in obs.available_objects(room, parts):
                obs.add_part(parts, arg)
                print("Вы взяли", arg)
            else:
                print("Здесь нет такой детали.")
        elif cmd == "use":
            if arg != "mechanism":
                print("Используйте команду use mechanism.")
            elif room != obs.MECHANIC:
                print("Механизм находится в mechanic.")
            elif dome_status == "fixed":
                print("Купол уже починен. Введите go exit.")
            else:
                missing = obs.get_missing(obs.REQUIRED_DETAILS, parts)
                if missing:
                    print("Не хватает:", ", ".join(missing))
                else:
                    dome_status = "fixed"
                    angle = obs.dome_rotation_angle()
                    print(f"Купол починен и повёрнут на {angle:.1f}°. Введите go exit.")
        elif cmd == "exit":
            if room != obs.EXIT:
                print("Доберитесь до выхода через mechanic и go exit.")
            elif dome_status != "fixed":
                print("Вернитесь в mechanic и почините купол.")
            else:
                print("Победа! Вы выбрались из обсерватории.")
                break
        elif cmd == "save":
            state = {
                "current_room": room,
                "collected": sorted(parts),
                "dome_status": dome_status,
            }
            try:
                storage.save_state(SAVE_PATH, state)
            except (OSError, ValueError, KeyError) as error:
                print("Ошибка сохранения:", error)
            else:
                print(f"Состояние сохранено в {SAVE_PATH}.")
        elif cmd == "load":
            try:
                state = storage.load_state(SAVE_PATH)
                obs.check_game_state(state)
            except FileNotFoundError:
                print("Файл сохранения не найден.")
            except (OSError, ValueError, KeyError) as error:
                print("Ошибка загрузки:", error)
            else:
                room = state["current_room"]
                parts = set(state["collected"])
                dome_status = state["dome_status"]
                print(f"Загружено. Комната: {room}, детали: {sorted(parts)}, купол: {dome_status}.")
        else:
            print("Неизвестная команда. Введите help.")


if __name__ == "__main__":
    main()
