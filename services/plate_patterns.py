"""Регулярные выражения для разных типов регистрационных знаков."""
import re

from models.plate_type import PlateType

# Буквы, разрешённые на знаках (имеют латинские аналоги)
LETTER = "[АВЕКМНОРСТУХ]"
# Между группами знака допускается один пробел (обычный или неразрывный)
SEP = "[  ]?"
# Три или четыре цифры, не состоящие из одних нулей
DIGITS_3 = r"(?!000)\d{3}"
DIGITS_4 = r"(?!0000)\d{4}"
# Код региона: 01-99 или трёхзначный (101-999, кроме x00)
REGION = r"(?:0[1-9]|[1-9](?:0[1-9]|[1-9]\d)|[1-9]\d)"

# Части знака перед кодом региона
PLATE_BODIES = {
    # А123ВС
    PlateType.PASSENGER: (LETTER, DIGITS_3, LETTER + "{2}"),
    # АВ123
    PlateType.TAXI: (LETTER + "{2}", DIGITS_3),
    # АВ1234
    PlateType.TRAILER: (LETTER + "{2}", DIGITS_4),
    # 1234АВ
    PlateType.MOTORCYCLE: (DIGITS_4, LETTER + "{2}"),
    # 004CD1 (буква С после нормализации записывается кириллицей)
    PlateType.DIPLOMATIC_HEAD: (DIGITS_3, "СD", r"\d"),
    # 004D123 или 004Т123
    PlateType.DIPLOMATIC: (DIGITS_3, "[DТ]", DIGITS_3),
    # АВ123С
    PlateType.TRANSIT: (LETTER + "{2}", DIGITS_3, LETTER),
    # А1234
    PlateType.POLICE: (LETTER, DIGITS_4),
    # 123А
    PlateType.POLICE_TRAILER: (DIGITS_3, LETTER),
    # 1234А
    PlateType.POLICE_MOTORCYCLE: (DIGITS_4, LETTER),
}

# Шаблоны целого знака; код региона выделен в группу "region"
PLATE_PATTERNS = {
    plate_type: re.compile(
        SEP.join(parts) + SEP + f"(?P<region>{REGION})", re.IGNORECASE
    )
    for plate_type, parts in PLATE_BODIES.items()
}

# Общий шаблон для поиска знаков внутри текста
SEARCH_PATTERN = re.compile(
    r"(?<!\w)(?:"
    + "|".join(
        SEP.join(parts) + SEP + REGION for parts in PLATE_BODIES.values()
    )
    + r")(?:" + SEP + r"RUS)?(?!\w)",
    re.IGNORECASE,
)
