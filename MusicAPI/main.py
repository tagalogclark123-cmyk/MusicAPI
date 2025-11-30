from fastapi import FastAPI, HTTPException, status
from sqlmodel import Session, select
from models import Artist, Album, Song
from database import create_db_and_tables, engine
from contextlib import asynccontextmanager

# This runs when the server starts to create the database file
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

# --- ARTIST ENDPOINTS ---
@app.post("/artist")
async def create_artist(artist: Artist):
    with Session(engine) as session:
        session.add(artist)
        session.commit()
        session.refresh(artist)
        return artist

@app.get("/artist")
async def read_artists():
    with Session(engine) as session:
        return session.exec(select(Artist)).all()

# --- ALBUM ENDPOINTS ---
@app.post("/album")
async def create_album(album: Album):
    with Session(engine) as session:
        session.add(album)
        session.commit()
        session.refresh(album)
        return album

@app.get("/album")
async def read_albums():
    with Session(engine) as session:
        return session.exec(select(Album)).all()

# --- SONG ENDPOINTS ---
@app.post("/song")
async def create_song(song: Song):
    with Session(engine) as session:
        session.add(song)
        session.commit()
        session.refresh(song)
        return song

@app.get("/song")
async def read_songs():
    with Session(engine) as session:
        return session.exec(select(Song)).all()