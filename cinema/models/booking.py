from sqlalchemy import DateTime, func, ForeignKey, UniqueConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from db import Base

class Booking(Base):
    __tablename__ = "bookings"
    __table_args__ = (UniqueConstraint("show_id", "seat_id", name="uq_booking_show_seat"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    show_id: Mapped[int] = mapped_column(ForeignKey("shows.id", ondelete="CASCADE"), index=True)
    seat_id: Mapped[int] = mapped_column(ForeignKey("seats.id", ondelete="CASCADE"), index=True)
    customer_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    booked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    show = relationship("Show", back_populates="bookings")
