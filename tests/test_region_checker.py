import unittest

from services.region_checker import REGION_CODES, REGIONS, get_region_name


class TestRegionChecker(unittest.TestCase):
    """Тесты справочника регионов."""

    def test_known_codes(self):
        self.assertEqual(get_region_name("77"), "Москва")
        self.assertEqual(get_region_name("716"), "Республика Татарстан")

    def test_unknown_code(self):
        self.assertIsNone(get_region_name("00"))

    def test_codes_are_unique(self):
        total = sum(len(codes.split()) for codes in REGION_CODES.values())

        self.assertEqual(total, len(REGIONS))


if __name__ == "__main__":
    unittest.main()
