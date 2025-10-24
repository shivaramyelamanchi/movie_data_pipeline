# src/enrich_api.py
import requests
import time
from urllib.parse import urlencode
from src.config import OMDB_API_KEY
from requests.adapters import HTTPAdapter, Retry

BASE_URL = "http://www.omdbapi.com/"

session = requests.Session()
retries = Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504])
session.mount("http://", HTTPAdapter(max_retries=retries))

def safe_float(x):
    try:
        return float(x)
    except:
        return None

def safe_int(x):
    try:
        return int(x)
    except:
        return None

def parse_runtime(runtime_str):
    if not runtime_str or runtime_str == "N/A":
        return None
    try:
        return int(runtime_str.replace("min", "").strip())
    except:
        return None

def fetch_omdb_by_title(title, year=None, timeout=5):
    """Fetch basic fields from OMDb for given title (and optional year)."""
    if not OMDB_API_KEY:
        return None

    params = {"t": title, "apikey": OMDB_API_KEY, "type": "movie", "r": "json"}
    if year is not None and year != "":
        params["y"] = int(year)

    try:
        r = session.get(BASE_URL, params=params, timeout=timeout)
        data = r.json()
        if data.get("Response") == "True":
            return {
                "director": data.get("Director") if data.get("Director") != "N/A" else None,
                "runtime": parse_runtime(data.get("Runtime")),
                "imdb_rating": safe_float(data.get("imdbRating")) if data.get("imdbRating") != "N/A" else None,
                "box_office": data.get("BoxOffice") if data.get("BoxOffice") != "N/A" else None,
                "genre": data.get("Genre") if data.get("Genre") != "N/A" else None,
                "year": safe_int(data.get("Year")) if data.get("Year") not in [None, "N/A"] else None
            }
        else:
            return None
    except Exception as e:
        print("OMDb request failed for", title, ":", e)
        return None
