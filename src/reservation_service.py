class ReservationService:

    def __init__(self, reservation_repository):
        self.repository = reservation_repository

    def get_reservation(self, reservation_id):
        return self.repository.get_reservation(reservation_id)

    def get_all_reservations(self):
        return self.repository.get_all_reservations()

    def search_reservations(self, customer_name):
        return self.repository.search_reservations(customer_name)

    def get_reservations_by_date(self, date):
        return self.repository.get_reservations_by_date(date)

    def get_upcoming_reservations(self):
        return self.repository.get_upcoming_reservations()

    def create_reservation(self, reservation_data):
        return self.repository.add_reservation(reservation_data)

    def update_reservation(self, reservation_id, reservation_data):
        return self.repository.update_reservation(
            reservation_id, **reservation_data
        )

    def delete_reservation(self, reservation_id):
        return self.repository.delete_reservation(reservation_id)

    def count_reservations(self):
        return self.repository.count_reservations()

    def reservation_exists(self, reservation_id):
        return self.repository.reservation_exists(reservation_id)

    def update_reservation_status(self, reservation_id, status):
        return self.repository.update_reservation_status(
            reservation_id, status
        )