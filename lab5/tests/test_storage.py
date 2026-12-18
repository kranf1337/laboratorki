# -*- coding: utf-8 -*-
import json
import pytest
from storage import save_state, load_state


@pytest.mark.parametrize("collected", [
    [],
    ["lens"],
    ["lens", "gear"],
    ["gear", "lens", "map"],
])
def test_save_load_roundtrip(tmp_path, collected):
    path = tmp_path / "observatory_save.json"
    state = {
        "current_room": "library",
        "collected": collected,
        "dome_status": "closed",
    }
    save_state(path, state)
    loaded = load_state(path)
    assert loaded == state


def test_load_broken_json_raises(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        load_state(path)


@pytest.mark.parametrize("missing_field", ["current_room", "collected", "dome_status"])
def test_load_missing_required_field_raises(tmp_path, missing_field):
    path = tmp_path / "incomplete.json"
    state = {
        "current_room": "library",
        "collected": ["lens"],
        "dome_status": "closed",
    }
    del state[missing_field]
    path.write_text(json.dumps(state), encoding="utf-8")
    with pytest.raises(KeyError):
        load_state(path)
