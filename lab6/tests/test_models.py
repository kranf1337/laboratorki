from inspect import isgenerator

import pytest

from src.models import Detail, Location, LockedLocation, Player
from src.observatory import Observatory


def test_str():
    assert str(Detail("gear", "привод")) == "gear — привод"
    assert str(Location("dome", "Купол")) == "[dome] Купол"
    assert str(LockedLocation("exit", "Выход", ["gear"])) == "[exit] Выход"


def test_add_remove():
    room = Location("library", "Книги", exits=["dome"])
    lens = Detail("lens", "оптика")
    room.add_detail(lens)
    assert "lens" in room.describe()
    assert "dome" in room.describe()
    assert room.remove_detail("lens") is lens
    assert "lens" not in room.describe()
    assert room.remove_detail("lens") is None


def test_inventory():
    player = Player()
    lens = Detail("lens", "оптика")
    assert not player.has_detail("lens")
    assert player.take(lens)
    assert not player.take(lens)
    assert player.inventory == (lens,)
    with pytest.raises(AttributeError):
        player.inventory.append(Detail("gear", "привод"))
    with pytest.raises(AttributeError):
        player.inventory = ()
    assert player.has_detail("lens")
    assert not player.has_detail("gear")


@pytest.mark.parametrize("names, allowed", [
    ([], False), (["gear"], False), (["lens"], False), (["gear", "lens"], True)
])
def test_locked_enter(names, allowed):
    player = Player()
    room = LockedLocation("exit", "Выход", {"gear", "lens"})
    for name in names:
        player.take(Detail(name, "для ремонта"))
    assert room.enter(player) is allowed


@pytest.mark.parametrize("room, allowed", [
    (Location("dome", "Купол"), True),
    (LockedLocation("exit", "Выход", ["gear"]), False),
])
def test_polymorphism(room, allowed):
    assert room.enter(Player()) is allowed


def test_generators():
    game = Observatory()
    game.move("library")
    for items in (game.collected_details(), game.missing_details(), game.room.available_objects()):
        assert isgenerator(items)
    assert list(game.room.available_objects()) == ["books", "lens"]
    game.take("lens")
    assert list(game.room.available_objects()) == ["books"]
    assert list(game.collected_details()) == ["lens"]
    assert list(game.missing_details()) == ["gear"]


def test_escape():
    game = Observatory()
    game.move("exit")
    assert game.current_room == "dome"
    game.move("library")
    game.take("lens")
    game.move("mechanic")
    assert "gear" in game.repair()
    game.move("exit")
    assert game.current_room == "mechanic"
    game.move("basement")
    game.take("gear")
    game.move("mechanic")
    assert "use mechanism" in game.move("exit")
    assert not game.won
    game.command("use mechanism")
    game.command("go exit")
    assert game.won
