from app.models.room import Room

def create_room(db, room):
    db_room = Room(**room.dict())
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

def get_rooms(db):
    return db.query(Room).filter(Room.is_available == True).all()