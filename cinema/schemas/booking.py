from pydantic import BaseModel

class BookingCreate(BaseModel):
    row: int
    number: int
    customer_name: str | None = None

class BookingOut(BaseModel):
    id: int
    show_id: int
    seat_id: int
    customer_name: str | None
    class Config:
        from_attributes = True
