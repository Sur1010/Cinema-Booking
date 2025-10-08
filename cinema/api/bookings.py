from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from cinema.schemas.booking import BookingCreate, BookingOut
from cinema.models.show import Show
from cinema.models.seat import Seat
from cinema.models.booking import Booking
from .deps import get_db

router = APIRouter(prefix="/bookings", tags=["bookings"])

@router.post("/shows/{show_id}", response_model=BookingOut, status_code=status.HTTP_201_CREATED)
async def book_seat(show_id: int, payload: BookingCreate, db: AsyncSession = Depends(get_db)):
    show = await db.get(Show, show_id)
    if not show:
        raise HTTPException(404, "Show not found")

    seat = (await db.execute(
        select(Seat).where(Seat.room_id == show.room_id, Seat.row == payload.row, Seat.number == payload.number)
    )).scalars().first()
    if not seat:
        raise HTTPException(400, "Seat does not exist for this room")

    booking = Booking(show_id=show_id, seat_id=seat.id, customer_name=payload.customer_name)
    db.add(booking)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(409, "Seat already booked")

    await db.refresh(booking)
    return booking
