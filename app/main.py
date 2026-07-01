from fastapi import FastAPI
from app.database import Base, engine

from app.routes import room_routes, booking_routes
from app.auth import auth_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Meeting Room Booking System")

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(room_routes.router, prefix="/rooms", tags=["Rooms"])
app.include_router(booking_routes.router, prefix="/bookings", tags=["Bookings"])