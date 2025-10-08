from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from cinema.models.room import Room
from cinema.models.seat import Seat

async def ensure_room_seats(db: AsyncSession, room: Room) -> None:
    count = await db.scalar(select(func.count()).select_from(Seat).where(Seat.room_id == room.id))
    if count and count > 0:
        return
    db.add_all(
        [Seat(room_id=room.id, row=r, number=c)
         for r in range(1, room.rows + 1)
         for c in range(1, room.seats_per_row + 1)]
    )
