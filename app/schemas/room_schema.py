from pydantic import BaseModel

class RoomBase(BaseModel):
    room_name: str
    capacity: int
    floor: int
    amenities: str
    is_available: bool = True

class RoomCreate(RoomBase):
    pass

class RoomOut(RoomBase):
    id: int

    class Config:
        from_attributes = True