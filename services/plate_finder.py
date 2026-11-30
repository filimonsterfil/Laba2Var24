from models.check_result import CheckResult
from services.input_splitter import find_matches
from services.plate_validator import validate_plate


def find_plates(text: str) -> list[CheckResult]:
    """Находит и проверяет регистрационные знаки в тексте."""

    results = []

    for position, candidate in find_matches(text):
        result = validate_plate(candidate)
        result.position = position
        results.append(result)

    return results
