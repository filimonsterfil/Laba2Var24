import unittest

from models.plate_type import PlateType
from services.input_splitter import extract_candidates
from services.plate_finder import find_plates


class TestInputSplitter(unittest.TestCase):

    def test_extract_number(self):
        self.assertEqual(
            extract_candidates("Номер: А123ВС77."), ["А123ВС77"]
        )

    def test_extract_multiple_numbers(self):
        result = extract_candidates("А123ВС77 и Е001КХ799")

        self.assertEqual(result, ["А123ВС77", "Е001КХ799"])

    def test_extract_number_with_spaces(self):
        result = extract_candidates("Машина А 123 ВС 77 уехала")

        self.assertEqual(result, ["А 123 ВС 77"])

    def test_extract_latin_with_suffix(self):
        result = extract_candidates("M777MM197 RUS")

        self.assertEqual(result, ["M777MM197 RUS"])

    def test_ordinary_phrase_is_not_a_number(self):
        self.assertEqual(extract_candidates("встреча в 2024 18 мая"), [])

    def test_number_inside_word_is_ignored(self):
        self.assertEqual(extract_candidates("кодА123ВС77x"), [])

    def test_numbers_on_different_lines_are_not_joined(self):
        self.assertEqual(extract_candidates("А123ВС\n77"), [])


class TestPlateFinder(unittest.TestCase):

    def test_find_with_position(self):
        results = find_plates("Авто: А123ВС77")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].position, 6)
        self.assertEqual(results[0].plate_type, PlateType.PASSENGER)

    def test_invalid_numbers_are_not_found(self):
        self.assertEqual(find_plates("А000ВС77 А123ВС00"), [])

    def test_no_plates(self):
        self.assertEqual(find_plates("Обычный текст без номеров"), [])


if __name__ == "__main__":
    unittest.main()
