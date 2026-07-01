from app.models.booking import Booking
from datetime import datetime

def check_overlap(db, room_id, date, start, end):
    bookings = db.query(Booking).filter(Booking.room_id == room_id,
                                        Booking.booking_date == date).all()

    for b in bookings:
        if start < b.end_time and end > b.start_time:
            return True
    return False