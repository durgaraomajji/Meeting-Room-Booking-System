from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.room_schema import RoomCreate
from app.services.room_service import create_room, get_rooms
from app.auth.oauth2 import get_current_user

router = APIRouter()

@router.post("/")
def add_room(room: RoomCreate, db: Session = Depends(get_db),
             user=Depends(get_current_user)):
    return create_room(db, room)

@router.get("/")
def list_rooms(db: Session = Depends(get_db)):
    return get_rooms(db)