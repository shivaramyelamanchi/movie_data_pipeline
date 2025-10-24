import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///db/movies.db")

print("✅ Connected to DB successfully\n")

# 1️⃣ Highest Rated Movie
print("1️⃣ Highest Rated Movie:")
qr1 = """
SELECT m.title, ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON m.id = r.movie_id
GROUP BY r.movie_id
ORDER BY avg_rating DESC
LIMIT 1;
"""
print(pd.read_sql(qr1, engine), "\n")

# 2️⃣ Top 5 Genres by Avg Rating
print("2️⃣ Top 5 Genres by Avg Rating:")
qr2 = """
SELECT g.genre_name, ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movie_genres mg ON r.movie_id = mg.movie_id
JOIN genres g ON mg.genre_id = g.id
GROUP BY g.genre_name
ORDER BY avg_rating DESC
LIMIT 5;
"""
print(pd.read_sql(qr2, engine), "\n")

# 3️⃣ Total Movies by Genre (NEW - replaces director question ✅)
print("3️⃣ Genres with Most Movies:")
qr3 = """
SELECT g.genre_name, COUNT(*) AS total_movies
FROM movie_genres mg
JOIN genres g ON mg.genre_id = g.id
GROUP BY g.genre_name
ORDER BY total_movies DESC
LIMIT 1;
"""
print(pd.read_sql(qr3, engine), "\n")

# 4️⃣ Avg Rating Per Year
print("4️⃣ Avg Rating Per Year:")
qr4 = """
SELECT SUBSTR(m.title, -5, 4) AS year, ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON r.movie_id = m.id
GROUP BY year
ORDER BY year;
"""
print(pd.read_sql(qr4, engine), "\n")
