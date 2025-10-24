# src/ingest_transform.py
import pandas as pd
import re
import time
from src.config import MOVIES_CSV, RATINGS_CSV
from src.enrich_api import fetch_omdb_by_title

def read_csvs():
    movies = pd.read_csv(MOVIES_CSV)
    ratings = pd.read_csv(RATINGS_CSV)
    # normalize column names
    movies.columns = movies.columns.str.strip().str.lower()
    ratings.columns = ratings.columns.str.strip().str.lower()
    return movies, ratings

def parse_year_from_title(title):
    m = re.search(r'\((\d{4})\)', str(title))
    return int(m.group(1)) if m else None

def extract_movie_basics(movies_df):
    # Keep movieId and title, original genres
    df = movies_df.copy()
    df = df.rename(columns={'movieid': 'movie_id', 'title': 'title', 'genres': 'raw_genres'})
    df['movie_id'] = df['movie_id'].astype(int)
    df['title'] = df['title'].astype(str)
    df['year'] = df['title'].apply(parse_year_from_title)
    return df[['movie_id','title','raw_genres','year']]

def enrich_movies(movies_df, limit=None, sleep_sec=0.2):
    """Enrich movies with OMDb. limit=None -> all movies (be cautious on quota)."""
    enriched = []
    total = len(movies_df) if limit is None else min(limit, len(movies_df))
    for idx, row in movies_df.head(total).iterrows():
        title = row['title']
        year = row['year']
        title_clean = re.sub(r'\s*\(\d{4}\)$','', title)  # remove trailing (1995) if any
        info = fetch_omdb_by_title(title_clean, year)
        if info is None:
            # try again without year (fuzzy fallback)
            info = fetch_omdb_by_title(title_clean, None)
        if info is None:
            # fill Nones
            info = {"director": None, "runtime": None, "imdb_rating": None, "box_office": None, "genre": None, "year": row['year']}
        # consolidate
        enriched.append({
            "movie_id": row['movie_id'],
            "title": row['title'],
            "raw_genres": row['raw_genres'],
            "year": info.get("year") or row['year'],
            "director": info.get("director"),
            "runtime": info.get("runtime"),
            "imdb_rating": info.get("imdb_rating"),
            "box_office": info.get("box_office"),
            "genre": info.get("genre")  # OMDb genre string (comma separated)
        })
        time.sleep(sleep_sec)
    enriched_df = pd.DataFrame(enriched)
    # Feature: decade
    enriched_df['decade'] = enriched_df['year'].apply(lambda y: f"{y//10*10}s" if pd.notna(y) else None)
    return enriched_df

def transform_ratings(ratings_df):
    # rename columns and convert timestamp to datetime
    df = ratings_df.copy()
    # MovieLens small uses userId,movieId,rating,timestamp
    df = df.rename(columns={'userid':'user_id', 'movieid':'movie_id'})
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s', errors='coerce')
    return df

if __name__ == "__main__":
    movies, ratings = read_csvs()
    movies_basic = extract_movie_basics(movies)
    enriched = enrich_movies(movies_basic, limit=100)
    ratings_t = transform_ratings(ratings)
    print(enriched.head())
    print(ratings_t.head())
