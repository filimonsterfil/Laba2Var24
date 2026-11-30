import tempfile
import unittest
from pathlib import Path

from history_storage import HistoryStorage
from services.plate_validator import validate_plate


class TestHistoryStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "history.txt"
        self.storage = HistoryStorage(self.path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_save_result(self):
        self.storage.save_result(validate_plate("А123ВС77"))

        history = self.storage.get_history()

        self.assertEqual(len(history), 1)
        self.assertIn("А123ВС77", history[0])

    def test_empty_history(self):
        self.assertEqual(self.storage.get_history(), [])

    def test_multiple_results(self):
        for number in ["А123ВС77", "АВ12377"]:
            self.storage.save_result(validate_plate(number))

        self.assertEqual(len(self.storage.get_history()), 2)


if __name__ == "__main__":
    unittest.main()
