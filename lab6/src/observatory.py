"""Карта, состояние игры и обработка команд."""

import random

from .models import Detail, Location, LockedLocation, Player
from .storage import SaveManager

REQUIRED = ("lens", "gear")
GEAR_TEETH = 12
HELP = "Команды: help, look, go <комната>, take <деталь>, use mechanism, exit, save, load, quit."


def create_rooms():
    lens = Detail("lens", "линза для фокусировки света")
    gear = Detail("gear", "шестерёнка привода купола")
    return {
        "dome": Location("dome", "Главный купол. Над вами разбитый телескоп.",
                         exits=["library", "basement"], objects=["telescope"]),
        "library": Location("library", "Библиотека. У окна стоит шкаф с оптикой.",
                            details=[lens], exits=["dome", "mechanic"], objects=["books"]),
        "basement": Location("basement", "Подвал. На полу ящики с запчастями.",
                             details=[gear], exits=["dome", "mechanic"], objects=["boxes"]),
        "mechanic": Location("mechanic", "Мастерская. На верстаке привод купола.",
                             exits=["library", "basement", "exit"],
                             objects=["workbench", "mechanism"]),
        "exit": LockedLocation("exit", "Выход из обсерватории. Над головой звёзды.",
                               REQUIRED, exits=["mechanic"], objects=["stars"]),
    }


class Observatory:
    def __init__(self, path="observatory_save.json"):
        self.rooms = create_rooms()
        self.current_room = "dome"
        self.player = Player()
        self.dome_status = "closed"
        self.storage = SaveManager(path)
        self.random = random.Random(42)

    @property
    def room(self):
        return self.rooms[self.current_room]

    @property
    def won(self):
        return self.current_room == "exit" and self.dome_status == "fixed"

    def collected_details(self):
        for detail in self.player.inventory:
            yield detail.name

    def missing_details(self):
        for name in REQUIRED:
            if not self.player.has_detail(name):
                yield name

    def look(self):
        collected = ", ".join(self.collected_details()) or "ничего"
        missing = ", ".join(self.missing_details()) or "ничего"
        status = "починен" if self.dome_status == "fixed" else "заклинен"
        return (f"{self.room.describe()}\nСобрано: {collected}\n"
                f"Не хватает: {missing}\nКупол: {status}")

    def move(self, destination):
        if destination not in self.room.exits:
            return "Нет такого перехода."
        target = self.rooms[destination]
        # Одинаковый вызов для обычной и закрытой комнат.
        if not target.enter(self.player):
            return "Проход закрыт. Не хватает: " + ", ".join(self.missing_details())
        if destination == "exit" and self.dome_status != "fixed":
            return "Сначала почините купол командой use mechanism."
        self.current_room = destination
        if self.won:
            return f"{target}\nПобеда! Вы выбрались из обсерватории."
        event = self.random.choice([
            "Наверху скрипит купол.", "С полки падает инструмент.",
            "Записка: «Оптика в библиотеке, шестерёнка в подвале».", "", "", ""
        ])
        return (target.describe() + "\n" + event).rstrip()

    def take(self, name):
        detail = self.room.remove_detail(name)
        if detail is None:
            return "Здесь нет такой детали."
        self.player.take(detail)
        return f"Взято: {detail}"

    def repair(self):
        if self.current_room != "mechanic":
            return "Привод находится в мастерской (mechanic)."
        missing = list(self.missing_details())
        if missing:
            return "Не хватает: " + ", ".join(missing)
        if self.dome_status == "fixed":
            return "Купол уже починен. Введите go exit."
        self.dome_status = "fixed"
        return f"Купол повёрнут на {360 / GEAR_TEETH:.1f}°. Путь свободен! Введите go exit."

    def save(self):
        self.storage.save({
            "current_room": self.current_room,
            "collected": sorted(self.collected_details()),
            "dome_status": self.dome_status,
        })

    def load(self):
        data = self.storage.load()
        room = data["current_room"]
        parts = data["collected"]
        status = data["dome_status"]
        if room not in self.rooms:
            raise ValueError("Неизвестная комната.")
        if len(set(parts)) != len(parts) or not set(parts).issubset(REQUIRED):
            raise ValueError("Неизвестная или повторная деталь.")
        if status == "fixed" and set(parts) != set(REQUIRED):
            raise ValueError("Для ремонта нужны обе детали.")

        # Собираем карту заново, чтобы вернуть на место ещё не взятые детали.
        rooms = create_rooms()
        player = Player()
        for location in rooms.values():
            for name in parts:
                detail = location.remove_detail(name)
                if detail is not None:
                    player.take(detail)
        self.rooms = rooms
        self.player = player
        self.current_room = room
        self.dome_status = status

    def command(self, line):
        cmd, _, arg = line.strip().lower().partition(" ")
        arg = arg.strip()
        if cmd == "help":
            return HELP
        if cmd == "look":
            return self.look()
        if cmd == "go":
            return self.move(arg)
        if cmd == "take":
            return self.take(arg)
        if cmd == "use" and arg == "mechanism":
            return self.repair()
        if cmd == "exit":
            return self.move("exit")
        if cmd == "save":
            self.save()
            return f"Игра сохранена в {self.storage.path}."
        if cmd == "load":
            self.load()
            return "Игра загружена.\n" + self.look()
        return "Неизвестная команда. Введите help."

    def run(self):
        print("Соберите lens и gear, почините купол в mechanic и выйдите через exit.")
        print(HELP)
        print(self.look())
        while not self.won:
            try:
                line = input("\n> ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if line.lower() == "quit":
                break
            if not line:
                continue
            try:
                print(self.command(line))
            except FileNotFoundError:
                print("Файл сохранения не найден.")
            except (OSError, ValueError, KeyError) as error:
                print(f"Ошибка файла сохранения: {error}")
