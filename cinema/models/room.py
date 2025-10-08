from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base

class Room(Base):
    __tablename__ = "rooms"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    rows: Mapped[int] = mapped_column(Integer, default=10)
    seats_per_row: Mapped[int] = mapped_column(Integer, default=8)

    seats = relationship("Seat", back_populates="room", cascade="all, delete-orphan")
    shows = relationship("Show", back_populates="room", cascade="all, delete-orphan")
