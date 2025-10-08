from fastapi import FastAPI
from cinema.api.rooms import router as rooms_router
from cinema.api.movies import router as movies_router
from cinema.api.shows import router as shows_router
from cinema.api.bookings import router as bookings_router

app = FastAPI(title="Cinema Booking API", version="1.0.0")

app.include_router(rooms_router)
app.include_router(movies_router)
app.include_router(shows_router)
app.include_router(bookings_router)

@app.get("/health")
async def health():
    return {"status": "ok"}
