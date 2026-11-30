from services.normalizer import replace_latin
from services.plate_patterns import SEARCH_PATTERN


def find_matches(text: str) -> list[tuple[int, str]]:
    """Возвращает пары (позиция, фрагмент), похожие на номера."""

    found = []

    # Замена букв не меняет длину строки, поэтому позиции совпадают
    for match in SEARCH_PATTERN.finditer(replace_latin(text)):
        original = text[match.start():match.end()]
        has_spaces = any(char.isspace() for char in original)

        # "в 2024 18" в обычном тексте не должно считаться номером
        if has_spaces and any(char.islower() for char in original):
            continue

        found.append((match.start(), original))

    return found


def extract_candidates(text: str) -> list[str]:
    """Извлекает из текста возможные регистрационные знаки."""

    return [fragment for _, fragment in find_matches(text)]
