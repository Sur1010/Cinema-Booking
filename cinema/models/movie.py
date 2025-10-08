from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base

class Movie(Base):
    __tablename__ = "movies"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), index=True)
    poster_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    duration_min: Mapped[int | None] = mapped_column(Integer, nullable=True)

    shows = relationship("Show", back_populates="movie", cascade="all, delete-orphan")
