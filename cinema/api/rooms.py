from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from cinema.schemas.room import RoomCreate, RoomOut
from cinema.models.room import Room
from cinema.services.seeding import ensure_room_seats
from .deps import get_db

router = APIRouter(prefix="/rooms", tags=["rooms"])

@router.get("", response_model=list[RoomOut])
async def list_rooms(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Room))
    return res.scalars().all()

@router.post("", response_model=RoomOut, status_code=status.HTTP_201_CREATED)
async def create_room(payload: RoomCreate, db: AsyncSession = Depends(get_db)):
    room = Room(**payload.model_dump())
    db.add(room)
    await db.flush()
    await ensure_room_seats(db, room)
    await db.commit()
    await db.refresh(room)
    return room

@router.get("/{room_id}", response_model=RoomOut)
async def get_room(room_id: int, db: AsyncSession = Depends(get_db)):
    room = await db.get(Room, room_id)
    if not room:
        raise HTTPException(404, "Room not found")
    return room
