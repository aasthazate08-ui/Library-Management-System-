from datetime import datetime
import re


class ReservationValidator:

    @staticmethod
    def validate_name(name):
        if not name or not name.strip():
            return False, "Customer name is required."
        return True, ""

    @staticmethod
    def validate_phone(phone):
        if not phone or not phone.strip():
            return False, "Phone number is required."

        if not re.fullmatch(r"\+?\d{10,15}", phone.strip()):
            return False, "Enter a valid phone number."

        return True, ""

    @staticmethod
    def validate_date(date):
        try:
            reservation_date = datetime.strptime(date, "%Y-%m-%d").date()

            if reservation_date < datetime.today().date():
                return False, "Reservation date cannot be in the past."

            return True, ""

        except ValueError:
            return False, "Date must be in YYYY-MM-DD format."

    @staticmethod
    def validate_time(time):
        try:
            datetime.strptime(time, "%H:%M")
            return True, ""
        except ValueError:
            return False, "Time must be in HH:MM format."

    @staticmethod
    def validate_guests(guests):
        try:
            guests = int(guests)

            if guests < 1:
                return False, "At least one guest is required."

            if guests > 50:
                return False, "Maximum 50 guests allowed."

            return True, ""

        except (ValueError, TypeError):
            return False, "Guest count must be a valid number."

    @staticmethod
    def validate_status(status):
        allowed_statuses = ["Pending", "Approved", "Cancelled"]

        if status not in allowed_statuses:
            return False, "Invalid reservation status."

        return True, ""