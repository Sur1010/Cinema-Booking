from pydantic import BaseModel, HttpUrl

class MovieBase(BaseModel):
    title: str
    poster_url: HttpUrl | None = None
    duration_min: int | None = None

class MovieCreate(MovieBase): pass

class MovieOut(BaseModel):
    id: int
    title: str
    poster_url: HttpUrl | None = None
    duration_min: int | None = None
    class Config:
        from_attributes = True
