import unittest

from models.plate_type import PlateType
from services.plate_patterns import PLATE_PATTERNS


class TestPlatePatterns(unittest.TestCase):

    def check(self, plate_type, good, bad):
        pattern = PLATE_PATTERNS[plate_type]
        for number in good:
            self.assertIsNotNone(pattern.fullmatch(number), number)
        for number in bad:
            self.assertIsNone(pattern.fullmatch(number), number)

    def test_passenger(self):
        self.check(
            PlateType.PASSENGER,
            ["А123ВС77", "А 123 ВС 777", "Х001ХХ01"],
            ["А000ВС77", "А123ВС00", "А123ВС100", "А123ВС7",
             "Б123ВС77", "А123ВС1777", "А12ВС77"],
        )

    def test_taxi(self):
        self.check(PlateType.TAXI, ["АВ12377"], ["АВ00077", "А12377"])

    def test_trailer(self):
        self.check(PlateType.TRAILER, ["АВ123477"], ["АВ000077", "АВ12347"])

    def test_motorcycle(self):
        self.check(PlateType.MOTORCYCLE, ["1234АВ77"], ["0000АВ77", "123АВ77"])

    def test_diplomatic(self):
        self.check(PlateType.DIPLOMATIC_HEAD, ["004СD177"], ["000СD177"])
        self.check(
            PlateType.DIPLOMATIC,
            ["004D12377", "004Т123177"],
            ["004А12377", "004D00077"],
        )

    def test_transit(self):
        self.check(PlateType.TRANSIT, ["АВ123С77"], ["АВ123СС77"])

    def test_police(self):
        self.check(PlateType.POLICE, ["А123477"], ["А000077"])
        self.check(PlateType.POLICE_TRAILER, ["123А77"], ["000А77"])
        self.check(PlateType.POLICE_MOTORCYCLE, ["1234А77"], ["12345А77"])


if __name__ == "__main__":
    unittest.main()
