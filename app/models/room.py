from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_name = Column(String(100), nullable=False)
    capacity = Column(Integer, nullable=False)
    floor = Column(Integer, nullable=False)
    amenities = Column(String(255), nullable=True)
    is_available = Column(Boolean, default=True, nullable=False)