from sqlmodel import Field, SQLModel

class Artist(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    genre: str | None = None    

class Album(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    artist_id: int = Field(foreign_key="artist.id")
    title: str

class Song(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    artist_id: int = Field(foreign_key="artist.id")
    album_id: int = Field(foreign_key="album.id")
    title: str
    duration_seconds: int
    price: float