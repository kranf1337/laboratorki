"""Проверка команд через тот же цикл, что используется при запуске игры."""

import json

import pytest

from main import main


@pytest.fixture
def play(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def run(*commands):
        lines = iter(commands)
        monkeypatch.setattr("builtins.input", lambda prompt: next(lines, "quit"))
        main()
        return capsys.readouterr().out

    return run


def test_duplicate_take(play):
    output = play("go library", "take lens", "take lens", "look")
    assert output.count("Вы взяли lens") == 1
    assert "уже у вас" in output
    assert "Объекты в комнате: ['books']" in output


def test_locked_exit(play):
    output = play("go library", "take lens", "go mechanic", "use mechanism", "go exit", "exit")
    assert "Не хватает: gear" in output
    assert "Проход закрыт" in output
    assert "Победа!" not in output


def test_escape_after_reload(play):
    before = play("go library", "take lens", "go dome", "go basement",
                  "take gear", "go mechanic", "use mechanism", "save")
    assert "Победа!" not in before
    after = play("load", "go exit", "look", "exit")
    assert "at_exit" in after
    assert "Победа!" in after


@pytest.mark.parametrize("change", [
    {"current_room": "unknown"}, {"collected": ["stone"]},
    {"dome_status": "fixed"}, {"collected": None},
])
def test_bad_load_keeps_progress(play, tmp_path, change):
    data = {"current_room": "dome", "collected": [], "dome_status": "closed"}
    data.update(change)
    (tmp_path / "observatory_save.json").write_text(json.dumps(data), encoding="utf-8")
    output = play("go library", "take lens", "load", "look")
    assert "Ошибка загрузки" in output
    assert "Собрано: ['lens']" in output
    assert "Объекты в комнате: ['books']" in output
