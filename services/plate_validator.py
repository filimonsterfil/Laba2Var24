from models.check_result import CheckResult
from services.normalizer import normalize, to_display
from services.plate_patterns import PLATE_PATTERNS
from services.region_checker import get_region_name


def validate_plate(number: str) -> CheckResult:
    """Определяет тип знака и проверяет его синтаксис."""

    normalized = normalize(number)

    matches = []
    for plate_type, pattern in PLATE_PATTERNS.items():
        match = pattern.fullmatch(normalized)
        if match:
            matches.append((plate_type, match.group("region")))

    if not matches:
        return CheckResult(
            number=to_display(normalized),
            plate_type=None,
            is_valid=False,
            reason="Неверный формат регистрационного знака",
        )

    # Если вариантов несколько, первыми идут варианты с известным регионом
    matches.sort(key=lambda item: get_region_name(item[1]) is None)
    plate_type, region_code = matches[0]
    region_name = get_region_name(region_code)

    if region_name:
        reason = f"Регион {region_code}: {region_name}"
    else:
        reason = f"Код региона {region_code} не найден в справочнике"

    others = [
        other_type.value
        for other_type, code in matches[1:]
        if get_region_name(code)
    ]
    if others:
        reason += f". Возможно также: {'; '.join(others)}"

    return CheckResult(
        number=to_display(normalized),
        plate_type=plate_type,
        is_valid=True,
        reason=reason,
        region_code=region_code,
        region_name=region_name,
    )
