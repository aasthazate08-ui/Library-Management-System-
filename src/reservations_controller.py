class ReservationController:

    def __init__(self, reservation_service):
        self.service = reservation_service

    def get_reservation(self, reservation_id):
        return self.service.get_reservation(reservation_id)

    def get_all_reservations(self):
        return self.service.get_all_reservations()

    def search_reservations(self, customer_name):
        return self.service.search_reservations(customer_name)

    def get_reservations_by_date(self, date):
        return self.service.get_reservations_by_date(date)

    def get_upcoming_reservations(self):
        return self.service.get_upcoming_reservations()

    def create_reservation(self, reservation_data):
        return self.service.create_reservation(reservation_data)

    def update_reservation(self, reservation_id, reservation_data):
        return self.service.update_reservation(
            reservation_id, reservation_data
        )

    def delete_reservation(self, reservation_id):
        return self.service.delete_reservation(reservation_id)

    def count_reservations(self):
        return self.service.count_reservations()

    def update_reservation_status(self, reservation_id, status):
        return self.service.update_reservation_status(
            reservation_id, status
        )