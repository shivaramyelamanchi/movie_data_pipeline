import pandas as pd
from sqlalchemy import create_engine, text

ENGINE = create_engine("sqlite:///db/movies.db")


def read_csvs():
    movies_raw = pd.read_csv("data/movies.csv")
    ratings_raw = pd.read_csv("data/ratings.csv")
    return movies_raw, ratings_raw


def create_schema(engine):
    with engine.begin() as conn:
        conn.execute(text("PRAGMA foreign_keys = OFF;"))

        conn.execute(text("DROP TABLE IF EXISTS movie_genres"))
        conn.execute(text("DROP TABLE IF EXISTS genres"))
        conn.execute(text("DROP TABLE IF EXISTS ratings"))
        conn.execute(text("DROP TABLE IF EXISTS users"))
        conn.execute(text("DROP TABLE IF EXISTS movies"))

        conn.execute(text("PRAGMA foreign_keys = ON;"))

        conn.execute(text("""
            CREATE TABLE movies (
                id INTEGER PRIMARY KEY,
                title TEXT,
                raw_genres TEXT
            )
        """))

        conn.execute(text("""
            CREATE TABLE genres (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                genre_name TEXT UNIQUE
            )
        """))

        conn.execute(text("""
            CREATE TABLE movie_genres (
                movie_id INTEGER,
                genre_id INTEGER,
                FOREIGN KEY(movie_id) REFERENCES movies(id),
                FOREIGN KEY(genre_id) REFERENCES genres(id)
            )
        """))

        conn.execute(text("""
            CREATE TABLE users (
                user_id INTEGER PRIMARY KEY
            )
        """))

        conn.execute(text("""
            CREATE TABLE ratings (
                user_id INTEGER NOT NULL,
                movie_id INTEGER NOT NULL,
                rating REAL NOT NULL,
                timestamp INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(user_id),
                FOREIGN KEY(movie_id) REFERENCES movies(id)
            )

        """))


def enrich_movies(movies_df, limit):
    movies_df = movies_df.head(limit)
    print(f"🔧 Movies enriched: {len(movies_df)}")
    return movies_df


def load_movies_and_genres(engine, movies_df):
    movies_df = movies_df.rename(columns={"movieId": "id", "genres": "raw_genres"})
    movies_df[["id", "title", "raw_genres"]].to_sql("movies", engine, if_exists="append", index=False)

    genres = sorted(
        set(
            g for sub in movies_df["raw_genres"].str.split("|")
            for g in (sub or [])
        )
    )
    genres_df = pd.DataFrame({"genre_name": genres})
    genres_df.to_sql("genres", engine, if_exists="append", index=False)

    conn = engine.connect()
    movie_genres = []

    for _, row in movies_df.iterrows():
        for genre in row["raw_genres"].split("|"):
            genre_id = conn.execute(
                text("SELECT id FROM genres WHERE genre_name=:g"), {"g": genre}
            ).scalar()
            movie_genres.append({"movie_id": row["id"], "genre_id": genre_id})

    pd.DataFrame(movie_genres).to_sql("movie_genres", engine, if_exists="append", index=False)


def load_users_and_ratings(engine, ratings_df):
    users = pd.DataFrame(ratings_df["userId"].unique(), columns=["user_id"])
    users.to_sql("users", engine, if_exists="append", index=False)

    ratings_df.rename(
        columns={"userId": "user_id", "movieId": "movie_id"},
        inplace=True
    )
    ratings_df.to_sql("ratings", engine, if_exists="append", index=False)


def run(limit=200):
    print("🔁 Running ETL pipeline...")

    engine = ENGINE

    movies_df, ratings_df = read_csvs()
    print(f"📥 CSV Loaded: {len(movies_df)} movies, {len(ratings_df)} ratings")

    enriched_df = enrich_movies(movies_df, limit)

    create_schema(engine)
    load_movies_and_genres(engine, enriched_df)
    load_users_and_ratings(engine, ratings_df)

    print("✅ ETL completed successfully")


if __name__ == "__main__":
    run()
