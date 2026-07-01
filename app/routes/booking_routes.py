from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.booking import Booking
from app.schemas.booking_schema import BookingCreate
from app.services.booking_service import check_overlap
from app.auth.oauth2 import get_current_user

router = APIRouter()

@router.post("/")
def create_booking(booking: BookingCreate,
                   db: Session = Depends(get_db),
                   user=Depends(get_current_user)):

    if booking.start_time >= booking.end_time:
        raise HTTPException(status_code=400, detail="Invalid time range")

    if check_overlap(db, booking.room_id, booking.booking_date,
                     booking.start_time, booking.end_time):
        raise HTTPException(status_code=400, detail="Room already booked")

    new_booking = Booking(
        **booking.dict(),
        employee_id=user["id"],
        status="Scheduled"
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking

@router.get("/")
def get_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()