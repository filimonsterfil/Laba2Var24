"""Приведение номера к единому виду."""
import re

LATIN = "ABEKMHOPCTYX"
CYRILLIC = "АВЕКМНОРСТУХ"
# Замена латинских букв на кириллические того же начертания (длина не меняется)
TRANSLATION = str.maketrans(
    LATIN + LATIN.lower(), CYRILLIC + CYRILLIC.lower()
)
RUS_SUFFIX = re.compile("[  ]?RUS$")


def replace_latin(text: str) -> str:
    """Заменяет латинские буквы-двойники на кириллические."""
    return text.translate(TRANSLATION)


def normalize(number: str) -> str:
    """Убирает лишнее и переводит номер в верхний регистр и кириллицу."""
    number = RUS_SUFFIX.sub("", number.strip().upper())
    return replace_latin(number)


def to_display(number: str) -> str:
    """Убирает пробелы; в дипломатической серии CD возвращает латиницу."""
    compact = number.replace(" ", "").replace(" ", "")
    return compact.replace("СD", "CD")
