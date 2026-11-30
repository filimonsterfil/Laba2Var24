from dataclasses import dataclass
from typing import Optional

from models.plate_type import PlateType


@dataclass
class CheckResult:
    """Результат проверки регистрационного знака."""

    number: str
    plate_type: Optional[PlateType]
    is_valid: bool
    reason: str
    region_code: Optional[str] = None
    region_name: Optional[str] = None
    position: Optional[int] = None

    def __str__(self) -> str:
        """Возвращает краткое представление результата."""
        verdict = "Корректен" if self.is_valid else "Некорректен"
        return f"{self.number} — {verdict}"
