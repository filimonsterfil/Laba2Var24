import unittest

from models.check_result import CheckResult
from models.plate_type import PlateType


class TestPlateType(unittest.TestCase):
    """Проверяет набор типов знаков."""

    def test_types_are_unique(self):
        values = [plate_type.value for plate_type in PlateType]

        self.assertEqual(len(values), len(set(values)))
        self.assertEqual(len(values), 10)


class TestCheckResult(unittest.TestCase):

    def test_valid_result(self):
        result = CheckResult(
            number="А123ВС77",
            plate_type=PlateType.PASSENGER,
            is_valid=True,
            reason="Регион 77: Москва",
        )

        self.assertTrue(result.is_valid)
        self.assertEqual(str(result), "А123ВС77 — Корректен")

    def test_invalid_result(self):
        result = CheckResult(
            number="123",
            plate_type=None,
            is_valid=False,
            reason="Неверный формат",
        )

        self.assertFalse(result.is_valid)
        self.assertEqual(str(result), "123 — Некорректен")


if __name__ == "__main__":
    unittest.main()
