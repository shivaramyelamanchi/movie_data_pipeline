# src/config.py
from dotenv import load_dotenv
import os

load_dotenv()

OMDB_API_KEY = os.getenv("OMDB_API_KEY", "")
DB_URI = os.getenv("DB_URI", "sqlite:///db/movies.db")
MOVIES_CSV = os.path.abspath("data/movies.csv")
RATINGS_CSV = os.path.abspath("data/ratings.csv")
