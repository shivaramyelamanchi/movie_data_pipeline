# src/db_setup.py
import sqlite3
from pathlib import Path

SQL_FILE = Path("sql/schema.sql")
DB_PATH = Path("db/movies.db")
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

def create_schema(db_uri="db/movies.db"):
    conn = sqlite3.connect(db_uri)
    with open(SQL_FILE, "r", encoding="utf-8") as f:
        sql = f.read()
    conn.executescript(sql)
    conn.commit()
    conn.close()
    print("✅ Database schema created at:", db_uri)

if __name__ == "__main__":
    create_schema(str(DB_PATH))
