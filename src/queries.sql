-- 1️⃣ Which movie has the highest average rating?
SELECT m.title, ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON m.id = r.movie_id
GROUP BY r.movie_id
ORDER BY avg_rating DESC
LIMIT 1;

-- 2️⃣ Top 5 genres with highest avg rating
SELECT g.genre_name, ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movie_genres mg ON r.movie_id = mg.movie_id
JOIN genres g ON mg.genre_id = g.id
GROUP BY g.genre_name
ORDER BY avg_rating DESC
LIMIT 5;

-- 3️⃣ Director with most movies
SELECT director, COUNT(*) AS total_movies
FROM movies
WHERE director IS NOT NULL AND director != ''
GROUP BY director
ORDER BY total_movies DESC
LIMIT 1;

-- 4️⃣ Avg rating per year
SELECT year, ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON m.id = r.movie_id
WHERE year IS NOT NULL
GROUP BY year
ORDER BY year ASC;
