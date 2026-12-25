import json

import pytest

from src.observatory import Observatory
from src.storage import SaveManager


def test_round_trip(tmp_path):
    path = tmp_path / "observatory_save.json"
    game = Observatory(path)
    game.move("library")
    game.take("lens")
    game.save()
    assert json.loads(path.read_text(encoding="utf-8")) == {
        "current_room": "library", "collected": ["lens"], "dome_status": "closed"
    }
    game.move("dome")
    game.move("basement")
    game.take("gear")
    game.load()
    assert game.current_room == "library"
    assert list(game.collected_details()) == ["lens"]
    assert "lens" not in game.room.details
    assert "gear" in game.rooms["basement"].details


def test_broken_json(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text('{"current_room":', encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        SaveManager(path).load()


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        SaveManager(tmp_path / "missing.json").load()


def test_missing_field(tmp_path):
    manager = SaveManager(tmp_path / "save.json")
    manager.save({"current_room": "library"})
    with pytest.raises(KeyError):
        manager.load()


@pytest.mark.parametrize("change", [
    {"current_room": "unknown"}, {"collected": ["gear", "gear"]},
    {"collected": ["book"]}, {"collected": "lens"},
    {"dome_status": "fixed"}, {"dome_status": "unknown"},
])
def test_bad_state_preserves_game(tmp_path, change):
    game = Observatory(tmp_path / "save.json")
    game.move("library")
    game.take("lens")
    data = {"current_room": "dome", "collected": [], "dome_status": "closed"}
    data.update(change)
    game.storage.save(data)
    with pytest.raises(ValueError):
        game.load()
    assert game.current_room == "library"
    assert game.player.has_detail("lens")
