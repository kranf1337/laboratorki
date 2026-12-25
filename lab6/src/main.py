"""Запуск игры из папки lab6."""

if __package__:
    from .observatory import Observatory
else:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from src.observatory import Observatory


if __name__ == "__main__":
    Observatory().run()
