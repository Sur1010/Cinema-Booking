from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from cinema.schemas.movie import MovieCreate, MovieOut
from cinema.models.movie import Movie
from .deps import get_db

router = APIRouter(prefix="/movies", tags=["movies"])

@router.get("", response_model=list[MovieOut])
async def list_movies(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Movie))
    return res.scalars().all()

@router.post("", response_model=MovieOut, status_code=status.HTTP_201_CREATED)
async def create_movie(payload: MovieCreate, db: AsyncSession = Depends(get_db)):
    data = payload.model_dump(mode="json")  # <-- ensures poster_url is a str, not Url
    movie = Movie(**data)
    db.add(movie)
    await db.commit()
    await db.refresh(movie)
    return movie

@router.get("/{movie_id}", response_model=MovieOut)
async def get_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    movie = await db.get(Movie, movie_id)
    if not movie:
        raise HTTPException(404, "Movie not found")
    return movie
