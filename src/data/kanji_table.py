from pathlib import Path

from .symbol import Kanji


def get_table_kanji_table() -> list[list[Kanji]]:
    path = Path(__file__).resolve().with_name("kanji.txt")

    try:
        with path.open("r", encoding="utf-8") as file:
            return [
                [Kanji(symbol) for symbol in line.split()]
                for line in file
                if line.strip()
            ]

    except FileNotFoundError:
        return []