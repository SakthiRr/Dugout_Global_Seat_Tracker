import unittest
from core_seat_model import SeatStatus, normalise_status, SeatObservation, SeatMapSnapshot

class SeatModelTests(unittest.TestCase):
    def test_explicit_states(self):
        for raw,expected in [("Available",SeatStatus.AVAILABLE),("Sold",SeatStatus.SOLD),
          ("Reserved",SeatStatus.RESERVED),("Broken",SeatStatus.BLOCKED),
          ("House",SeatStatus.HOUSE)]:
            self.assertEqual(normalise_status(raw),expected)
    def test_unknown_is_not_sold(self):
        self.assertEqual(normalise_status("Unavailable"),SeatStatus.UNKNOWN)
        self.assertEqual(normalise_status(None),SeatStatus.UNKNOWN)
    def test_snapshot_counts(self):
        seats=[SeatObservation("A1","A","1",SeatStatus.AVAILABLE),
          SeatObservation("A2","A","2",SeatStatus.SOLD),
          SeatObservation("A3","A","3",SeatStatus.UNKNOWN)]
        data=SeatMapSnapshot.create(country="CA",operator="Test",cinema_id="1",
          showtime_id="2",seats=seats,source="fixture").to_dict()
        self.assertEqual(data["counts"]["available"],1)
        self.assertEqual(data["counts"]["sold"],1)
        self.assertEqual(data["counts"]["unknown"],1)
if __name__=="__main__": unittest.main()
