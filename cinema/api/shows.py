from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from cinema.schemas.show import ShowCreate, ShowOut, SeatStatus
from cinema.models.show import Show
from cinema.models.movie import Movie
from cinema.models.room import Room
from cinema.models.seat import Seat
from cinema.models.booking import Booking
from .deps import get_db


router = APIRouter(prefix="/shows", tags=["shows"])

@router.post("", response_model=ShowOut)
async def create_show(payload: ShowCreate, db: AsyncSession = Depends(get_db)):
    room = await db.get(Room, payload.room_id)
    movie = await db.get(Movie, payload.movie_id)
    if not room or not movie:
        raise HTTPException(400, "Invalid room or movie")

    show = Show(**payload.model_dump())
    db.add(show)
    await db.commit()

    stmt = (
        select(Show)
        .options(joinedload(Show.movie))
        .where(Show.id == show.id)
    )
    show = (await db.execute(stmt)).scalars().unique().one()
    return show

@router.get("/room/{room_id}", response_model=list[ShowOut], summary="Movie schedule for a room")
async def schedule_for_room(room_id: int, db: AsyncSession = Depends(get_db)):
    q = (
        select(Show)
        .where(Show.room_id == room_id)
        .options(joinedload(Show.movie))
        .order_by(Show.starts_at.asc())
    )
    res = await db.execute(q)
    return res.scalars().all()

@router.get("/{show_id}/seats", response_model=list[SeatStatus], summary="Seat availability for a session")
async def seat_map(show_id: int, db: AsyncSession = Depends(get_db)):
    show = await db.get(Show, show_id)
    if not show:
        raise HTTPException(404, "Show not found")

    seats = (await db.execute(select(Seat).where(Seat.room_id == show.room_id))).scalars().all()
    booked_ids = set(
        (await db.execute(select(Booking.seat_id).where(Booking.show_id == show_id))).scalars().all()
    )
    return [SeatStatus(row=s.row, number=s.number, is_booked=(s.id in booked_ids)) for s in seats]
