from reservation_service import ReservationService
from reservations_controller import ReservationController
from reservation_validator import ReservationValidator


class ReservationManager:

    def __init__(self, reservation_repository):
        self.repository = reservation_repository
        self.service = ReservationService(reservation_repository)
        self.controller = ReservationController(self.service)
        self.validator = ReservationValidator()

    def create_reservation(self, reservation_data):
        validations = [
            self.validator.validate_name(reservation_data.get("customer_name")),
            self.validator.validate_phone(reservation_data.get("phone")),
            self.validator.validate_date(reservation_data.get("date")),
            self.validator.validate_time(reservation_data.get("time")),
            self.validator.validate_guests(reservation_data.get("guests")),
        ]

        for valid, message in validations:
            if not valid:
                return False, message

        return True, self.controller.create_reservation(reservation_data)

    def get_reservation(self, reservation_id):
        return self.controller.get_reservation(reservation_id)

    def get_all_reservations(self):
        return self.controller.get_all_reservations()

    def update_reservation(self, reservation_id, reservation_data):
        return self.controller.update_reservation(
            reservation_id, reservation_data
        )

    def delete_reservation(self, reservation_id):
        return self.controller.delete_reservation(reservation_id)

    def search_reservations(self, customer_name):
        return self.controller.search_reservations(customer_name)

    def update_reservation_status(self, reservation_id, status):
        valid, message = self.validator.validate_status(status)

        if not valid:
            return False, message

        result = self.repository.update_reservation_status(
            reservation_id, status
        )

        if result:
            return True, "Reservation status updated successfully."

        return False, "Reservation not found."

    def update_reservation_status(self, reservation_id, status):
        valid, message = self.validator.validate_status(status)

        if not valid:
            return False, message

        result = self.repository.update_reservation_status(
            reservation_id, status
        )

        if result:
            return True, "Reservation status updated successfully."

        return False, "Reservation not found."