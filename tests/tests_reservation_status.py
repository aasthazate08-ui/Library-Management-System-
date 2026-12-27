import unittest
from unittest.mock import Mock

from src.reservation_service import ReservationService


class TestReservationService(unittest.TestCase):

    def setUp(self):
        self.repository = Mock()
        self.service = ReservationService(self.repository)

    def test_get_reservation(self):
        self.repository.get_reservation.return_value = {"id": 1}

        result = self.service.get_reservation(1)

        self.assertEqual(result, {"id": 1})
        self.repository.get_reservation.assert_called_once_with(1)

    def test_get_all_reservations(self):
        self.repository.get_all_reservations.return_value = [{"id": 1}]

        result = self.service.get_all_reservations()

        self.assertEqual(result, [{"id": 1}])
        self.repository.get_all_reservations.assert_called_once()

    def test_search_reservations(self):
        self.repository.search_reservations.return_value = [{"id": 1}]

        result = self.service.search_reservations("Mansi")

        self.assertEqual(result, [{"id": 1}])
        self.repository.search_reservations.assert_called_once_with("Mansi")

    def test_get_reservations_by_date(self):
        self.repository.get_reservations_by_date.return_value = [{"id": 1}]

        result = self.service.get_reservations_by_date("2026-12-27")

        self.assertEqual(result, [{"id": 1}])
        self.repository.get_reservations_by_date.assert_called_once_with(
            "2026-12-27"
        )

    def test_get_upcoming_reservations(self):
        self.repository.get_upcoming_reservations.return_value = [{"id": 1}]

        result = self.service.get_upcoming_reservations()

        self.assertEqual(result, [{"id": 1}])
        self.repository.get_upcoming_reservations.assert_called_once()

    def test_create_reservation(self):
        data = {"customer_name": "Mansi"}
        self.repository.add_reservation.return_value = True

        result = self.service.create_reservation(data)

        self.assertTrue(result)
        self.repository.add_reservation.assert_called_once_with(data)

    def test_update_reservation(self):
        data = {"customer_name": "Mansi"}
        self.repository.update_reservation.return_value = True

        result = self.service.update_reservation(1, data)

        self.assertTrue(result)
        self.repository.update_reservation.assert_called_once_with(
            1, customer_name="Mansi"
        )

    def test_delete_reservation(self):
        self.repository.delete_reservation.return_value = True

        result = self.service.delete_reservation(1)

        self.assertTrue(result)
        self.repository.delete_reservation.assert_called_once_with(1)

    def test_count_reservations(self):
        self.repository.count_reservations.return_value = 5

        result = self.service.count_reservations()

        self.assertEqual(result, 5)
        self.repository.count_reservations.assert_called_once()

    def test_reservation_exists(self):
        self.repository.reservation_exists.return_value = True

        result = self.service.reservation_exists(1)

        self.assertTrue(result)
        self.repository.reservation_exists.assert_called_once_with(1)

    def test_update_reservation_status(self):
        self.repository.update_reservation_status.return_value = True

        result = self.service.update_reservation_status(1, "Confirmed")

        self.assertTrue(result)
        self.repository.update_reservation_status.assert_called_once_with(
            1, "Confirmed"
        )


if __name__ == "__main__":
    unittest.main()


