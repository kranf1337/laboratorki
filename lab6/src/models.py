"""Детали, игрок и локации обсерватории."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Detail:
    name: str
    purpose: str

    def __str__(self):
        return f"{self.name} — {self.purpose}"


class Player:
    def __init__(self):
        self._inventory = {}

    @property
    def inventory(self):
        # Кортеж не позволяет менять инвентарь в обход take.
        return tuple(self._inventory.values())

    def take(self, detail):
        if self.has_detail(detail.name):
            return False
        self._inventory[detail.name] = detail
        return True

    def has_detail(self, name):
        return name in self._inventory


class Location:
    def __init__(self, name, description, details=(), exits=(), objects=()):
        self.name = name
        self.description = description
        self.details = {}
        self.exits = list(exits)
        self.objects = list(objects)
        for detail in details:
            self.add_detail(detail)

    def __str__(self):
        return f"[{self.name}] {self.description}"

    def add_detail(self, detail):
        self.details[detail.name] = detail

    def remove_detail(self, name):
        return self.details.pop(name, None)

    def available_objects(self):
        yield from self.objects
        yield from self.details

    def describe(self):
        objects = ", ".join(self.available_objects()) or "нет"
        exits = ", ".join(self.exits) or "нет"
        return f"{self}\nОбъекты: {objects}\nПереходы: {exits}"

    def enter(self, player):
        return True


class LockedLocation(Location):
    def __init__(self, name, description, required_details, **kwargs):
        super().__init__(name, description, **kwargs)
        self._required_details = set(required_details)

    def enter(self, player):
        return all(player.has_detail(name) for name in self._required_details)
