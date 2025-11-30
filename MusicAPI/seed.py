from sqlmodel import Session
from database import create_db_and_tables, engine
from models import Artist, Album, Song

def create_music_data():
    # 1. Ensure the tables exist
    create_db_and_tables()

    with Session(engine) as session:
        # --- Create an Artist ---
        print("Creating Artist...")
        artist = Artist(name="The Weeknd", genre="R&B")
        session.add(artist)
        session.commit()
        session.refresh(artist) # We refresh to get the auto-generated ID

        # --- Create an Album (linked to Artist) ---
        print("Creating Album...")
        album = Album(title="Starboy", artist_id=artist.id)
        session.add(album)
        session.commit()
        session.refresh(album)

        # --- Create a Song (linked to Artist and Album) ---
        print("Creating Song...")
        song = Song(
            title="I Feel It Coming", 
            duration_seconds=269, 
            price=1.29, 
            artist_id=artist.id, 
            album_id=album.id
        )
        session.add(song)
        session.commit()
        
        print("Success! Database populated.")

if __name__ == "__main__":
    create_music_data()