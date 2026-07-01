from pydantic import BaseModel
from datetime import date, time

class BookingBase(BaseModel):
    room_id: int
    meeting_title: str
    booking_date: date
    start_time: time
    end_time: time

class BookingCreate(BookingBase):
    pass

class BookingOut(BookingBase):
    id: int
    employee_id: int
    status: str

    class Config:
        from_attributes = True