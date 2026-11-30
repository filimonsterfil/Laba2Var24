import unittest

from models.plate_type import PlateType
from services.plate_validator import validate_plate


class TestPlateValidator(unittest.TestCase):

    def test_valid_passenger(self):
        result = validate_plate("А123ВС77")

        self.assertTrue(result.is_valid)
        self.assertEqual(result.plate_type, PlateType.PASSENGER)
        self.assertEqual(result.region_name, "Москва")

    def test_latin_letters_and_lowercase(self):
        result = validate_plate("a123bc 77 rus")

        self.assertTrue(result.is_valid)
        self.assertEqual(result.number, "А123ВС77")

    def test_every_type(self):
        examples = {
            "А123ВС77": PlateType.PASSENGER,
            "АВ12377": PlateType.TAXI,
            "АВ123477": PlateType.TRAILER,
            "1234АВ77": PlateType.MOTORCYCLE,
            "004CD177": PlateType.DIPLOMATIC_HEAD,
            "004D12377": PlateType.DIPLOMATIC,
            "АВ123С77": PlateType.TRANSIT,
            "А123477": PlateType.POLICE,
            "123А77": PlateType.POLICE_TRAILER,
            "1234А77": PlateType.POLICE_MOTORCYCLE,
        }

        for number, plate_type in examples.items():
            with self.subTest(number=number):
                result = validate_plate(number)
                self.assertTrue(result.is_valid)
                self.assertEqual(result.plate_type, plate_type)
                self.assertEqual(result.number, number)

    def test_spaces_resolve_ambiguity(self):
        taxi = validate_plate("АВ 123 116")
        trailer = validate_plate("АВ 1231 16")

        self.assertEqual(taxi.plate_type, PlateType.TAXI)
        self.assertEqual(trailer.plate_type, PlateType.TRAILER)

    def test_ambiguous_number_mentions_other_variant(self):
        result = validate_plate("АВ123116")

        self.assertIn("Возможно также", result.reason)

    def test_unknown_region_is_still_syntactically_valid(self):
        result = validate_plate("А123ВС999")

        self.assertTrue(result.is_valid)
        self.assertIsNone(result.region_name)
        self.assertIn("не найден", result.reason)

    def test_invalid_numbers(self):
        for number in ["А000ВС77", "А123ВС00", "Б123ВГ77", "123456",
                       "А123ВС77!", "А-123-ВС-77", ""]:
            with self.subTest(number=number):
                result = validate_plate(number)
                self.assertFalse(result.is_valid)
                self.assertIsNone(result.plate_type)


if __name__ == "__main__":
    unittest.main()
