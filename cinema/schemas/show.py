from pydantic import BaseModel
from datetime import datetime
from .movie import MovieOut

class ShowBase(BaseModel):
    room_id: int
    movie_id: int
    starts_at: datetime

class ShowCreate(ShowBase): pass

class ShowOut(BaseModel):
    id: int
    room_id: int
    movie: MovieOut
    starts_at: datetime
    class Config:
        from_attributes = True

class SeatStatus(BaseModel):
    row: int
    number: int
    is_booked: bool
